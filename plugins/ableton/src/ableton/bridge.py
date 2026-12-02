"""The client side of the ReminiscorDirector Remote Script: where it is
installed, its settings, and one call to it over 127.0.0.1."""

from __future__ import annotations

import json
import os
import re
import socket
import subprocess
import sys
from pathlib import Path

SCRIPT = "ReminiscorDirector"
DEFAULT_PORT = 16620
SURFACE_HINT = ("in Live: Settings → Link, Tempo & MIDI → Control Surface, pick ReminiscorDirector "
                "(Input and Output: None)")


class BridgeError(Exception):
    """Something the creator or Claude can act on, said in words."""


def _prefs_roots() -> list[Path]:
    if sys.platform == "darwin":
        return [Path.home() / "Library" / "Preferences" / "Ableton"]
    if os.name == "nt":
        return [Path(os.environ.get("APPDATA", Path.home() / "AppData" / "Roaming")) / "Ableton"]
    return []


def _library_from_prefs() -> Path | None:
    """The User Library the newest Live on this computer uses, from its Library.cfg."""
    cfgs = []
    for root in _prefs_roots():
        cfgs += list(root.glob("Live */Library.cfg")) + list(root.glob("Live */Preferences/Library.cfg"))
    for cfg in sorted(cfgs, key=lambda p: p.stat().st_mtime, reverse=True):
        text = cfg.read_text(errors="replace")
        block = re.search(r"<UserLibrary>(.*?)</UserLibrary>", text, re.S)
        if not block:
            continue
        path = re.search(r'<ProjectPath Value="([^"]*)"', block.group(1))
        name = re.search(r'<ProjectName Value="([^"]*)"', block.group(1))
        if path and path.group(1):
            lib = Path(path.group(1)) / (name.group(1) if name and name.group(1) else "User Library")
            if lib.is_dir():
                return lib
    return None


def user_library(config: dict) -> Path:
    given = str(config.get("user_library") or "").strip()
    if given:
        return Path(given).expanduser()
    found = _library_from_prefs()
    if found:
        return found
    if os.name == "nt":
        return Path.home() / "Documents" / "Ableton" / "User Library"
    return Path.home() / "Music" / "Ableton" / "User Library"


def script_dir(config: dict) -> Path:
    return user_library(config) / "Remote Scripts" / SCRIPT


def installed(config: dict) -> dict:
    """The installed script's settings.json ({port, token}), or a BridgeError."""
    path = script_dir(config) / "settings.json"
    try:
        got = json.loads(path.read_text())
    except (OSError, ValueError):
        raise BridgeError(f"the Live bridge is not installed ({path} is missing): run "
                          "`reminiscor-director plugin run ableton install` first") from None
    if not got.get("token"):
        raise BridgeError(f"{path} has no token: run `plugin run ableton install` again, then restart Live")
    return got


def live_running() -> bool | None:
    """True or False when we can tell, None when we can't."""
    try:
        if sys.platform == "darwin":
            out = subprocess.run(["ps", "-axo", "comm"], capture_output=True, text=True, timeout=5).stdout
            return any("Ableton Live" in line and line.rstrip().endswith("/Live") for line in out.splitlines())
        if os.name == "nt":
            out = subprocess.run(["tasklist", "/FO", "CSV", "/NH"], capture_output=True, text=True, timeout=10).stdout
            return "Ableton Live" in out
    except (OSError, subprocess.SubprocessError):
        return None
    return None


class Bridge:
    """One connection to the Remote Script; NDJSON, one line each way."""

    def __init__(self, config: dict, timeout: float = 20.0):
        s = installed(config)
        self.port = int(s.get("port") or DEFAULT_PORT)
        self.token = str(s["token"])
        try:
            self.sock = socket.create_connection(("127.0.0.1", self.port), timeout=timeout)
        except OSError:
            running = live_running()
            if running is False:
                raise BridgeError("Ableton Live is not open: ask the creator to open it (with the set to "
                                  "work in), then try again") from None
            raise BridgeError(f"Live does not answer on port {self.port}. Either the control surface isn't "
                              f"selected ({SURFACE_HINT}), or Live was already open when the bridge was "
                              "installed: restart Live.") from None
        self.sock.settimeout(timeout)
        self.rfile = self.sock.makefile("rb")

    def __enter__(self) -> Bridge:
        return self

    def __exit__(self, *exc) -> None:
        self.close()

    def close(self) -> None:
        try:
            self.rfile.close()
            self.sock.close()
        except OSError:
            pass

    def _send(self, msg: dict) -> dict:
        msg = {**msg, "token": self.token}
        try:
            self.sock.sendall(json.dumps(msg).encode() + b"\n")
            line = self.rfile.readline()
        except socket.timeout:
            raise BridgeError("Live took too long to answer (is a dialog open in Live?)") from None
        except OSError as e:
            raise BridgeError(f"the connection to Live broke: {e}") from None
        if not line:
            raise BridgeError("Live closed the connection (another client may be connected, or Live is "
                              "quitting)")
        got = json.loads(line)
        if got.get("auth") is False:
            raise BridgeError("Live refused the token: it loaded an older install of the bridge. "
                              "Restart Live.")
        return got

    def ping(self) -> bool:
        return bool(self._send({"ping": True}).get("pong"))

    def run(self, code: str):
        """Run Python in Live; the value of an expression or of `result`."""
        got = self._send({"code": code})
        if got.get("status") != "ok":
            msg = got.get("error") or "unknown error"
            tb = (got.get("traceback") or "").strip().splitlines()
            where = next((t.strip() for t in reversed(tb) if t.strip().startswith('File "<string>"')), "")
            extra = f" ({where})" if where else ""
            warn = f". {got['warning']}" if got.get("warning") else ""
            raise BridgeError(f"in Live: {msg}{extra}{warn}")
        return got.get("result")


def code(body: str, **params) -> str:
    """Live-side code with `P`, the params, as JSON."""
    return f"P = json.loads({json.dumps(json.dumps(params))})\n{body}"
