"""Admin mode for KITT LINK: the password check, the session, and the Console tab's commands.

Admin mode is the one privileged state in KITT. It shows the admin-only tabs (Test & routes,
Users & totals, Roster). It is entered only by typing ``admin`` in KITT LINK's Console tab (it was
``sudo`` until 2026-12-12); there is no button, and ``help`` does not list it.

Developer mode (docs/permission-modes.md) adds to admin mode. ``dev`` in the Console, from normal or
admin mode, then the same password check, turns it on (owner, 2026-12-12). Today it only shows the
Test & routes tab and lets the supervised lap be started and answered (owner, 2026-12-12: the test lap
tab "should only be in dev mode"); the developer switches come later. It turns off after DEV_IDLE_S
(10 min) without activity or DEV_MAX_S (60 min) in all, on ``exit`` (back to the mode ``dev`` was
typed in), or with admin mode.

The Pi decides who may enter, exactly like the Pi's own ``sudo`` command:
- PAM service "sudo" must accept the password (the user's own Pi password), and
- the user must be in the Pi's "sudo" group (listed member or primary group).
KITT stores no password. The password is held only for the PAM call; it is never logged, printed,
echoed or written anywhere. After 3 wrong passwords the check locks for 60 s (throttle_auth.Gate).

Admin mode turns itself off after IDLE_S (15 min) without activity, on ``exit``/``leave`` in the
Console, or when the GUI's Leave button calls AdminSession.leave(). Every entry, failed attempt,
exit and admin edit is appended to services/data/admin_audit.jsonl (who, when, what; never the
password).

Throttle debug opens only from admin mode (owner, 2026-12-11). With ``token_path`` set, the session
keeps a proof of admin mode for the Throttle window (admin_token.py): a random token whose hash, user
and expiry are written to a 0600 file under $XDG_RUNTIME_DIR on entry, refreshed on activity and
deleted on leaving and on the idle re-lock. ``token()`` gives the token to pass in the Throttle
window's environment; it is never written, logged or shown.

Console output may use a few Markdown-style markers, which the GUI renders (link_admin.console_spans):
``# heading``, ``**bold**``, ```code``` and ``- `` bullets. ``md_escape`` protects data (names) from
being read as markers.

The Console is NOT a shell. It is a small command interpreter: nothing typed in it is passed to the
Pi's shell or to any program. The GUI supplies the data through callbacks (ConsoleData), shows the
lines and acts on the actions the Console returns (ConsoleResult). This module has no GTK.

Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import datetime as dt
import difflib
import getpass
import json
import pathlib
import time
from dataclasses import dataclass, field
from typing import Callable, Iterable, List, Optional, Sequence, Tuple, Union

from services.pi_services import admin_token as at
from services.pi_services import kitt_users as ku
from services.pi_services import remote_session as rs
from services.pi_services import throttle_auth as ta

REPO = pathlib.Path(__file__).resolve().parents[2]
AUDIT = REPO / "services" / "data" / "admin_audit.jsonl"
PAM_SERVICE = "sudo"
ADMIN_GROUP = "sudo"
IDLE_S = 15 * 60
DEV_IDLE_S = 10 * 60               # developer mode: idle re-lock (docs/permission-modes.md, 4.2)
DEV_MAX_S = 60 * 60                # developer mode: at most this long, then the password again
PROOF_WARN_S = 60.0                # a proof that could not be removed: the Console warns again this often
MAX_ORDER_QTY = ku.MAX_BEERS        # 24: the one limit, shared with kitt_users and beer_orders
# An audit record never carries a key containing one of these words, whatever a caller passes.
_SECRET_KEYS = ("password", "passwd", "secret", "token")
TRY_AGAIN = "Sorry, try again."

# Actions the Console returns for the GUI to carry out.
ACTION_PASSWORD = "password"    # show `prompt` and read the next line hidden (no echo, no history)
ACTION_ADMIN_ON = "admin_on"    # show the admin tabs and the banner
ACTION_ADMIN_OFF = "admin_off"  # hide the admin tabs and the banner
ACTION_DEV_ON = "dev_on"        # developer mode on: show the developer tabs and banner
ACTION_DEV_OFF = "dev_off"      # developer mode off, admin mode still on: hide the developer tabs
ACTION_CLEAR = "clear"          # clear the Console's output
ACTION_VIEW_ONLY = "view_only"  # the session just turned remote: view only (D-497); stop the laps
REMOTE_CHECK_S = 2.0            # check_idle asks remote() at most this often; may_output asks every time


def _group_message(user: str) -> str:
    return f"{user} is not in the Pi's \"{ADMIN_GROUP}\" group, so admin mode is not allowed."


def pi_admin_check(user: str, password: str,
                   pam: Callable[[str, str, str], bool] = ta.pam_check,
                   group: Callable[[str, str], bool] = ta.in_group) -> Tuple[bool, str]:
    """(ok, message): True only if ``user`` is in the "sudo" group AND PAM service "sudo" accepts
    ``password``. The group is checked first, so PAM is not asked for a user who may not enter.
    The password is never stored, logged or put in the message."""
    if not group(user, ADMIN_GROUP):
        return False, _group_message(user)
    try:
        ok = pam(user, password, PAM_SERVICE)
    except OSError as exc:
        return False, f"The password check is not available: {exc}"
    if ok:
        return True, f"Admin mode on for {user}."
    return False, TRY_AGAIN


class AdminSession:
    """Whether admin mode is on, for whom, and when it was last used.

    ``clock`` is monotonic (idle time and lockout); ``wall`` gives the audit's timestamps. ``pam`` and
    ``group`` are injectable so tests never use a real password."""

    def __init__(self, user: Optional[str] = None, audit: Optional[pathlib.Path] = AUDIT,
                 pam: Callable[[str, str, str], bool] = ta.pam_check,
                 group: Callable[[str, str], bool] = ta.in_group,
                 clock: Callable[[], float] = time.monotonic,
                 wall: Callable[[], float] = time.time,
                 token_path: Optional[pathlib.Path] = None,
                 remote: Callable[[], Optional[str]] = rs.remote_reason,
                 marker_folder: Optional[pathlib.Path] = None) -> None:
        self.user = user or getpass.getuser()
        # D-497 (widens D-375; D-496): a remote session (SSH, tmux, screen, mosh or a running screen-sharing
        # server) is view only in every mode. ``remote`` is injectable like ``pam`` and ``group``; a
        # detector that raises counts as remote (D-001). The first remote reading latches for the life of
        # this session (until KITT LINK closes): a viewer who disconnects does not end it.
        self._remote = remote
        self.remote_seen = ""              # why this session is view only, or "" while local
        self._remote_checked: Optional[float] = None
        self.view_only_pending = False     # poll() returns ACTION_VIEW_ONLY once per latch
        # $XDG_RUNTIME_DIR for the view-only marker read by the Throttle windows opened from here
        # (admin_token.write_view_only). None: no marker is written (tests).
        self.marker_folder = marker_folder
        self.marker_problem = ""
        self.audit_path = audit
        self._pam = pam
        self._group = group
        self.clock = clock
        self._wall = wall
        # The Gate counts wrong passwords and locks after 3 for 60 s. Its check is pi_admin_check, but
        # the group is checked before the Gate is used, so a user outside it never uses up tries.
        self.gate = ta.Gate(check=self._check, clock=clock, user=self.user)
        self._on = False
        self.last_activity = 0.0           # any activity in admin mode (admin idle, IDLE_S)
        self.dev_activity = 0.0            # the developer's own activity only (developer idle, DEV_IDLE_S)
        self.since = 0.0
        self._dev = False                  # developer mode (on top of admin mode)
        self.dev_since = 0.0
        self.dev_from_admin = False        # admin mode was already on when dev was typed: exit goes back to it
        self.off_message = ""              # what the last automatic re-lock turned off, for the Console
        self._stale_tokens: List[str] = []  # proofs that could not be removed yet: tried again each tick
        self.proof_warning = ""            # why one is left, for the Console, until it is gone
        self.proof_cleared = False         # a left proof has just gone: the Console says so once
        # Proof of admin mode for the Throttle window (admin_token.py). None: no proof is kept (tests, and
        # snapshots), so throttle debug cannot be opened from this session.
        self.token_path = token_path
        self._token = ""
        self._token_written = 0.0          # clock() when the proof file was last written
        self.token_problem = ""            # why the proof file could not be written, if it could not

    def _check(self, user: str, password: str) -> bool:
        ok, message = pi_admin_check(user, password, self._pam, self._group)
        if not ok and message != TRY_AGAIN:
            raise OSError(message.replace("The password check is not available: ", ""))
        return ok

    def _now(self, now: Optional[float]) -> float:
        return self.clock() if now is None else now

    # -- state ------------------------------------------------------------------------------

    def allowed(self) -> bool:
        """True if this Pi user may enter admin mode at all (member of the "sudo" group)."""
        return bool(self._group(self.user, ADMIN_GROUP))

    def is_admin(self, now: Optional[float] = None) -> bool:
        """True while admin mode is on (developer mode included). Turns it off (and audits it) once IDLE_S
        has passed."""
        self.check_idle(now)
        return self._on

    def is_developer(self, now: Optional[float] = None) -> bool:
        """True while developer mode is on. It ends after DEV_IDLE_S idle, DEV_MAX_S in all, or with admin mode."""
        self.check_idle(now)
        return self._on and self._dev

    def check_idle(self, now: Optional[float] = None) -> bool:
        """True if this call just turned admin or developer mode off. The GUI calls it on a timer;
        ``off_message`` then says what went off and why."""
        now = self._now(now)
        self.retry_proof_removal()
        self.check_remote(now)
        if self._on and now - self.last_activity >= IDLE_S:
            if self._dev:
                self._dev = False
                self.audit("developer_off", reason=f"admin mode idle {IDLE_S // 60} min")
            self._on = False
            self._drop_token()
            self.audit("admin_off", reason=f"idle {IDLE_S // 60} min")
            self.off_message = f"Admin mode off: no activity for {IDLE_S // 60} min."
            return True
        if self._on and self._dev:
            if now - self.dev_activity >= DEV_IDLE_S:
                why, text = f"idle {DEV_IDLE_S // 60} min", f"no activity for {DEV_IDLE_S // 60} min"
            elif now - self.dev_since >= DEV_MAX_S:
                why, text = f"{DEV_MAX_S // 60} min limit", f"it was on for {DEV_MAX_S // 60} min (type dev again)"
            else:
                return False
            self.off_message = self._end_developer(why, f"Developer mode off: {text}.")
            return True
        return False

    # -- remote sessions are view only (D-497) ----------------------------------------------------

    def check_remote(self, now: Optional[float] = None, force: bool = False) -> str:
        """Why this session is view only, or "". Asks ``remote()`` at most every REMOTE_CHECK_S unless
        ``force``. The first remote reading latches: the marker is written for the Throttle windows, the
        proof for throttle debug is removed, and poll() returns ACTION_VIEW_ONLY once."""
        if self.remote_seen:
            if self.marker_problem:
                self._write_marker()       # retried every tick until it is written
            return self.remote_seen
        now = self._now(now)
        if not force and self._remote_checked is not None and now - self._remote_checked < REMOTE_CHECK_S:
            return ""
        self._remote_checked = now
        try:
            reason = self._remote()
        except Exception as exc:  # noqa: BLE001 - fail closed (D-001)
            reason = f"unknown (remote check failed: {type(exc).__name__})"
        if not reason:
            return ""
        self.remote_seen = str(reason)
        self._write_marker()
        self._drop_token()                 # throttle debug ends on its next check
        self.view_only_pending = True
        self.audit("view_only", reason=self.remote_seen)    # not strict: the latch applies even if this fails
        return self.remote_seen

    def _write_marker(self) -> None:
        if self.marker_folder is None:
            # $XDG_RUNTIME_DIR unset or not a private folder of this user (admin_token.default_path): no
            # marker can be written. Fail closed (D-001): a red Console line, audited once. The Throttle
            # windows read no usable folder either, so they are view only (throttle_gui.marker_check).
            if not self.marker_problem:
                self.audit("view_only_marker_failed", error="no private runtime folder")
            self.marker_problem = ("No private runtime folder ($XDG_RUNTIME_DIR) for the view-only marker: "
                                   "close every Throttle window opened from this KITT LINK.")
            return
        try:
            at.write_view_only(self.marker_folder, None, self.remote_seen)   # this process's PID
            if self.marker_problem:
                self.audit("view_only_marker_written")
            self.marker_problem = ""
        except OSError as exc:
            if not self.marker_problem:
                self.audit("view_only_marker_failed", error=str(exc))
            self.marker_problem = (f"The view-only marker could not be written ({exc}): close every Throttle "
                                   "window opened from this KITT LINK.")

    def clear_marker(self) -> None:
        """KITT LINK closing: remove this session's marker."""
        if self.marker_folder is not None:
            at.clear_view_only(self.marker_folder)

    def read_only(self, now: Optional[float] = None) -> bool:
        """True while this session is view only (remote, D-497), in every mode."""
        return bool(self.check_remote(now))

    def may_output(self, what: str, now: Optional[float] = None) -> str:
        """"" if ``what`` may go ahead, else the refusal text naming D-497. Asks ``remote()`` every time
        (forced), in every mode. Every path that sends to the layout or changes state (train control,
        turnouts, servos, orders, MUTE, HALT acknowledgements, blocks confirmed by eye, requeues, restores,
        and any new path) must call it first. Stops never call it (D-495)."""
        reason = self.check_remote(now, force=True)
        if not reason:
            return ""
        self.audit("output_refused", what=what, reason=reason)    # not strict: nothing changed
        return (f"Refused: {what}. This KITT LINK session is remote ({reason}), so it is view only in every "
                "mode (D-497): no train control, turnout or servo moves, orders, MUTE, HALT acknowledgements, "
                "blocks confirmed by eye, requeues, restores, alarm or stop acknowledgements or place switches. "
                "Every stop still works (D-495).")

    def remaining_s(self, now: Optional[float] = None) -> float:
        """Seconds left before the idle re-lock (0 when admin mode is off). In developer mode, before
        developer mode ends (idle or its 60 min limit)."""
        now = self._now(now)
        if not self.is_admin(now):
            return 0.0
        left = IDLE_S - (now - self.last_activity)
        if self._dev:
            left = min(left, DEV_IDLE_S - (now - self.dev_activity), DEV_MAX_S - (now - self.dev_since))
        return max(0.0, left)

    def touch(self, now: Optional[float] = None, developer: bool = False) -> None:
        """Record activity: restarts the admin idle timer while admin mode is on. Only the developer's own
        activity (``developer``: Console input, the developer banner) also restarts the developer idle
        timer; a key typed elsewhere in KITT LINK (the Orders tab, say) by anyone at the screen does not
        keep developer mode on (docs/permission-modes.md 4.2, D-244)."""
        now = self._now(now)
        if self.is_admin(now):
            self.last_activity = now
            if developer and self._dev:
                self.dev_activity = now
            if self._token and now - self._token_written >= at.REFRESH_S:
                self._write_token(now)

    def locked_for(self, now: Optional[float] = None) -> float:
        """Seconds left on the wrong-password lock (0 if not locked)."""
        return max(0.0, self.gate.locked_until - self._now(now))

    # -- entering and leaving ---------------------------------------------------------------

    def unlock(self, password: str, now: Optional[float] = None, developer: bool = False) -> Tuple[bool, str]:
        """Try ``password``: (ok, message). Needs the "sudo" group and PAM service "sudo". ``developer``:
        turn developer mode on (and admin mode with it, if it was off)."""
        now = self._now(now)
        if not self.allowed():
            self.audit("developer_refused" if developer else "admin_refused", reason="not in the sudo group")
            return False, _group_message(self.user)
        was_locked = self.locked_for(now) > 0
        ok, message = self.gate.try_password(password)
        if ok:
            self.check_remote(now, force=True)   # before any proof is written: a remote session gets none
        if ok and developer:
            self.dev_from_admin = self._on
            self.last_activity = self.dev_activity = now   # before any proof is written: it reads the idle time
            if not self._on:
                self._on = True
                self.since = now
                self.audit("admin_on", via="dev")
            self._dev = True
            self.dev_since = now
            if self._token:
                self._write_token(now)             # the proof now says developer
            else:
                self._make_token(now)
            self.audit("developer_on", from_mode="admin" if self.dev_from_admin else "normal",
                       remote=self.remote_seen, read_only=bool(self.remote_seen))
            if self.remote_seen:
                return True, self._view_only_on("Developer mode")
            return True, (f"Developer mode on for {self.user} (admin mode included). It turns off after "
                          f"{DEV_IDLE_S // 60} min without activity or {DEV_MAX_S // 60} min in all; type exit to "
                          f"leave it.")
        if ok:
            self._on = True
            self.since = self.last_activity = now
            self._make_token(now)
            self.audit("admin_on", remote=self.remote_seen, read_only=bool(self.remote_seen))
            if self.remote_seen:
                return True, self._view_only_on("Admin mode")
            return True, (f"Admin mode on for {self.user}. It turns off after {IDLE_S // 60} min "
                          "without activity; type exit to leave.")
        mode = "developer" if developer else "admin"
        if was_locked:
            self.audit(f"{mode}_refused", reason="locked after wrong passwords")
        elif message.startswith("The password check is not available"):
            self.audit(f"{mode}_refused", reason="password check not available")
        else:
            self.audit(f"{mode}_wrong_password", locked=self.locked_for(now) > 0)
            if message.startswith("Wrong password ("):
                message = TRY_AGAIN
        return False, message

    def _view_only_on(self, mode: str) -> str:
        return (f"{mode} on for {self.user}, VIEW ONLY: this session is remote ({self.remote_seen}). Under "
                "D-497 a remote session cannot move anything: no train control, no turnout or servo moves, "
                "no orders, no other output to the layout. Every stop still works (D-495).")

    def leave(self, now: Optional[float] = None, reason: str = "left") -> bool:
        """Turn admin mode off, developer mode with it (the Leave button, exit in the Console, KITT LINK
        closing). True if it was on."""
        if not self._on:
            return False
        if self._dev:
            self._dev = False
            self.audit("developer_off", reason=reason)
        self._on = False
        self._drop_token()
        self.audit("admin_off", reason=reason)
        return True

    def leave_developer(self, now: Optional[float] = None, reason: str = "left") -> str:
        """Turn developer mode off: back to admin mode if dev was typed there, else back to normal.
        Returns the message, or "" if developer mode was not on."""
        if not (self._on and self._dev):
            return ""
        return self._end_developer(reason, "Developer mode off.")

    def _end_developer(self, reason: str, message: str) -> str:
        self._dev = False
        self.audit("developer_off", reason=reason)
        if self.dev_from_admin:
            self._write_token(self.clock())        # the proof says admin again
            return message + " Admin mode stays on."
        self._on = False
        self._drop_token()
        self.audit("admin_off", reason=f"developer mode ended ({reason})")
        return message + " Admin mode off too (dev was typed outside admin mode)."

    # -- the proof of admin mode for the Throttle window (admin_token.py) -------------------

    def token(self, now: Optional[float] = None) -> str:
        """The token to hand to a Throttle window opened now, or "" when admin mode is off or no proof file
        is kept. Never write, log or show it."""
        now = self._now(now)
        if not self.is_admin(now) or not self._token:
            return ""
        self.touch(now)                    # opening the Throttle window counts as activity
        self._write_token(now)
        return self._token if not self.token_problem else ""

    def _make_token(self, now: float) -> None:
        self._drop_token()
        if self.token_path is None or self.check_remote(now, force=True):
            return                         # a view-only session (D-497) never has a proof
        self._token = at.new_token()
        self._write_token(now)

    def _write_token(self, now: float) -> None:
        if not self._token or self.token_path is None:
            return
        left = max(0.0, self.remaining_s(now) if self._on else 0.0)
        expires = self._wall() + left       # display and audit only; check() uses the monotonic stamps
        level = at.DEVELOPER if (self._on and self._dev) else at.ADMIN
        try:
            at.write(self.token_path, self._token, self.user, expires, level=level,
                     mono=now, mono_expires=now + left)    # ``now`` is self._clock (time.monotonic)
            self.token_problem = ""
        except OSError as exc:
            self.token_problem = f"the admin proof for the Throttle window could not be written: {exc}"
        self._token_written = now

    def _drop_token(self) -> None:
        if self._token and not at.remove(self.token_path, self._token) and at.left(self.token_path, self._token):
            self._stale_tokens.append(self._token)
            self._warn_proof_left()
        self._token = ""
        self._token_written = 0.0

    def retry_proof_removal(self) -> None:
        """Try again to remove each proof that could not be removed when admin mode ended (remove() has
        already overwritten it with an expired record if it could). Called each tick, from check_idle."""
        if not self._stale_tokens:
            return
        self._stale_tokens = [t for t in self._stale_tokens
                              if not at.remove(self.token_path, t) and at.left(self.token_path, t)]
        if self._stale_tokens:
            self._warn_proof_left()
        else:
            self.proof_warning = ""
            self.proof_cleared = True
            self.audit("admin_proof_removed", reason="retried")

    def _warn_proof_left(self) -> None:
        if not self.proof_warning:
            self.audit("admin_proof_left", path=str(self.token_path))
        self.proof_warning = (f"Warning: the admin proof file {self.token_path} could not be removed. It was "
                              "made expired where it could be, so the Throttle window refuses it; KITT LINK "
                              "keeps trying to remove it. Check the folder's permissions.")

    # -- audit ------------------------------------------------------------------------------

    def audit(self, event: str, strict: bool = False, **extra) -> None:
        """Append one line to the admin audit: when, who, the event, and ``extra`` (for admin edits:
        what, before, after). Keys that look like secrets are dropped. A write error is ignored, unless
        ``strict``: then it raises OSError, for a change that must be logged or not done."""
        if self.audit_path is None:
            return
        record = {"ts": dt.datetime.fromtimestamp(self._wall()).isoformat(timespec="seconds"),
                  "user": self.user, "event": event}
        for key, value in extra.items():
            if not any(word in key.lower() for word in _SECRET_KEYS):
                record[key] = value
        try:
            ku.append_jsonl_all(self.audit_path, [json.loads(json.dumps(record, default=str))])
        except OSError:
            if strict:
                raise


