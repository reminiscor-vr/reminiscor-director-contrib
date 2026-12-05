"""A guard between the plugin and one ffmpeg or ffprobe:

    python -m timeline.guard <plugin pid> [--rm <file>] -- ffmpeg …

It runs the program as its child, in the process group media.run made for
it, and stops it (TERM, then KILL after a few seconds) when it is told to
stop or when the plugin is gone: a plugin killed outright (`kill -9`, the
director's timeout) runs no handler of its own, and ffmpeg would go on alone.
With --rm, the file the program was writing goes too when it is stopped.
Its exit code is the program's."""

from __future__ import annotations

import os
import signal
import subprocess
import sys

GRACE_S = 3.0


def main() -> int:
    argv = sys.argv[1:]
    try:
        watch = int(argv.pop(0))
        remove = None
        if argv[0] == "--rm":
            remove = argv[1]
            del argv[:2]
        if argv.pop(0) != "--" or not argv:
            raise ValueError
    except (ValueError, IndexError):
        print("usage: python -m timeline.guard <pid> [--rm <file>] -- program …", file=sys.stderr)
        return 2
    child = subprocess.Popen(argv)

    def stop(signum=signal.SIGTERM, _frame=None):
        if child.poll() is None:
            child.terminate()
            try:
                child.wait(GRACE_S)
            except subprocess.TimeoutExpired:
                child.kill()
                child.wait()
        if remove:
            try:
                os.unlink(remove)
            except OSError:
                pass
        os._exit(128 + int(signum))

    for sig in (signal.SIGTERM, signal.SIGINT, signal.SIGHUP):
        signal.signal(sig, stop)
    while True:
        try:
            return child.wait(timeout=0.5)
        except subprocess.TimeoutExpired:
            pass
        if os.getppid() != watch:  # the plugin is gone: we were handed to another parent
            stop()  # print nothing: stderr was the plugin's pipe, and writing to it now fails


if __name__ == "__main__":
    sys.exit(main())
