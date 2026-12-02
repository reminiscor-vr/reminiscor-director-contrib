"""The ableton plugin's program: one JSON request on stdin, one JSON answer
on stdout (reminiscor-director plugin API 1). Each command talks to the
ReminiscorDirector Remote Script inside Live."""

from __future__ import annotations

import json
import os
import re
import secrets
import shutil
import subprocess
import sys
import time
from pathlib import Path

from .bridge import SCRIPT, SURFACE_HINT, Bridge, BridgeError, code, installed, live_running, script_dir, \
    user_library

GUIDE = "Film (guide)"  # the track `prepare` puts the film's sound on
CUTS = "Film cuts"  # the track `prepare` marks the shots on, one empty MIDI clip each
RENDER = "Render (resample)"  # the track `render` records into, removed after
TAIL = 0.25  # seconds recorded past the end, so the last note isn't clipped by the stop
NOTE_MAX = 1900


def log(msg: str) -> None:
    print(msg, file=sys.stderr, flush=True)


# ── install ─────────────────────────────────────────────────────────────────


def install(inputs: dict, config: dict, out: Path) -> dict:
    lib = user_library(config)
    if not lib.is_dir():
        raise BridgeError(f"no Live User Library at {lib}: set the plugin's `user_library` setting to the folder "
                          "Live shows in Settings → Library → Location of User Library")
    src = Path(__file__).parent / "live" / SCRIPT
    dst = script_dir(config)
    port = int(config.get("port") or 16620)
    try:
        old = installed(config)
    except BridgeError:
        old = {}
    same = old.get("port") == port and old.get("token")
    token = old["token"] if same else secrets.token_urlsafe(24)
    dst.mkdir(parents=True, exist_ok=True)
    before = (dst / "__init__.py").read_bytes() if (dst / "__init__.py").is_file() else None
    for f in src.iterdir():
        if f.is_file():
            shutil.copy2(f, dst / f.name)
    shutil.rmtree(dst / "__pycache__", ignore_errors=True)
    settings = dst / "settings.json"
    settings.write_text(json.dumps({"port": port, "token": token}))
    if os.name != "nt":
        settings.chmod(0o600)
    changed = before != (src / "__init__.py").read_bytes() or not same
    running = live_running()
    lines = [f"Installed the Live bridge in {dst} (port {port})."]
    if running and changed:
        lines.append("Live is open: quit and reopen it so it loads the bridge.")
    elif running is False:
        lines.append("Open Live.")
    lines.append(f"Once, {SURFACE_HINT}. Live remembers it.")
    lines.append("Then `plugin run ableton status` should say the bridge answers.")
    report = " ".join(lines)
    return {"outputs": {"report": report}, "note": report}


# ── status ──────────────────────────────────────────────────────────────────

STATUS = r"""
def clips(t):
    try:
        return list(t.arrangement_clips)
    except Exception:
        return []
spb = 60.0 / song.tempo
result = {
    "live": "%d.%d.%d" % (app.get_major_version(), app.get_minor_version(), app.get_bugfix_version()),
    "tempo": round(song.tempo, 3),
    "signature": "%d/%d" % (song.signature_numerator, song.signature_denominator),
    "playing": song.is_playing,
    "tracks": [{"name": t.name, "kind": "group" if t.is_foldable else "midi" if t.has_midi_input else "audio",
                "arrangement_clips": len(clips(t)),
                "ends_s": round(max([c.end_time for c in clips(t)] or [0]) * spb, 2)}
               for t in song.tracks],
    "locators": [{"name": c.name, "s": round(c.time * spb, 3), "beat": round(c.time, 3)} for c in song.cue_points],
    "can_add_audio": bool(song.tracks) and hasattr(song.tracks[0], "create_audio_clip"),
}
"""


def status(inputs: dict, config: dict, out: Path) -> dict:
    with Bridge(config) as b:
        b.ping()
        s = b.run(STATUS)
    tracks = ", ".join(f"{t['name']} ({t['kind']}, {t['arrangement_clips']} clips)" for t in s["tracks"]) or "none"
    locs = ", ".join(f"{c['name'] or '—'} @ {c['s']} s" for c in s["locators"]) or "none"
    report = (f"Live {s['live']} answers on port {b.port}. Tempo {s['tempo']} BPM, {s['signature']}, "
              f"{'playing' if s['playing'] else 'stopped'}. Tracks: {tracks}. Locators: {locs}.")
    if not s["can_add_audio"]:
        report += " This Live can't place audio files from the API (Track.create_audio_clip): `prepare` can set " \
                  "the tempo, but not the guide or the cuts; update Live to 12.2 or later."
    return {"outputs": {"report": report}, "note": report[:NOTE_MAX]}