# --------------------------------------------------------------------------------------------
# The Console tab


Lines = Union[str, Iterable[str]]


@dataclass
class ConsoleData:
    """Callbacks the GUI supplies. Any may be None: the command then says it is not available.

    status, locos, stats, alarms, stops, mode: () -> text (one string or a list of lines). The last three
    only read what the Alarms and Run mode tabs show.
    users: () -> the saved user names.
    order: (qty, name, new) -> text, or (ok, text) to colour the reply green or red. ``new`` is True when
    the name is to be added as a new user;
    otherwise ``name`` is the saved name, spelled as saved. It is called only once the fridge rules
    allow the order (or the person typed yes to a partial order).
    order_check: (qty) -> None if the order may go ahead, else (kind, allowed, message) from the beer
    queue's fridge rules: kind "partial" (fewer beers free than asked: yes orders them all, what is free
    now and the rest after a restock) or "limited" (nothing free: yes orders ``allowed`` = 1 beer)."""

    status: Optional[Callable[[], Lines]] = None
    locos: Optional[Callable[[], Lines]] = None
    users: Optional[Callable[[], Sequence[str]]] = None
    order: Optional[Callable[[int, str, bool], Union[Lines, Tuple[bool, Lines]]]] = None
    stats: Optional[Callable[[], Lines]] = None
    order_check: Optional[Callable[[int], Optional[Tuple[str, int, str]]]] = None
    alarms: Optional[Callable[[], Lines]] = None
    stops: Optional[Callable[[], Lines]] = None
    mode: Optional[Callable[[], Lines]] = None


