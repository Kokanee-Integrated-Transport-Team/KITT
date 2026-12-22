"""Is this KITT session remote? (N14, D-375 widened by D-496 and D-497.)

Remote means the keyboard or the screen may not be at the layout: an SSH or mosh login, a tmux or screen
session (one started at the Pi can later be attached from another computer), or a screen-sharing server
running on the Pi (D-496: running counts, whether or not a viewer is connected). Under D-497 every remote
KITT LINK session is view only in every mode (normal, admin and developer); every stop stays (D-495).

Reads the environment and /proc only. Fails closed (D-001): if this program's own /proc entry, or the
/proc listing, cannot be read, the answer is a reason, so the session counts as remote. Best effort, as
N14 says: a screen-sharing server that is not in SCREEN_SHARE_SERVERS is not caught.

REMOTE_PARENTS, _REMOTE_ENV, _MAX_ANCESTORS, _stat and remote_ancestor moved here unchanged from
supervised_drive.py, which imports them back under the same names.
"""

from __future__ import annotations

import os
import pathlib
from typing import Mapping, Optional, Tuple

# Parent processes that mean the keyboard may not be at the layout: an SSH or mosh login, or a tmux or screen
# session (one started at the Pi can later be attached from another computer).
REMOTE_PARENTS = frozenset({"sshd", "sshd-session", "sshd-auth", "dropbear", "mosh-server",
                            "tmux", "tmux: server", "screen", "SCREEN"})
_REMOTE_ENV = ("SSH_CONNECTION", "SSH_TTY", "SSH_CLIENT", "TMUX", "STY")
_MAX_ANCESTORS = 64

# Screen-sharing servers, as /proc/<pid>/comm shows them (the kernel cuts comm to 15 characters).
# All nine names are UNVERIFIED, wayvnc included: nothing records a reading on the Pi (docs/permission-modes.md,
# section 4.2). Each must be confirmed with `ps -eo comm` on the Pi while its server is running, before power
# returns, and this set corrected (task H-pi-screenshare-names).
SCREEN_SHARE_SERVERS = frozenset({
    "wayvnc",            # UNVERIFIED (wayvnc, the Raspberry Pi OS default VNC server)
    "rpi-connect",       # UNVERIFIED (Raspberry Pi Connect)
    "rpi-connectd",      # UNVERIFIED (Raspberry Pi Connect)
    "rpi-connect-wayv",  # UNVERIFIED (Raspberry Pi Connect wayvnc helper; matched on its 15-character cut)
    "vncserver-x11-c",   # UNVERIFIED (RealVNC vncserver-x11-core, cut to 15 characters by comm)
    "vncserver-x11-s",   # UNVERIFIED (RealVNC vncserver-x11-serviced, cut to 15 characters by comm)
    "x11vnc",            # UNVERIFIED (x11vnc)
    "Xvnc",              # UNVERIFIED (TigerVNC or RealVNC virtual desktop)
    "xrdp",              # UNVERIFIED (xrdp remote desktop)
})
_COMM_LEN = 15


def _stat(proc: pathlib.Path, pid: int) -> Tuple[str, int]:
    """(comm, ppid) from /proc/<pid>/stat. The name is between the first "(" and the last ")"."""
    text = (proc / str(pid) / "stat").read_text(encoding="utf-8", errors="replace")
    comm = text[text.index("(") + 1:text.rindex(")")]
    return comm, int(text[text.rindex(")") + 1:].split()[1])


def remote_ancestor(pid: Optional[int] = None, proc="/proc") -> Optional[str]:
    """The name of the first parent process in REMOTE_PARENTS (sshd, tmux, ...), or None. Walks
    /proc/<pid>/stat up to init; reads /proc only. If this program's own entry cannot be read, the answer
    is "unknown" (refused), because then nothing shows that the keyboard is at the layout."""
    proc = pathlib.Path(proc)
    pid = os.getpid() if pid is None else pid
    seen = set()
    first = True
    while pid > 1 and pid not in seen and len(seen) < _MAX_ANCESTORS:
        seen.add(pid)
        try:
            comm, ppid = _stat(proc, pid)
        except (OSError, ValueError, IndexError):
            return "unknown (could not read /proc)" if first else None   # a parent that just exited: stop
        if comm in REMOTE_PARENTS:
            return comm
        first = False
        pid = ppid
    return None


def screen_share_server(proc="/proc") -> Optional[str]:
    """The comm name of a running screen-sharing server (SCREEN_SHARE_SERVERS), or None. If /proc cannot
    be listed, the answer is "unknown (could not list /proc)", which counts as remote (fail closed).
    A process that exits while being read is skipped."""
    proc = pathlib.Path(proc)
    names = {name[:_COMM_LEN] for name in SCREEN_SHARE_SERVERS}
    try:
        entries = [entry for entry in proc.iterdir() if entry.name.isdigit()]
    except OSError:
        return "unknown (could not list /proc)"
    for entry in entries:
        try:
            comm = (entry / "comm").read_text(encoding="utf-8", errors="replace").strip()
        except OSError:
            continue
        if comm in names:
            return comm
    return None


def remote_reason(environ: Optional[Mapping[str, str]] = None, proc="/proc",
                  pid: Optional[int] = None) -> Optional[str]:
    """Why this session counts as remote, or None while it is local. The first of: a variable in
    _REMOTE_ENV; a remote parent process; a running screen-sharing server (D-496). Never raises: any
    error gives a reason (fail closed, D-001)."""
    try:
        environ = os.environ if environ is None else environ
        found = next((name for name in _REMOTE_ENV if environ.get(name)), None)
        if found:
            return f"{found} is set"
        parent = remote_ancestor(pid, proc=proc)
        if parent:
            return f"{parent} among this program's parent processes"
        server = screen_share_server(proc)
        if server:
            return f"screen-sharing server {server} is running"
        return None
    except Exception as exc:  # noqa: BLE001 - fail closed
        return f"unknown (remote check failed: {type(exc).__name__})"
