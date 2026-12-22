"""Proof of KITT LINK's admin mode for the Throttle window, without a password (owner, 2026-12-11).

Throttle debug opens only from KITT LINK in admin mode: one ``admin`` in the Console covers it, and the
Throttle window then asks only for typed CONFIRM. To prove admin mode to the Throttle window (its own
program), KITT LINK hands it a token:

- On entering admin mode, kitt_admin.AdminSession makes a random token (``secrets``) and writes only
  its SHA-256 hash, the Pi user, KITT LINK's process id, the expiry, the monotonic stamps and the boot
  id to ``kitt-admin-token.json`` in
  ``$XDG_RUNTIME_DIR`` (``/run/user/<uid>``: a RAM folder only this user can open). The file is made
  with mode 0600 and replaced atomically. The token itself is never written anywhere.
- Activity in admin mode moves the expiry on (at most every REFRESH_S); leaving admin mode, the
  15 min idle re-lock and KITT LINK closing delete the file.
- When KITT LINK in admin mode opens the Throttle window, it passes the token in the child's
  environment (``KITT_ADMIN_TOKEN``), never on the command line (``ps`` shows command lines to every
  user). The Throttle window takes it out of its environment at once, so nothing it starts inherits it.
- The Throttle window checks the token against the file when debug is chosen and every few seconds
  while it is in debug. It is accepted only if: the file is a regular file owned by this user, readable
  and writable by nobody else; it names this user; it has not expired; the KITT LINK process that wrote
  it is still running; and the token's hash matches. Anything else refuses, with the reason.
- Expiry (audit S6, US6): the check uses the monotonic clock (``mono``, ``mono_expires``) on the same
  boot (``boot``, kitt_time.boot_id), so a wall clock step cannot stretch or cut short the proof's
  life. Another boot, a missing or non-finite stamp, or a ``mono`` more than MONO_AHEAD_S ahead of
  this boot's monotonic clock reads as expired. The wall ``expires`` is also required: the proof ends at
  whichever deadline comes first (fail closed).
  This is a backstop: KITT LINK deletes the proof on its monotonic idle re-lock.

Nothing here opens a device or sends anything. No password is ever handled here. Python 3.11
compatible. Standard library only.
"""

from __future__ import annotations

import getpass
import hashlib
import hmac
import json
import math
import os
import pathlib
import secrets
import stat
import tempfile
import time
from dataclasses import dataclass
from typing import Callable, Optional, Tuple

from services.utils import kitt_time as kt

ENV = "KITT_ADMIN_TOKEN"          # the child's environment variable that carries the token
FILE_NAME = "kitt-admin-token.json"
REFRESH_S = 30.0                  # activity moves the expiry on at most this often
CHECK_S = 2.0                     # the Throttle window re-checks this often while in debug
VERSION = 1
MONO_AHEAD_S = 1.0               # a monotonic write stamp further ahead than this reads as expired


def default_path() -> Optional[pathlib.Path]:
    """$XDG_RUNTIME_DIR/kitt-admin-token.json, or None when the runtime folder is not set or is not a
    private folder of this user (then no proof can be made, and throttle debug stays greyed)."""
    folder = os.environ.get("XDG_RUNTIME_DIR", "")
    if not folder:
        return None
    path = pathlib.Path(folder)
    try:
        info = path.stat()
    except OSError:
        return None
    if not stat.S_ISDIR(info.st_mode) or info.st_uid != os.getuid() or info.st_mode & 0o077:
        return None
    return path / FILE_NAME


def token_hash(token: str) -> str:
    return hashlib.sha256(token.encode("utf-8")).hexdigest()


def new_token() -> str:
    return secrets.token_urlsafe(32)


def _pid_running(pid: int) -> bool:
    """True if process ``pid`` exists (read from /proc; no signal is sent)."""
    return pid > 0 and pathlib.Path(f"/proc/{pid}").exists()


ADMIN, DEVELOPER = "admin", "developer"
LEVELS = (ADMIN, DEVELOPER)


@dataclass
class Record:
    digest: str
    user: str
    pid: int
    expires: float                  # wall clock epoch: also required by check() (US6, fail closed)
    level: str = ADMIN              # "developer" while developer mode is on (2026-12-12); older files: admin
    mono: Optional[float] = None    # time.monotonic() when written (US6)
    mono_expires: Optional[float] = None   # time.monotonic() deadline; the expiry check uses this
    boot: Optional[str] = None      # kitt_time.boot_id() when written