@dataclass
class ConsoleResult:
    """What the GUI shows and does after one line.

    ``lines``: output to append. ``action``: one of the ACTION_* values, or None. ``prompt``: the
    prompt to show next. ``hidden``: read the next line without echo and keep it out of history.
    ``kind``: KIND_ERROR or KIND_OK colours the lines (red, green); "" leaves them plain."""

    lines: List[str] = field(default_factory=list)
    action: Optional[str] = None
    prompt: str = "kitt> "
    hidden: bool = False
    kind: str = ""


KIND_ERROR, KIND_OK = "error", "ok"


def md_escape(text: str) -> str:
    """``text`` with the Console's Markdown markers escaped, so a name such as ``**Sam**`` shows as typed."""
    out = str(text).replace("\\", "\\\\")
    for char in ("`", "*"):
        out = out.replace(char, "\\" + char)
    if out.startswith(("#", "- ", "> ")):
        out = "\\" + out
    return out


HELP = (
    ("help", "this list"),
    ("status", "what KITT LINK sees now"),
    ("alarms", "what is wrong, or was wrong (acknowledge on the Alarms tab)"),
    ("stops", "why the layout stopped, and the first step"),
    ("mode", "the run mode and the acceptance tests"),
    ("locos", "the locos on the roster"),
    ("users", "the saved names for beer orders"),
    ("order <qty> <name>", "order beer for a name (asks before adding a new name)"),
    ("stats", "order and lap totals"),
    ("whoami", "the Pi user KITT LINK runs as"),
    ("clear", "clear this console"),
)
HELP_ADMIN = (("exit", "leave developer or admin mode (also: leave)"),)


