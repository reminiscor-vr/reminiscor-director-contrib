"""The mixer plugin's program: one JSON request on stdin, one JSON answer
on stdout (reminiscor-director plugin API 1). Several audio files mixed into
one stereo WAV by ffmpeg; standard library only."""

from __future__ import annotations

import json
import math
import re
import shutil
import subprocess
import sys
import tempfile
import wave
from dataclasses import dataclass
from pathlib import Path

OUT = "mix.wav"
LIMIT_DB = -1.0
# Each setting a track may have in the mix JSON, and its allowed range.
RANGES = {
    "gain_db": (-60.0, 24.0),
    "start_s": (0.0, None),
    "from_s": (0.0, None),
    "length_s": (0.0, None),
    "fade_in_s": (0.0, None),
    "fade_out_s": (0.0, None),
    "pan": (-1.0, 1.0),
}
LOUDNESS = (-70.0, -5.0)  # what loudnorm accepts


class MixError(Exception):
    """Something the creator or Claude can fix; its text goes to stderr."""


@dataclass
class Track:
    path: Path
    name: str
    gain_db: float = 0.0
    start_s: float = 0.0
    from_s: float = 0.0
    length_s: float | None = None
    fade_in_s: float = 0.0
    fade_out_s: float = 0.0
    pan: float = 0.0
    duration: float = 0.0  # of the file, before any cut
    channels: int = 2

    @property
    def plays(self) -> float:
        """How long the track sounds in the mix, after from_s and length_s."""
        rest = max(0.0, self.duration - self.from_s)
        return min(rest, self.length_s) if self.length_s is not None else rest


def _num(v) -> str:
    return f"{v:.6f}".rstrip("0").rstrip(".") or "0"


def find_ffmpeg() -> str:
    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise MixError("no ffmpeg on PATH: run `reminiscor-director setup`, which installs it")
    return ffmpeg


def probe(ffmpeg: str, path: Path) -> tuple[float, int]:
    """A file's length in seconds and its channel count: ffprobe next to
    ffmpeg if there is one, else what ffmpeg says decoding it."""
    probe = Path(ffmpeg).with_name("ffprobe" + Path(ffmpeg).suffix)
    probe_cmd = str(probe) if probe.is_file() else shutil.which("ffprobe")
    if probe_cmd:
        done = subprocess.run([probe_cmd, "-v", "error", "-select_streams", "a:0", "-show_entries",
                               "format=duration:stream=duration,channels", "-of", "json", str(path)],
                              capture_output=True, text=True)
        if done.returncode == 0:
            info = json.loads(done.stdout or "{}")
            streams = info.get("streams") or [{}]
            channels = int(streams[0].get("channels") or 2)
            for v in [streams[0].get("duration"), (info.get("format") or {}).get("duration")]:
                try:
                    if v not in (None, "N/A") and float(v) > 0:
                        return float(v), channels
                except ValueError:
                    pass
    done = subprocess.run([ffmpeg, "-hide_banner", "-nostats", "-i", str(path), "-map", "0:a:0",
                           "-f", "null", "-progress", "pipe:1", "-"], capture_output=True, text=True)
    if done.returncode != 0:
        raise MixError(f"{path.name} is no sound ffmpeg can read: {done.stderr.strip()[-300:]}")
    times = re.findall(r"out_time_us=(\d+)", done.stdout)
    mono = re.search(r"Stream #0:\d+.*Audio:.*\bmono\b", done.stderr)
    return (int(times[-1]) / 1e6 if times else 0.0), (1 if mono else 2)


def read_mix(path: Path | None, names: list[str]) -> dict[str, dict]:
    """The mix JSON's per-track settings, checked."""
    if path is None:
        return {}
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise MixError(f"{path.name} is no JSON: {e}") from None
    if not isinstance(doc, dict):
        raise MixError(f'{path.name}: the mix is a JSON object, {{"tracks": {{...}}}}')
    extra = set(doc) - {"tracks"}
    if extra:
        raise MixError(f"{path.name}: unknown key(s) {', '.join(sorted(extra))}; the mix has only: tracks")
    tracks = doc.get("tracks") or {}
    if not isinstance(tracks, dict):
        raise MixError(f'{path.name}: "tracks" maps a track name to its settings')
    unknown = set(tracks) - set(names)
    if unknown:
        raise MixError(f"{path.name} names {', '.join(sorted(unknown))}, which is no track given; "
                       f"the tracks are: {', '.join(names)} (a track's name is its file name without the extension)")
    out = {}
    for name, s in tracks.items():
        if not isinstance(s, dict):
            raise MixError(f"{path.name}: the settings of {name} are a JSON object")
        bad = set(s) - set(RANGES)
        if bad:
            raise MixError(f"{path.name}: {name} has unknown setting(s) {', '.join(sorted(bad))}; "
                           f"a track takes: {', '.join(RANGES)}")
        for k, v in s.items():
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
                raise MixError(f"{path.name}: {name}.{k} is a number, not {v!r}")
            lo, hi = RANGES[k]
            if v < lo or (hi is not None and v > hi):
                where = f"from {_num(lo)} to {_num(hi)}" if hi is not None else f"{_num(lo)} or more"
                raise MixError(f"{path.name}: {name}.{k} is {where}, not {_num(v)}")
        out[name] = {k: float(v) for k, v in s.items()}
    return out