def write(path: pathlib.Path, token: str, user: str, expires: float, pid: Optional[int] = None,
          level: str = ADMIN, mono: Optional[float] = None, mono_expires: Optional[float] = None,
          boot: Optional[str] = None) -> None:
    """Write the proof file: the token's hash (never the token), the user, KITT LINK's pid, the expiry and
    the level (admin, or developer while developer mode is on). ``mono`` (default time.monotonic()) and
    ``mono_expires`` are monotonic stamps and ``boot`` (default kitt_time.boot_id()) the boot id; a
    proof without ``mono_expires`` never passes check().
    Made with mode 0600 in the same folder, then moved over the old one, so a reader never sees half a
    file. Raises OSError when it cannot be written."""
    path = pathlib.Path(path)
    record = {"version": VERSION, "hash": token_hash(token), "user": user,
              "pid": os.getpid() if pid is None else int(pid), "expires": float(expires),
              "level": level if level in LEVELS else ADMIN,
              "mono": float(time.monotonic() if mono is None else mono),
              "mono_expires": None if mono_expires is None else float(mono_expires),
              "boot": kt.boot_id() if boot is None else str(boot)}
    fd, temp = tempfile.mkstemp(prefix=".kitt-admin-", suffix=".tmp", dir=str(path.parent))   # mode 0600
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump(record, handle)
        os.chmod(temp, 0o600)
        os.replace(temp, path)
    except BaseException:
        try:
            os.unlink(temp)
        except OSError:
            pass
        raise


def read(path: pathlib.Path) -> Tuple[Optional[Record], str]:
    """(record, "") or (None, why not). Refuses a file that is not a regular file of this user with mode
    0600 (no access for the group or others)."""
    path = pathlib.Path(path)
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None, "admin mode is not on in KITT LINK"
    except OSError as exc:
        return None, f"the admin proof cannot be read: {exc.strerror or exc}"
    if not stat.S_ISREG(info.st_mode):
        return None, "the admin proof is not a plain file"
    if info.st_uid != os.getuid():
        return None, "the admin proof belongs to another user"
    if info.st_mode & 0o077:
        return None, "the admin proof can be read by other users, so it is not trusted"
    try:
        with open(path, encoding="utf-8") as handle:
            raw = json.load(handle)
        level = str(raw.get("level", ADMIN))
        if level not in LEVELS:
            return None, "the admin proof is damaged"
        def stamp(key: str) -> Optional[float]:
            value = raw.get(key)
            return None if value is None else float(value)
        boot = raw.get("boot")
        record = Record(str(raw["hash"]), str(raw["user"]), int(raw["pid"]), float(raw["expires"]), level,
                        stamp("mono"), stamp("mono_expires"), None if boot is None else str(boot))
    except (OSError, ValueError, KeyError, TypeError):
        return None, "the admin proof is damaged"
    return record, ""


def check(token: str, path: Optional[pathlib.Path], user: Optional[str] = None,
          mono: Optional[float] = None, pid_running: Callable[[int], bool] = _pid_running,
          level: str = ADMIN, boot: Optional[str] = None, now: Optional[float] = None) -> Tuple[bool, str]:
    """(ok, why not): does ``token`` prove KITT LINK is in admin mode for ``user`` now? With
    ``level="developer"``: in developer mode. Developer mode includes admin, so a developer proof also
    passes ``level="admin"``; an admin proof never passes ``level="developer"``. ``mono`` (default
    time.monotonic()) and ``boot`` (default kitt_time.boot_id()) are this process's monotonic clock and
    boot id; ``now`` (default time.time()) is the wall clock. The proof grants privilege, so it fails
    closed: it expires at whichever comes first, the wall ``expires`` or ``mono_expires`` on the same boot
    (audit S6). A forward wall step can end it early (a fresh login, the safe side); a backward wall step
    is caught by the monotonic deadline."""
    if not token:
        return False, "it was not opened from KITT LINK in admin mode"
    if path is None:
        return False, "there is no private runtime folder ($XDG_RUNTIME_DIR) for the admin proof"
    record, why = read(path)
    if record is None:
        return False, why
    user = user or getpass.getuser()
    mono = time.monotonic() if mono is None else mono
    boot = kt.boot_id() if boot is None else boot
    now = time.time() if now is None else now
    if not hmac.compare_digest(record.digest, token_hash(token)):
        return False, "admin mode in KITT LINK has ended or was entered again (the proof does not match)"
    if record.user != user:
        return False, f"admin mode is on for {record.user}, not {user}"
    if not boot or record.boot != boot:
        return False, "admin mode in KITT LINK has timed out (the proof is from another boot)"
    if record.mono is None or record.mono_expires is None or not math.isfinite(record.mono) \
            or not math.isfinite(record.mono_expires) or not math.isfinite(mono):
        return False, "admin mode in KITT LINK has timed out (the proof has no valid monotonic stamp)"
    if record.mono > mono + MONO_AHEAD_S:
        return False, "admin mode in KITT LINK has timed out (the proof's stamp is ahead of this clock)"
    if mono >= record.mono_expires:
        return False, "admin mode in KITT LINK has timed out"
    if not math.isfinite(now) or not math.isfinite(record.expires) or now >= record.expires:
        return False, "admin mode in KITT LINK has timed out"
    if not pid_running(record.pid):
        return False, "KITT LINK is no longer running"
    if level == DEVELOPER and record.level != DEVELOPER:
        return False, "developer mode is not on in KITT LINK (type dev on its Console tab)"
    return True, ""