# ── exec ────────────────────────────────────────────────────────────────────


def run_exec(inputs: dict, config: dict, out: Path) -> dict:
    with Bridge(config) as b:
        got = b.run(inputs["code"])
    text = got if isinstance(got, str) else json.dumps(got, ensure_ascii=False, indent=1)
    note = text if len(text) <= NOTE_MAX else text[:NOTE_MAX] + "…"
    return {"outputs": {"result": text}, "note": note}


# ── prepare ─────────────────────────────────────────────────────────────────


def parse_time(tok: str) -> float:
    """12.5, 1:02.5 or 0:01:02.5 as seconds."""
    parts = tok.split(":")
    if len(parts) > 3 or not all(re.fullmatch(r"\d+(\.\d+)?", p) for p in parts):
        raise ValueError(tok)
    s = 0.0
    for p in parts:
        s = s * 60 + float(p)
    return s


def parse_cues(text: str | None) -> list[tuple[float, str]]:
    """Cut times from `12.5, 20, 33` or one per line with a label: `12.5 door opens`."""
    if not text or not text.strip():
        return []
    pieces = []
    for line in re.split(r"[\n;]", text):
        line = line.strip()
        if not line:
            continue
        if re.fullmatch(r"[\d.:\s,]+", line):
            pieces += [(p.strip(), "") for p in line.split(",") if p.strip()]
        else:
            tok, _, label = line.partition(" ")
            pieces.append((tok.rstrip(",:-"), label.strip(" -–:,")))
    cues = []
    for tok, label in pieces:
        try:
            cues.append((parse_time(tok), label))
        except ValueError:
            raise BridgeError(f"cues: {tok!r} is no time; give seconds (12.5) or m:ss (1:02.5), "
                              "one per line with an optional label") from None
    return sorted(set(cues))


def tool(name: str) -> str:
    found = shutil.which(name)
    if not found:
        raise BridgeError(f"no {name} on PATH: run `reminiscor-director setup`")
    return found


def film_sound(film: Path, out: Path) -> tuple[Path | None, float]:
    """The film's sound as a WAV in `out` (None when it has none), and its length in seconds."""
    probe = subprocess.run([tool("ffprobe"), "-v", "error", "-show_entries", "format=duration:stream=codec_type",
                            "-of", "json", str(film)], capture_output=True, text=True)
    if probe.returncode != 0:
        raise BridgeError(f"{film.name} is no video ffmpeg can read: {probe.stderr.strip()[-300:]}")
    info = json.loads(probe.stdout or "{}")
    length = float((info.get("format") or {}).get("duration") or 0)
    if not any(s.get("codec_type") == "audio" for s in info.get("streams") or []):
        return None, length
    wav = out / f"{film.stem}_sound.wav"
    done = subprocess.run([tool("ffmpeg"), "-y", "-v", "error", "-i", str(film), "-vn", "-ac", "2", "-ar", "48000",
                           "-c:a", "pcm_s24le", str(wav)], capture_output=True, text=True)
    if done.returncode != 0:
        raise BridgeError(f"could not take the sound out of {film.name}: {done.stderr.strip()[-300:]}")
    return wav, length


PREPARE = r"""
song.stop_playing()
if P["tempo"]:
    song.tempo = P["tempo"]
spb = 60.0 / (P["tempo"] or song.tempo)
placed = False
if P["wav"]:
    olds = [t for t in song.tracks if t.name == P["guide"]]
    song.create_audio_track(0)
    g = song.tracks[0]
    g.name = P["guide"]
    clip = g.create_audio_clip(P["wav"], 0.0) or g.arrangement_clips[0]
    clip.warping = False
    clip.name = P["name"]
    placed = True
    for t in olds:
        song.delete_track(list(song.tracks).index(t))
marked = 0
if P["cues"] is not None:
    olds = [t for t in song.tracks if t.name == P["cuts"]]
    at = 1 if find_track(P["guide"]) else 0
    song.create_midi_track(at)
    k = song.tracks[at]
    k.name = P["cuts"]
    cues = P["cues"]
    for i, (s, label) in enumerate(cues):
        end = cues[i + 1][0] if i + 1 < len(cues) else max(P["length"], s + 2 * spb)
        c = k.create_midi_clip(s / spb, (end - s) / spb)
        c.name = ("cut %d %s" % (i + 1, label)).strip()
        marked += 1
    for t in olds:
        song.delete_track(list(song.tracks).index(t))
try:
    app.view.show_view("Arranger")
except Exception:
    pass
result = {"tempo": P["tempo"] or song.tempo, "placed": placed, "marked": marked}
"""


