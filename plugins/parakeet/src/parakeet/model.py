# SPDX-License-Identifier: Apache-2.0
"""The sound and the model: ffmpeg makes the source 16 kHz mono WAV, the
Silero voice activity detector cuts it at pauses, and Parakeet TDT 0.6B v3
(NVIDIA, CC-BY-4.0; its ONNX export, int8) hears each stretch on the CPU
through onnx-asr.

Cutting at pauses first matters: given a whole file the model keeps to the
language it started in and misses speech in another after it, and long
files are beyond what it takes at once. Silence and noise never reach it.

The weights are fetched on the first run, at pinned revisions, into the
plugin's own data folder the director passes as REMINISCOR_PLUGIN_DATA
(`<data>/plugins/.data/parakeet`): it outlives updates, its size shows on the
plugin's card, and `plugin remove` deletes it."""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import wave
from pathlib import Path

from .transcript import Piece

RATE = 16000
ASR_REPO = "istupakov/parakeet-tdt-0.6b-v3-onnx"   # NVIDIA's model exported to ONNX, CC-BY-4.0
ASR_REVISION = "8f23f0c03c8761650bdb5b40aaf3e40d2c15f1ce"
ASR_FILES = ["config.json", "vocab.txt", "encoder-model.int8.onnx", "decoder_joint-model.int8.onnx"]
VAD_REPO = "istupakov/silero-vad-onnx"              # Silero VAD, MIT
VAD_REVISION = "b3e3ee3cce4c11ceb63b1a0b229d916069c1ddf6"
VAD_FILES = ["config.json", "silero_vad.onnx"]
MODEL = "nvidia/parakeet-tdt-0.6b-v3 (CC-BY-4.0), ONNX int8 export istupakov/parakeet-tdt-0.6b-v3-onnx, Silero VAD"
CACHE_ENV = "PARAKEET_CACHE"  # overrides where the weights go (tests)
DATA_ENV = "REMINISCOR_PLUGIN_DATA"  # the plugin's own data folder, given by the director


class Refused(Exception):
    """What the creator gave can't be heard; said back as the answer's error."""


def ffmpeg() -> str:
    """The director's ffmpeg (REMINISCOR_FFMPEG); on PATH when run by hand."""
    given = os.environ.get("REMINISCOR_FFMPEG")
    if given and Path(given).is_file():
        return given
    found = shutil.which("ffmpeg")
    if not found:
        raise Refused("no ffmpeg: the director passes its own as REMINISCOR_FFMPEG; run `reminiscor-director setup`")
    return found


def to_wav(media: Path, wav: Path) -> float:
    """The source's first sound track as 16 kHz mono 16-bit WAV; its length in seconds."""
    done = subprocess.run([ffmpeg(), "-v", "error", "-nostdin", "-y", "-i", str(media), "-map", "0:a:0", "-vn",
                           "-ac", "1", "-ar", str(RATE), "-c:a", "pcm_s16le", str(wav)],
                          capture_output=True, text=True)
    if done.returncode != 0:
        tail = " / ".join(done.stderr.strip().splitlines()[-2:])
        if "matches no streams" in done.stderr or "does not contain any stream" in done.stderr:
            raise Refused(f"{media.name} has no sound")
        raise Refused(f"ffmpeg could not read the sound of {media.name}: {tail}")
    with wave.open(str(wav), "rb") as w:
        return w.getnframes() / w.getframerate()


def cache_dir() -> Path:
    """Where the weights live: PARAKEET_CACHE, else `weights` in the plugin's
    data folder (REMINISCOR_PLUGIN_DATA), else the Hugging Face cache, for a
    run by hand."""
    if os.environ.get(CACHE_ENV):
        return Path(os.environ[CACHE_ENV])
    if os.environ.get(DATA_ENV):
        return Path(os.environ[DATA_ENV]) / "weights"
    return Path(os.environ.get("HF_HUB_CACHE") or Path.home() / ".cache" / "huggingface" / "hub")


def fetch(cache: Path) -> tuple[Path, Path]:
    """The model's and the detector's folders, downloaded once."""
    from huggingface_hub import snapshot_download

    os.environ.setdefault("HF_HUB_DISABLE_TELEMETRY", "1")
    try:
        asr = snapshot_download(ASR_REPO, revision=ASR_REVISION, cache_dir=cache, allow_patterns=ASR_FILES,
                                local_files_only=True)
        vad = snapshot_download(VAD_REPO, revision=VAD_REVISION, cache_dir=cache, allow_patterns=VAD_FILES,
                                local_files_only=True)
        return Path(asr), Path(vad)
    except Exception:  # noqa: BLE001: not there yet, or partly
        pass
    print(f"parakeet: fetching the model's weights (about 0.7 GB, once) into {cache}", file=sys.stderr, flush=True)
    try:
        asr = snapshot_download(ASR_REPO, revision=ASR_REVISION, cache_dir=cache, allow_patterns=ASR_FILES)
        vad = snapshot_download(VAD_REPO, revision=VAD_REVISION, cache_dir=cache, allow_patterns=VAD_FILES)
    except Exception as e:  # noqa: BLE001: network, disk
        raise Refused(f"could not download the model's weights from Hugging Face into {cache}: {e}") from None
    return Path(asr), Path(vad)


def hear(wav: Path, cache: Path) -> list[Piece]:
    """Every stretch of speech in the WAV, as the model heard it."""
    import onnx_asr

    asr_dir, vad_dir = fetch(cache)
    cpu = ["CPUExecutionProvider"]
    model = onnx_asr.load_model("nemo-parakeet-tdt-0.6b-v3", asr_dir, quantization="int8", providers=cpu)
    vad = onnx_asr.load_vad("silero", vad_dir, providers=cpu)
    pieces = []
    for r in model.with_vad(vad).with_timestamps().recognize(str(wav)):
        pieces.append(Piece(start=float(r.start), end=float(r.end), text=r.text or "",
                            tokens=list(r.tokens or []), timestamps=[float(x) for x in r.timestamps or []],
                            logprobs=[float(x) for x in r.logprobs or []]))
    return pieces