def loudness_target(raw) -> float | None:
    text = str(raw if raw is not None else "off").strip().lower().removesuffix("lufs").strip()
    if text in ("", "off", "none", "no", "false"):
        return None
    try:
        v = float(text)
    except ValueError:
        raise MixError(f"the loudness setting is off or a LUFS target such as -14, not {raw!r}") from None
    if not LOUDNESS[0] <= v <= LOUDNESS[1]:
        raise MixError(f"the loudness target is from {_num(LOUDNESS[0])} to {_num(LOUDNESS[1])} LUFS, not {_num(v)}")
    return v


def graph(tracks: list[Track], rate: int, seconds: float | None) -> str:
    """The filter graph: each input cut, faded, turned, panned and delayed,
    then all summed at their own levels (amix normalize=0)."""
    parts = []
    for i, t in enumerate(tracks):
        # a mono file plays at full level on both sides (ffmpeg's own upmix
        # would put it 3 dB lower)
        stereo = (["aformat=sample_fmts=fltp:channel_layouts=mono", "pan=stereo|c0=c0|c1=c0"] if t.channels == 1
                  else ["aformat=sample_fmts=fltp:channel_layouts=stereo"])
        chain = [*stereo, f"aresample={rate}"]
        if t.from_s or t.length_s is not None:
            trim = f"atrim=start={_num(t.from_s)}"
            if t.length_s is not None:
                trim += f":duration={_num(t.length_s)}"
            chain += [trim, "asetpts=PTS-STARTPTS"]
        if t.fade_in_s:
            chain.append(f"afade=t=in:st=0:d={_num(t.fade_in_s)}")
        if t.fade_out_s:
            d = min(t.fade_out_s, t.plays)
            chain.append(f"afade=t=out:st={_num(max(0.0, t.plays - d))}:d={_num(d)}")
        if t.gain_db:
            chain.append(f"volume={_num(t.gain_db)}dB")
        if t.pan:
            # a balance: -1 is the left channel only, +1 the right only
            left, right = (1.0 - t.pan, 1.0) if t.pan > 0 else (1.0, 1.0 + t.pan)
            chain.append(f"pan=stereo|c0={_num(left)}*c0|c1={_num(right)}*c1")
        if t.start_s:
            chain.append(f"adelay=delays={round(t.start_s * 1000)}:all=1")
        parts.append(f"[{i}:a]{','.join(chain)}[t{i}]")
    ins = "".join(f"[t{i}]" for i in range(len(tracks)))
    tail = f"amix=inputs={len(tracks)}:normalize=0:duration=longest:dropout_transition=0"
    if seconds is not None:
        tail += f",apad=whole_dur={_num(seconds)},atrim=duration={_num(seconds)}"
    parts.append(f"{ins}{tail}[mix]")
    return ";".join(parts)


def ff(ffmpeg: str, args: list[str], what: str) -> str:
    done = subprocess.run([ffmpeg, "-hide_banner", "-nostdin", "-nostats", *args], capture_output=True, text=True)
    if done.returncode != 0:
        print(done.stderr, file=sys.stderr)
        raise MixError(f"ffmpeg failed {what}: {done.stderr.strip().splitlines()[-1] if done.stderr.strip() else ''}")
    return done.stderr


def measure(ffmpeg: str, path: Path) -> dict:
    """Sample peak (dBFS, may be over 0 for a float file), true peak and
    integrated loudness."""
    log = ff(ffmpeg, ["-i", str(path), "-af",
                      "astats=measure_perchannel=none:measure_overall=Peak_level,ebur128=peak=true:framelog=quiet",
                      "-f", "null", "-"], f"measuring {path.name}")
    peak = re.findall(r"Peak level dB:\s*(-?[\d.]+|-?inf)", log)
    loud = re.findall(r"I:\s*(-?[\d.]+|-?inf) LUFS", log)
    true_peak = re.findall(r"Peak:\s*(-?[\d.]+|-?inf) dBFS", log)
    return {"peak_db": float(peak[-1]) if peak else float("-inf"),
            "lufs": float(loud[-1]) if loud else float("-inf"),
            "true_peak_db": float(true_peak[-1]) if true_peak else float("-inf")}