def prepare(inputs: dict, config: dict, out: Path) -> dict:
    film = Path(inputs["film"])
    cues = parse_cues(inputs.get("cues"))
    tempo = inputs.get("tempo")
    if tempo is not None and not 20 <= tempo <= 999:
        raise BridgeError(f"tempo {tempo} is outside Live's 20–999 BPM")
    wav, length = film_sound(film, out)
    with Bridge(config) as b:
        can = b.run('bool(song.tracks) and hasattr(song.tracks[0], "create_audio_clip")')
        if cues and not b.run('bool(song.tracks) and hasattr(song.tracks[0], "create_midi_clip")'):
            raise BridgeError("this Live can't place Arrangement clips from the API (needs Live 12): leave out "
                              "--cues, or update Live")
        if wav and not can:
            wav_note = "this Live can't place audio from the API (needs 12.2+): drag the film in by hand"
            use_wav = None
        else:
            wav_note = "" if wav else f"{film.name} has no sound, so there is no guide track"
            use_wav = str(wav) if wav else None
        got = b.run(code(PREPARE, tempo=tempo, wav=use_wav, guide=GUIDE, cuts=CUTS, name=film.stem, length=length,
                         cues=[list(c) for c in cues] if cues else None))
    parts = [f"Tempo {got['tempo']:g} BPM."]
    if got["placed"]:
        parts.append(f"The film's sound ({length:.1f} s) is on the track \"{GUIDE}\" from bar 1, unwarped, so it "
                     "stays in sync at any tempo; `render` mutes it.")
    if wav_note:
        parts.append(wav_note[0].upper() + wav_note[1:] + ".")
    if cues:
        parts.append(f"The track \"{CUTS}\" has one empty clip per shot, from its cut to the next, named "
                     + ", ".join(f"cut {i + 1} @ {s:g} s" for i, (s, _) in enumerate(cues))
                     + ". Locators aren't used: Live snaps them to the grid.")
    parts.append("To see the picture in Live, drag the film file into the Arrangement at bar 1 by hand (the API "
                 "can't place video).")
    report = " ".join(parts)
    return {"outputs": {"report": report}, "note": report[:NOTE_MAX]}


# ── render ──────────────────────────────────────────────────────────────────

RENDER_START = r"""
def clips(t):
    try:
        return list(t.arrangement_clips)
    except Exception:
        return []
song.stop_playing()
for i in range(len(song.tracks) - 1, -1, -1):
    if song.tracks[i].name == P["render"] and len(song.tracks) > 1:
        song.delete_track(i)
spb = 60.0 / song.tempo
guide = find_track(P["guide"])
end = P["end"]
if end is None:
    if guide and clips(guide):
        end = max(c.end_time for c in clips(guide)) * spb
    else:
        ends = [c.end_time for t in song.tracks for c in clips(t)]
        end = max(ends) * spb if ends else None
if not end or end <= P["start"]:
    raise ValueError("nothing to render: the Arrangement is empty before the end; give --end in seconds")
state = {"metronome": song.metronome, "loop": song.loop, "start_time": song.start_time,
         "guide_mute": guide.mute if guide else None,
         "armed": [t.name for t in song.tracks if t.can_be_armed and t.arm]}
routes = []
song.create_audio_track(-1)
r = song.tracks[len(song.tracks) - 1]
r.name = P["render"]
routes = [x for x in r.available_input_routing_types if x.display_name.lower() == "resampling"]
if not routes:
    song.delete_track(len(song.tracks) - 1)
    raise ValueError("this Live has no Resampling input")
song.metronome = False
song.loop = False
if guide:
    guide.mute = True
for t in song.tracks:
    if t.can_be_armed and t.arm and t is not r:
        t.arm = False
r.input_routing_type = routes[0]
r.current_monitoring_state = 2
r.arm = True
song.back_to_arranger = False
song.start_time = P["start"] / spb
result = {"state": state, "end": end, "spb": spb}
"""

# Stopped, Live ignores song.current_song_time: start_playing() and continue_playing() start from the
# start marker (song.start_time) or the last stop. So render sets start_time, then plays in a second call.
RENDER_GO = "song.record_mode = True\nsong.start_playing()\nresult = True"

RENDER_STOP = "song.stop_playing()\nsong.record_mode = False\nresult = True"

RENDER_FILE = r"""
r = find_track(P["render"])
result = [(c.file_path, c.start_time) for c in r.arrangement_clips] if r else None
"""