def remove(path: Optional[pathlib.Path], token: str) -> bool:
    """Delete the proof file if it is ours (its hash matches ``token``). True if it was deleted.

    If it cannot be deleted, it is overwritten with an expired record (both expiries 0, level admin) that
    check() refuses, keeping the hash so a later remove() still knows it as ours; False then, and also if
    that rewrite fails. Leaving admin mode must end the proof either way (D-241, S53): see left()."""
    if path is None or not token:
        return False
    record, _ = read(path)
    if record is None or not hmac.compare_digest(record.digest, token_hash(token)):
        return False
    try:
        pathlib.Path(path).unlink()
    except OSError:
        try:
            write(path, token, record.user, 0.0, pid=record.pid, level=ADMIN, mono=0.0, mono_expires=0.0,
                  boot=record.boot)
        except OSError:
            pass
        return False
    return True


def left(path: Optional[pathlib.Path], token: str) -> bool:
    """True while a proof file made with ``token`` is still there (so remove() should be tried again).
    False once it is gone, or replaced by another token's proof."""
    if path is None or not token:
        return False
    try:
        pathlib.Path(path).lstat()
    except FileNotFoundError:
        return False
    except OSError:
        return True                    # cannot tell: keep trying
    record, _ = read(path)
    if record is None:
        return True                    # there but unreadable: check() refuses it, but it is not gone
    return hmac.compare_digest(record.digest, token_hash(token))


def take_from_environment(environ=None) -> str:
    """The token handed over by KITT LINK, removed from the environment so no program started from here
    inherits it. "" when there is none."""
    environ = os.environ if environ is None else environ
    return environ.pop(ENV, "") or ""


def child_environment(token: str, environ=None) -> dict:
    """A copy of the environment for the Throttle window, with the token added (never on argv)."""
    env = dict(os.environ if environ is None else environ)
    env.pop(ENV, None)
    if token:
        env[ENV] = token
    return env


# -- the view-only marker (S57; D-375 widened by D-496 and D-497) ------------------------------------------
# While a KITT LINK session is remote (remote_session.remote_reason), it writes ``kitt-view-only.json``
# beside the proof, naming its own PID and the reason. Every Throttle window that KITT LINK opened gets
# KITT LINK's PID in LINK_PID_ENV (in every mode, with or without a token) and reads the marker: while it
# names that PID, the window stops every loco it drives and refuses every mode (stops stay, D-495).
LINK_PID_ENV = "KITT_LINK_PID"
VIEW_ONLY_FILE = "kitt-view-only.json"


def view_only_path(folder) -> pathlib.Path:
    return pathlib.Path(folder) / VIEW_ONLY_FILE


def write_view_only(folder, pid: Optional[int], reason: str) -> None:
    """Write the marker (mode 0600, replaced atomically) naming ``pid`` (None: this process). Raises
    OSError when it cannot be written."""
    pid = os.getpid() if pid is None else pid
    path = view_only_path(folder)
    fd, temp = tempfile.mkstemp(prefix=".kitt-view-only-", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            json.dump({"version": VERSION, "pid": int(pid), "reason": str(reason)}, handle)
        os.chmod(temp, 0o600)
        os.replace(temp, path)
    except BaseException:
        try:
            os.unlink(temp)
        except OSError:
            pass
        raise


def view_only(folder, opener_pid: int, pid_running: Callable[[int], bool] = _pid_running) -> str:
    """The reason the KITT LINK that opened this window (``opener_pid``) is view only, or "". "" when
    there is no marker, or it names another process, or that process is not running. A reason (fail
    closed) when the marker cannot be read, is damaged, is not a plain file, belongs to another user or
    can be read by others."""
    path = view_only_path(folder)
    try:
        info = path.lstat()
    except FileNotFoundError:
        return ""
    except OSError as exc:
        return f"the view-only marker cannot be read: {exc.strerror or exc}"
    if not stat.S_ISREG(info.st_mode):
        return "the view-only marker is not a plain file"
    if info.st_uid != os.getuid():
        return "the view-only marker belongs to another user"
    if info.st_mode & 0o077:
        return "the view-only marker can be read by other users"
    try:
        with open(path, encoding="utf-8") as handle:
            raw = json.load(handle)
        pid, reason = int(raw["pid"]), str(raw["reason"])
    except (OSError, ValueError, KeyError, TypeError):
        return "the view-only marker is damaged"
    if pid != int(opener_pid) or not pid_running(pid):
        return ""
    return reason or "remote session"


def clear_view_only(folder, pid: Optional[int] = None) -> bool:
    """Remove the marker if it names ``pid`` (None: this process) or is damaged. True when no such
    marker is left."""
    pid = os.getpid() if pid is None else pid
    path = view_only_path(folder)
    try:
        with open(path, encoding="utf-8") as handle:
            named = int(json.load(handle)["pid"])
    except FileNotFoundError:
        return True
    except (OSError, ValueError, KeyError, TypeError):
        named = pid                        # damaged: remove it
    if named != pid:
        return True
    try:
        path.unlink()
        return True
    except FileNotFoundError:
        return True
    except OSError:
        return False


def take_link_pid(environ=None) -> int:
    """KITT LINK's PID handed to a Throttle window it opened, removed from the environment; 0 if none."""
    environ = os.environ if environ is None else environ
    try:
        return int(environ.pop(LINK_PID_ENV, "") or 0)
    except ValueError:
        return 0