def handle(req: dict) -> dict:
    if req.get("command") != "mix":
        raise MixError(f"no command {req.get('command')!r}; the mixer has: mix")
    inp, cfg = req.get("inputs") or {}, req.get("config") or {}
    files = inp.get("tracks") or []
    files = [Path(p) for p in (files if isinstance(files, list) else [files])]
    if not files:
        raise MixError("give at least one track (--tracks <file>, once per file)")
    names = [p.stem for p in files]
    dupes = sorted({n for n in names if names.count(n) > 1})
    if dupes:
        same = [str(p) for p in files if p.stem in dupes]
        raise MixError(f"two tracks have the same name {', '.join(dupes)} ({'; '.join(same)}); "
                       "a track is named by its file name without the extension, so rename one")
    rate = int(cfg.get("sample_rate") or 48000)
    if rate not in (48000, 44100):
        raise MixError(f"the sample rate is 48000 or 44100, not {rate}")
    limiter = cfg.get("limiter", True) is not False
    target = loudness_target(cfg.get("loudness", "off"))
    seconds = inp.get("seconds")
    if seconds is not None:
        seconds = float(seconds)
        if not seconds > 0:
            raise MixError(f"seconds is the mix's length, more than 0, not {_num(seconds)}")
    mix_file = inp.get("mix")
    settings = read_mix(Path(mix_file) if mix_file else None, names)

    ffmpeg = find_ffmpeg()
    tracks = []
    for p in files:
        t = Track(p, p.stem, **settings.get(p.stem, {}))
        t.duration, t.channels = probe(ffmpeg, p)
        tracks.append(t)

    warnings = []
    for t in tracks:
        if t.plays <= 0:
            warnings.append(f"{t.name} plays nothing (from_s {_num(t.from_s)} s is past its end, "
                            f"{_num(t.duration)} s)")
        elif seconds is not None and t.start_s >= seconds:
            warnings.append(f"{t.name} starts at {_num(t.start_s)} s, after the mix ends at {_num(seconds)} s, "
                            "so it is not heard")
        elif seconds is not None and t.start_s + t.plays > seconds + 0.01:
            warnings.append(f"{t.name} is cut at {_num(seconds)} s")

    out = Path(req["out_dir"]) / OUT
    with tempfile.TemporaryDirectory(prefix="mixer-") as tmp:
        premix = Path(tmp) / "premix.wav"
        args = []
        for t in tracks:
            args += ["-i", str(t.path)]
        ff(ffmpeg, ["-y", *args, "-filter_complex", graph(tracks, rate, seconds), "-map", "[mix]",
                    "-c:a", "pcm_f32le", "-ar", str(rate), "-ac", "2", str(premix)], "mixing")
        before = measure(ffmpeg, premix)
        if before["peak_db"] > 0:
            warnings.append(f"the mix peaked at +{before['peak_db']:.1f} dBFS before the limiter"
                            + ("; the limiter caught it, but turn tracks down if it sounds squashed" if limiter
                               else " and clips, as the limiter is off: turn tracks down"))

        post = []
        if limiter:
            post.append(f"alimiter=limit={10 ** (LIMIT_DB / 20):.6f}:level=0:latency=1")
        if target is not None:
            pre = ",".join(post) or "anull"
            log = ff(ffmpeg, ["-i", str(premix), "-af",
                              f"{pre},loudnorm=I={_num(target)}:TP={_num(LIMIT_DB)}:LRA=11:print_format=json",
                              "-f", "null", "-"], "measuring loudness")
            found = re.search(r"\{[^{}]*\"input_i\"[^{}]*\}", log)
            m = json.loads(found.group(0)) if found else None
            if m and all(v not in ("-inf", "inf") for v in m.values() if isinstance(v, str)):
                post.append(f"loudnorm=I={_num(target)}:TP={_num(LIMIT_DB)}:LRA=11:measured_I={m['input_i']}"
                            f":measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                            f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
            else:
                warnings.append("the mix is silent or too short to measure, so the loudness target was skipped")
                target = None
        chain = ",".join([*post, f"aresample={rate}"])
        ff(ffmpeg, ["-y", "-i", str(premix), "-af", chain, "-c:a", "pcm_s16le", "-ar", str(rate), "-ac", "2",
                    str(out)], "writing the mix")

    with wave.open(str(out), "rb") as w:
        length = w.getnframes() / w.getframerate()
    after = measure(ffmpeg, out)
    loud = f"{after['lufs']:.1f} LUFS" if math.isfinite(after["lufs"]) else "silent"
    peak = f"{after['peak_db']:.1f} dBFS" if math.isfinite(after["peak_db"]) else "silent"
    note = f"{len(tracks)} track(s) mixed ({', '.join(t.name for t in tracks)}), {length:.2f} s, peak {peak}, {loud}"
    if target is not None:
        note += f" (target {_num(target)} LUFS)"
    if warnings:
        note += "; " + "; ".join(warnings)
    return {"outputs": {"audio": out.name}, "note": note[:2000]}


def main() -> int:
    try:
        req = json.loads(sys.stdin.read())
        answer = handle(req)
    except MixError as e:
        print(f"mixer: {e}", file=sys.stderr)
        return 1
    except (ValueError, KeyError, TypeError) as e:
        print(f"mixer: the request is not what the plugin API gives: {e}", file=sys.stderr)
        return 1
    print(json.dumps(answer))
    return 0


if __name__ == "__main__":
    sys.exit(main())