RENDER_RESTORE = r"""
S = P["state"]
song.stop_playing()
song.record_mode = False
for i in range(len(song.tracks) - 1, -1, -1):
    if song.tracks[i].name == P["render"] and len(song.tracks) > 1:
        song.delete_track(i)
song.metronome = S["metronome"]
song.loop = S["loop"]
g = find_track(P["guide"])
if g and S["guide_mute"] is not None:
    g.mute = S["guide_mute"]
for t in song.tracks:
    if t.name in S["armed"] and t.can_be_armed:
        t.arm = True
song.start_time = S["start_time"]
result = True
"""


def settle(path: Path, wait: float = 10.0) -> None:
    """Wait until Live has finished writing the recording."""
    last, deadline = -1, time.time() + wait
    while time.time() < deadline:
        size = path.stat().st_size if path.is_file() else -1
        if size > 0 and size == last:
            return
        last = size
        time.sleep(0.5)
    if not path.is_file():
        raise BridgeError(f"Live recorded to {path}, but the file isn't there")


def render(inputs: dict, config: dict, out: Path) -> dict:
    start = float(inputs.get("start") or 0.0)
    end = inputs.get("end")
    if start < 0 or (end is not None and end <= start):
        raise BridgeError("render: start must be ≥ 0 and end after start (both in seconds)")
    with Bridge(config, timeout=30) as b:
        go = b.run(code(RENDER_START, start=start, end=end, guide=GUIDE, render=RENDER))
        state, end, spb = go["state"], float(go["end"]), float(go["spb"])
        seconds = end - start
        log(f"recording {start:g}–{end:g} s ({seconds:.1f} s) in real time")
        try:
            b.run(RENDER_GO)
            deadline = time.time() + seconds * 1.5 + 30
            began = time.time()
            while True:
                # a count-in (Settings → Record; read-only from the API) isn't playing yet
                playing, beat, counting = b.run(
                    "(song.is_playing, song.current_song_time, getattr(song, 'is_counting_in', False))")
                if counting:
                    began = time.time()
                    time.sleep(0.25)
                    continue
                if playing and beat * spb >= end + TAIL:
                    break
                if not playing and time.time() - began > 2:
                    raise BridgeError("playback stopped before the end (did someone press Stop in Live?)")
                if time.time() > deadline:
                    raise BridgeError("Live's playhead isn't moving: is Live's audio device on (Settings → Audio)?")
                time.sleep(0.25)
            b.run(RENDER_STOP)
            files = None
            for _ in range(40):
                files = b.run(code(RENDER_FILE, render=RENDER))
                if files:
                    break
                time.sleep(0.25)
            if not files:
                raise BridgeError("Live recorded nothing: is an audio device chosen in Settings → Audio?")
            rec, at = Path(files[0][0]), float(files[0][1]) * spb
            settle(rec)
            lead = start - at  # > 0: the recording began early; < 0: late, pad with silence
            dst = out / "ableton.wav"
            ff = shutil.which("ffmpeg")
            if ff:
                align = ["-ss", f"{lead:.4f}"] if lead > 0 else \
                    ["-af", f"adelay={-lead * 1000:.1f}:all=1"] if lead < 0 else []
                done = subprocess.run([ff, "-y", "-v", "error", "-i", str(rec), *align, "-t", f"{seconds:.3f}",
                                       "-c:a", "pcm_s24le", str(dst)], capture_output=True, text=True)
                if done.returncode != 0:
                    raise BridgeError(f"could not convert the recording: {done.stderr.strip()[-300:]}")
            else:
                dst = out / f"ableton{rec.suffix}"
                shutil.copy2(rec, dst)
        finally:
            try:
                b.run(code(RENDER_RESTORE, state=state, guide=GUIDE, render=RENDER))
            except BridgeError as e:
                log(f"could not put the set back as it was: {e}")
    log(f"the recording began {abs(lead):.3f} s {'before' if lead >= 0 else 'after'} {start:g} s; aligned")
    note = (f"Recorded {start:g}–{end:g} s ({seconds:.1f} s) of the Arrangement from Live's master, without "
            f"\"{GUIDE}\". It starts at {start:g} s of the film: place it there on the timeline.")
    return {"outputs": {"audio": dst.name}, "note": note}


COMMANDS = {"install": install, "status": status, "exec": run_exec, "prepare": prepare, "render": render}


def main() -> int:
    try:
        req = json.loads(sys.stdin.read())
        cmd = req.get("command") or (sys.argv[1] if len(sys.argv) > 1 else "")
        fn = COMMANDS.get(cmd)
        if not fn:
            raise BridgeError(f"no command {cmd!r}; there are {', '.join(COMMANDS)}")
        answer = fn(req.get("inputs") or {}, req.get("config") or {}, Path(req["out_dir"]))
    except BridgeError as e:
        log(f"ableton: {e}")
        return 1
    print(json.dumps(answer, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