def _as_lines(text: Optional[Lines]) -> List[str]:
    if text is None:
        return []
    if isinstance(text, str):
        return text.splitlines() or [""]
    return [str(line) for line in text]


class Console:
    """A limited command interpreter for KITT LINK's Console tab. Not a shell: it runs no program
    and hands nothing to the Pi's shell. The GUI calls ``feed(line)`` for every line entered and
    ``poll()`` on a timer (idle re-lock)."""

    PROMPT = "kitt> "
    ADMIN_PROMPT = "kitt# "
    DEV_PROMPT = "kitt! "

    def __init__(self, session: AdminSession, data: Optional[ConsoleData] = None) -> None:
        self.session = session
        self.data = data or ConsoleData()
        self.awaiting_password = False
        self.password_for = "admin"            # which mode the password prompt is for: "admin" or "dev"
        # What "yes" confirms: ("name", qty, name, True) adds a new name; ("fridge", qty, name, new)
        # accepts the fridge rule's offer (a partial order, or 1 beer when nothing is free).
        self._pending_new: Optional[Tuple[str, int, str, bool]] = None
        self._proof_warned: Optional[float] = None   # when the left-proof warning was last shown

    # -- helpers ----------------------------------------------------------------------------

    def _now(self, now: Optional[float]) -> float:
        return self.session.clock() if now is None else now

    def prompt(self, now: Optional[float] = None) -> str:
        if self.awaiting_password:
            return self.password_prompt()
        now = self._now(now)
        if self.session.is_developer(now):
            return self.DEV_PROMPT
        return self.ADMIN_PROMPT if self.session.is_admin(now) else self.PROMPT

    def password_prompt(self) -> str:
        """Like the Pi's own sudo prompt; the password is the same (PAM service "sudo")."""
        return f"[{self.password_for}] password for {self.session.user}: "

    def _result(self, lines: Optional[Lines], now: float, action: Optional[str] = None,
                kind: str = "") -> ConsoleResult:
        return ConsoleResult(_as_lines(lines), action, self.prompt(now), kind=kind)

    def _error(self, lines: Optional[Lines], now: float) -> ConsoleResult:
        return self._result(lines, now, kind=KIND_ERROR)

    def _ask_password(self, lines: Optional[Lines] = None, kind: str = "") -> ConsoleResult:
        self.awaiting_password = True
        return ConsoleResult(_as_lines(lines), ACTION_PASSWORD, self.password_prompt(), hidden=True, kind=kind)

    def poll(self, now: Optional[float] = None) -> Optional[ConsoleResult]:
        """For the GUI's timer: a result with ACTION_ADMIN_OFF (or ACTION_DEV_OFF, admin mode still on) if
        admin or developer mode just timed out."""
        now = self._now(now)
        went_off = self.session.check_idle(now)
        if self.session.view_only_pending:
            self.session.view_only_pending = False
            lines = [f"VIEW ONLY: this session is remote ({self.session.remote_seen}). Under D-497 it cannot "
                     "move anything or change state, in any mode. Every running supervised lap is stopped "
                     "(Ctrl-C); every stop still works (D-495)."]
            if self.session.marker_problem:
                lines.append(self.session.marker_problem)
            return self._result(lines, now, ACTION_VIEW_ONLY, KIND_ERROR)
        if went_off:
            action = ACTION_ADMIN_OFF if not self.session.is_admin(now) else ACTION_DEV_OFF
            lines = [self.session.off_message] + self._proof_lines(now)
            return self._result(lines, now, action)
        lines = self._proof_lines(now)
        if lines:
            return self._result(lines, now, kind=KIND_ERROR if self.session.proof_warning else "")
        return None

    def _proof_lines(self, now: float) -> List[str]:
        """The warning about an admin proof that could not be removed: when it starts, then every
        PROOF_WARN_S until it is gone, and one line when it is. Never while the password prompt is open (the
        normal prompt would come back while a password is being typed)."""
        if self.awaiting_password:
            return []
        if self.session.proof_cleared:
            self.session.proof_cleared = False
            self._proof_warned = None
            return ["The admin proof file left behind is gone now (removed, or replaced by a new one)."]
        if not self.session.proof_warning:
            return []
        if self._proof_warned is not None and now - self._proof_warned < PROOF_WARN_S:
            return []
        self._proof_warned = now
        return [self.session.proof_warning]

    def cancel_password(self, now: Optional[float] = None) -> ConsoleResult:
        """The user pressed Escape or Ctrl+C at the password prompt."""
        self.awaiting_password = False
        what = "Developer" if self.password_for == "dev" else "Admin"
        return self._result(f"Cancelled. {what} mode stays off.", self._now(now))

    # -- input ------------------------------------------------------------------------------

    def feed(self, line: str, now: Optional[float] = None) -> ConsoleResult:
        """Handle one entered line. At the password prompt the line is the password: it goes to the
        check once and is not kept, echoed or logged."""
        now = self._now(now)
        if self.awaiting_password:
            self.awaiting_password = False
            return self._password(line, now)
        timed_out = self.poll(now)
        self.session.touch(now, developer=True)     # Console input is the developer's own activity
        result = self._command(line, now)
        if timed_out is not None:
            # Say so first, then the command's own output, run in the mode that is left.
            result.lines = timed_out.lines + result.lines
            result.action = result.action or timed_out.action
        return result

    def _password(self, password: str, now: float) -> ConsoleResult:
        developer = self.password_for == "dev"
        if password == "":
            return self._result(f"No password given. {'Developer' if developer else 'Admin'} mode stays off.", now)
        ok, message = self.session.unlock(password, now, developer=developer)
        if ok:
            return self._result(message, now, ACTION_DEV_ON if developer else ACTION_ADMIN_ON, KIND_OK)
        if message == TRY_AGAIN:
            return self._ask_password(message, KIND_ERROR)    # like the Pi's sudo: ask again until the lock
        return self._error(message, now)

    def _command(self, line: str, now: float) -> ConsoleResult:
        words = line.strip().split()
        if not words:
            return self._result(None, now)
        name, args = words[0].lower(), words[1:]
        if name not in ("yes", "y"):
            self._pending_new = None
        handler = {
            "help": self._help, "?": self._help, "status": self._status, "locos": self._locos,
            "users": self._users, "order": self._order, "stats": self._stats, "clear": self._clear,
            "whoami": self._whoami, "admin": self._admin, "dev": self._dev, "exit": self._exit, "leave": self._exit,
            "yes": self._yes, "y": self._yes,
            "alarms": self._alarms, "stops": self._stops, "mode": self._mode,
        }.get(name)
        if handler is None:
            return self._error(f"{md_escape(words[0])}: unknown command. Type `help` for the list.", now)
        return handler(args, now)

    # -- commands ---------------------------------------------------------------------------

    def _help(self, _args: List[str], now: float) -> ConsoleResult:
        rows = list(HELP) + (list(HELP_ADMIN) if self.session.is_admin(now) else [])
        width = max(len(cmd) for cmd, _ in rows)
        lines = ["# Commands"] + [f"- `{cmd}`{' ' * (width - len(cmd))}  {text}" for cmd, text in rows]
        lines.append("This console is **not a shell**: it runs only these commands.")
        return self._result(lines, now)

    def _call(self, callback: Optional[Callable[[], Lines]], what: str, now: float) -> ConsoleResult:
        if callback is None:
            return self._error(f"{what} is not available here.", now)
        try:
            return self._result(callback(), now)
        except Exception as exc:  # a failing data callback must not break the console
            return self._error(f"{what} failed: {md_escape(exc)}", now)

    def _status(self, _args: List[str], now: float) -> ConsoleResult:
        result = self._call(self.data.status, "Status", now)
        if self.session.is_admin(now):
            minutes = self.session.remaining_s(now) / 60
            line = (f"- Admin mode: **on** for {md_escape(self.session.user)}, turns off in {minutes:.0f} min "
                    "without activity.")
        else:
            line = "- Admin mode: off."
        # After the last bullet of the status (before any closing note), or at the end.
        bullets = [i for i, text in enumerate(result.lines) if text.startswith("- ")]
        where = bullets[-1] + 1 if bullets else len(result.lines)
        result.lines.insert(where, line)
        if self.session.read_only(now):
            result.lines.insert(where + 1, f"- View only: this session is remote "
                                f"({md_escape(self.session.remote_seen)}), D-497.")
        return result

    def _locos(self, _args: List[str], now: float) -> ConsoleResult:
        return self._call(self.data.locos, "The loco list", now)

    def _stats(self, _args: List[str], now: float) -> ConsoleResult:
        return self._call(self.data.stats, "Statistics", now)

    def _alarms(self, _args: List[str], now: float) -> ConsoleResult:
        return self._call(self.data.alarms, "The alarm list", now)

    def _stops(self, _args: List[str], now: float) -> ConsoleResult:
        return self._call(self.data.stops, "The stop list", now)

    def _mode(self, _args: List[str], now: float) -> ConsoleResult:
        return self._call(self.data.mode, "The run mode", now)

    def _saved_names(self) -> List[str]:
        return [str(n) for n in self.data.users()] if self.data.users is not None else []

    def _users(self, _args: List[str], now: float) -> ConsoleResult:
        if self.data.users is None:
            return self._error("The user list is not available here.", now)
        try:
            names = sorted(self._saved_names(), key=str.lower)
        except Exception as exc:
            return self._error(f"The user list failed: {md_escape(exc)}", now)
        if not names:
            return self._result("No saved names yet. Order with a new name to add one.", now)
        title = "1 saved name" if len(names) == 1 else f"{len(names)} saved names"
        return self._result([f"# {title}"] + [f"- {md_escape(n)}" for n in names], now)

    def _order(self, args: List[str], now: float) -> ConsoleResult:
        usage = "Usage: `order <qty> <name>`, for example: `order 2 Sam Lee`"
        if len(args) < 2:
            return self._error(usage, now)
        try:
            qty = int(args[0])
        except ValueError:
            return self._error(f"{md_escape(args[0])} is not a number. {usage}", now)
        if not 1 <= qty <= MAX_ORDER_QTY:
            return self._error(f"The quantity must be 1 to {MAX_ORDER_QTY}.", now)
        if self.data.order is None:
            return self._error("Ordering is not available here.", now)
        refused = self.session.may_output("order beer", now)
        if refused:
            return self._error(refused, now)
        name = " ".join(args[1:])
        try:
            saved = self._saved_names()
        except Exception as exc:
            return self._error(f"The user list failed: {md_escape(exc)}", now)
        match = next((n for n in saved if n.casefold() == name.casefold()), None)
        if match is not None:
            return self._after_name(qty, match, False, now)
        by_lower = {n.casefold(): n for n in saved}
        similar = difflib.get_close_matches(name.casefold(), list(by_lower), n=3, cutoff=0.6)
        lines = [f"No saved name \"{md_escape(name)}\"."]
        if similar:
            lines.append("Did you mean: " + ", ".join(md_escape(by_lower[s]) for s in similar) + "?")
        lines.append(f"Type `yes` to add \"{md_escape(name)}\" and order {qty}, or type the order again with a "
                     "saved name.")
        self._pending_new = ("name", qty, name, True)
        return self._result(lines, now)

    def _after_name(self, qty: int, name: str, new: bool, now: float) -> ConsoleResult:
        """The name is settled: apply the beer queue's fridge rules, then place the order."""
        if self.data.order_check is not None:
            try:
                issue = self.data.order_check(qty)
            except Exception as exc:
                return self._error(f"The fridge check failed: {md_escape(exc)}", now)
            if issue is not None:
                kind, allowed, message = issue
                who = md_escape(name)
                if kind == "limited":
                    self._pending_new = ("fridge", int(allowed), name, new)
                    return self._result([md_escape(message),
                                         f"Type `yes` to order {allowed} beer for {who} instead."], now)
                self._pending_new = ("fridge", qty, name, new)
                return self._result([md_escape(message), f"Type `yes` to order all {qty} for {who} that way, "
                                     "or type the order again with fewer beers."], now)
        return self._place(qty, name, new, now)

    def _yes(self, _args: List[str], now: float) -> ConsoleResult:
        if self._pending_new is None:
            return self._result("Nothing to confirm.", now)
        stage, qty, name, new = self._pending_new
        self._pending_new = None
        if stage == "name":
            return self._after_name(qty, name, True, now)
        return self._place(qty, name, new, now)

    def _place(self, qty: int, name: str, new: bool, now: float) -> ConsoleResult:
        refused = self.session.may_output("order beer", now)
        if refused:
            return self._error(refused, now)
        try:
            reply = self.data.order(qty, name, new)
        except Exception as exc:
            return self._error(f"The order failed: {md_escape(exc)}", now)
        if isinstance(reply, tuple) and len(reply) == 2 and isinstance(reply[0], bool):
            return self._result(reply[1], now, kind=KIND_OK if reply[0] else KIND_ERROR)
        return self._result(reply, now)

    def _clear(self, _args: List[str], now: float) -> ConsoleResult:
        return self._result(None, now, ACTION_CLEAR)

    def _whoami(self, _args: List[str], now: float) -> ConsoleResult:
        mode = (" (developer mode)" if self.session.is_developer(now) else
                " (admin mode)" if self.session.is_admin(now) else "")
        if self.session.read_only(now):
            mode = (mode[:-1] + ", view only: remote)") if mode else " (view only: remote)"
        return self._result(f"{self.session.user}{mode}", now)

    def _dev(self, _args: List[str], now: float) -> ConsoleResult:
        """Developer mode (owner, 2026-12-12: ``dev`` from normal or admin mode, then the password)."""
        if self.session.is_developer(now):
            return self._result("Developer mode is already on.", now)
        return self._ask_for("dev", now)

    def _admin(self, _args: List[str], now: float) -> ConsoleResult:
        if self.session.is_developer(now):
            return self._result("Developer mode is on, and it includes admin mode.", now)
        if self.session.is_admin(now):
            return self._result("Admin mode is already on.", now)
        return self._ask_for("admin", now)

    def _ask_for(self, mode: str, now: float) -> ConsoleResult:
        """The group check and the lock, then the password prompt for ``mode`` ("admin" or "dev")."""
        if not self.session.allowed():
            self.session.audit("developer_refused" if mode == "dev" else "admin_refused", reason="not in the sudo group")
            return self._error(_group_message(self.session.user), now)
        wait = self.session.locked_for(now)
        if wait > 0:
            return self._error(f"Locked after {ta.MAX_FAILURES} wrong passwords: try again in {wait:.0f} s.", now)
        self.password_for = mode
        return self._ask_password()

    def _exit(self, _args: List[str], now: float) -> ConsoleResult:
        if self.session.is_developer(now):
            message = self.session.leave_developer(now, reason="exit typed")
            action = ACTION_DEV_OFF if self.session.is_admin(now) else ACTION_ADMIN_OFF
            return self._result(message, now, action, KIND_OK)
        if self.session.leave(now, reason="exit typed"):
            return self._result("Admin mode off.", now, ACTION_ADMIN_OFF, KIND_OK)
        return self._result("Admin mode is not on.", now)
