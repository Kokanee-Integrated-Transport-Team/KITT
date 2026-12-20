"""KITT LINK's night mode (owner, 2026-12-12: "a night mode for kitt-link").

Day is KITT LINK as it has always looked. Night darkens the window (the desktop's dark GTK theme, PiXonyx or
Adwaita-dark) and gives every coloured text and indicator a **night tone of the same colour**, so a status
keeps its meaning and stays readable on dark: power ON green, OFF red, unknown yellow/amber, link blue,
admin purple. The drawings (track plan, System view, Cirkitt) go dark too (option B, D-102): a dark
canvas and a night version of every drawing colour (``NIGHT_DRAWING``), so occupied, clear, next block and
unknown stay told apart (tests check every pair). The SVG text is recoloured just before it is drawn
(``drawing``); no SVG file changes, and day mode draws the agreed day colours unchanged. Terminals stay dark monospace, as in day mode.

The choice (day, night, or follow the desktop) is remembered per user in
``$XDG_CONFIG_HOME/kitt-link/settings.json`` (``~/.config/...``), not in services/data.

View only: nothing here touches a board. Python 3.11 compatible. Standard library only. No GTK.
"""

from __future__ import annotations

import json
import os
import pathlib
import re
import tempfile
from typing import Dict, Mapping, Optional, Sequence, Tuple

DAY, NIGHT, AUTO = "day", "night", "auto"
CHOICES = (DAY, NIGHT, AUTO)
CHOICE_TITLES = {DAY: "☀ Day", NIGHT: "☾ Night", AUTO: "Follow the desktop"}

NIGHT_BG = "#1E1E24"          # the night window's background (contrast is checked against it and NIGHT_PANEL)
NIGHT_PANEL = "#2B2B33"       # a slightly lighter panel (lists, text views)
NIGHT_FG = "#E6E6EA"

# Day colour -> night tone, same hue family. Every night tone is checked (tests) for contrast >= 4.5 on
# NIGHT_BG and NIGHT_PANEL, and the state colours for staying apart from each other.
NIGHT_TONES: Dict[str, str] = {
    "#1A7F37": "#4CC26B",     # OK, power ON, rx: green
    "#C62828": "#FF6B6B",     # FAULT, power OFF, refused, errors: red
    "#B45309": "#F0A13A",     # stale, unknown, warnings: amber / yellow
    "#0B6E99": "#4FB3E0",     # tx, links, keywords: KITT LINK blue
    "#6A1B9A": "#C9A0F5",     # admin purple
    "#8E24AA": "#D08AE6",     # picked loco magenta
    "#7B3FA0": "#C29BE8",     # RFID reader bytes
    "#9A6700": "#E0B040",     # port open / close
    "#8A6100": "#E0B040",
    "#7F0000": "#FF8A8A",
    "#5F5F5F": "#B4B4BC",     # unwatched
    "#8A8A8A": "#A2A2AE",     # dim notes
    "#9E9E9E": "#A8A8B2",     # placeholder grey
    "#6A737D": "#A4AEB8",     # code comments
    "#1565C0": "#64A8F0",     # logic blue (text only; drawings keep their colours)
    "#202020": NIGHT_FG,      # ink
    "#000000": NIGHT_FG,
    # The track plan's colours, as TEXT (the block list, the PROG line): the drawing itself keeps them.
    "#0000DD": "#9DB0FF",     # occupied
    "#7070EA": "#A9AEF6",     # next block
    "#2E9E44": "#5CCB73",     # clear path
    "#E69500": "#F2B13C",     # stop / unknown hatching
    "#3D4752": "#B8C2CC",     # loco grey
    "#9A9890": "#B4B2AA",     # unknown grey
    "#B9B7AF": "#C6C4BC",     # unset leg grey
    "#111111": NIGHT_FG,      # gap black
}
NIGHT_CANVAS = "#1A1A22"      # the drawings' night canvas (option B, D-102); the colour key's swatches sit on it

# Day drawing colour -> night drawing colour (option B, D-102: "dark drawings too, with night track colours";
# Mom's question text: "occupied becomes light blue"). Checked by tests: every line or mark has a contrast
# of at least 3 on NIGHT_CANVAS (graphics, WCAG 1.4.11), text at least 4.5, and the track states stay apart.
NIGHT_DRAWING: Dict[str, str] = {
    # the track plan
    "#C4C4F4": "#6262AA",     # track (washed): a dim lavender that recedes, as by day
    "#0000DD": "#80C8FF",     # occupied: light blue
    "#7070EA": "#C890FF",     # next block ahead of a train: violet, apart from occupied and track
    "#2E9E44": "#5CCB73",     # clear path of the picked loco
    "#E69500": "#F2B13C",     # stop / unknown hatching
    "#9A9890": "#A6A49C",     # unknown grey
    "#B9B7AF": "#6E6C66",     # unset leg grey (dimmer than unknown)
    "#111111": "#E6E6EA",     # insulated gaps: light on dark
    "#3D4752": "#B8C2CC",     # loco grey
    "#8E24AA": "#D08AE6",     # picked loco magenta
    # canvases, chips and light tints -> dark
    "#FFFFFF": NIGHT_CANVAS, "#FEFEFE": NIGHT_CANVAS, "#FAFAFA": "#22222B", "#F2F2F2": "#26262F",
    "#FFF1D6": "#4A3A1C", "#FBE0E0": "#4A2626", "#E8F1FB": "#24344A", "#E3F4E6": "#21402A",
    "#D3DAE3": "#3A4350", "#C9D3DE": "#424C59",
    # ink and dark strokes -> light
    "#202020": NIGHT_FG, "#000000": NIGHT_FG, "#2C2C2A": "#D6D6DA", "#2F3138": "#C8C8D0",
    "#383A42": "#BEBEC6", "#5F5E5A": "#A8A7A2", "#5A6478": "#9AA4B8", "#534AB7": "#A79FF0",
}
# The track states that must stay told apart on the night canvas (day colours; tests check every pair).
DRAWING_STATES = ("#C4C4F4", "#0000DD", "#7070EA", "#9A9890", "#2E9E44")
_NAMED = {"white": "#FFFFFF", "black": "#000000"}
_HEX = re.compile(r"#([0-9A-Fa-f]{6}|[0-9A-Fa-f]{3})\b")
_NAMED_ATTR = re.compile(r'((?:fill|stroke|stop-color|color)\s*[=:]\s*"?)(white|black)\b')

# Light backgrounds used behind text -> night backgrounds. Strong coloured backgrounds (the KITT LINK badge,
# the HALT banner, the paused chip) keep their colour and their own text colour.
NIGHT_BACKGROUNDS: Dict[str, str] = {
    "#FFF3C4": "#4A3F14",     # highlighted line
    "#E8EEF2": "#33404A",     # code span
    "#FFFFFF": NIGHT_PANEL,
    "#F1E1F7": "#4A2F57",     # picked loco row
}
# The colours that carry a state, which must stay told apart at night (tests check every pair).
STATE_COLOURS = ("#1A7F37", "#C62828", "#B45309", "#0B6E99", "#6A1B9A", "#8A8A8A")

_ACTIVE = [DAY]               # the theme in force now (DAY or NIGHT), set by apply()


def active() -> str:
    return _ACTIVE[0]


def set_active(theme: str) -> None:
    _ACTIVE[0] = NIGHT if theme == NIGHT else DAY


def fg(colour: Optional[str], background: Optional[str] = None) -> Optional[str]:
    """A text colour for the theme in force. On a strong coloured background the day colours stay."""
    if colour is None or _ACTIVE[0] == DAY:
        return colour
    if background is not None and background.upper() == NIGHT_CANVAS:
        return drawing_colour(colour)       # a colour-key swatch: the drawing's own night colour
    if background is not None and background.upper() not in NIGHT_BACKGROUNDS:
        return colour
    return NIGHT_TONES.get(colour.upper(), colour)


def bg(colour: Optional[str]) -> Optional[str]:
    """A background colour for the theme in force."""
    if colour is None or _ACTIVE[0] == DAY:
        return colour
    return NIGHT_BACKGROUNDS.get(colour.upper(), colour)


def resolve(choice: str, desktop_dark: bool) -> str:
    """DAY or NIGHT for a choice; AUTO follows the desktop."""
    if choice == AUTO:
        return NIGHT if desktop_dark else DAY
    return NIGHT if choice == NIGHT else DAY


def desktop_is_dark(theme_name: str, prefer_dark: bool = False, color_scheme: str = "") -> bool:
    """The desktop's own setting: a dark GTK theme (PiXonyx, *-dark, Nightmare...), GTK's prefer-dark, or
    the GNOME colour scheme "prefer-dark"."""
    name = (theme_name or "").lower()
    return (prefer_dark or "prefer-dark" in (color_scheme or "")
            or any(word in name for word in ("dark", "onyx", "nightmare", "noir")))


def night_theme_name(installed: Sequence[str], desktop_theme: str) -> Optional[str]:
    """The dark GTK theme to use at night: the desktop theme's dark sibling (PiXtrix -> PiXonyx), else
    Adwaita-dark, else None (then GTK's prefer-dark setting is used)."""
    have = set(installed)
    sibling = {"PiXtrix": "PiXonyx", "PiXtrix_l": "PiXonyx_l", "tPiXtrix": "tPiXonyx"}.get(desktop_theme)
    for name in (sibling, "Adwaita-dark"):
        if name and name in have:
            return name
    return None


def night_css() -> bytes:
    """KITT LINK's own styles at night (its day CSS colours are replaced by these)."""
    return (# KITT LINK's own night surfaces, over the dark GTK theme (PiXonyx's #424344 / #505050 are too light for
            # every night tone to reach 4.5): the window NIGHT_BG, text views, lists and entries NIGHT_PANEL.
            f"window, .background, notebook > stack, notebook > header {{ background-color: {NIGHT_BG}; }}"
            f" textview text, textview, treeview.view, entry, scrolledwindow viewport"
            f" {{ background-color: {NIGHT_PANEL}; color: {NIGHT_FG}; }}"
            f" treeview.view:selected, treeview.view:selected:focus {{ background-color: #3D4A66; color: {NIGHT_FG}; }}"
            f" label {{ color: {NIGHT_FG}; }}"
            " button.kitt-stop { background-image: none; background-color: #C62828; color: #FFFFFF; }"
            " button.kitt-stop:disabled { background-color: #5A2E2E; }"
            " button.kitt-muted { background-image: none; background-color: #B45309; color: #FFFFFF; }"
            " box.kitt-admin { background-color: #6A1B9A; border-radius: 4px; }"
            f" box.kitt-focus {{ background-color: {NIGHT_BACKGROUNDS['#FFF3C4']}; border-radius: 4px; }}"
            f" treeview.kitt-locos:selected {{ background-color: {NIGHT_BACKGROUNDS['#F1E1F7']}; color: {NIGHT_FG}; }}"
            f" frame.kitt-card {{ background-color: {NIGHT_PANEL}; border: 2px solid #D08AE6; border-radius: 6px; }}"
            " box.kitt-halt { background-color: #C62828; border-radius: 4px; }"
            # the drawings' dark canvas (option B, D-102)
            f" .kitt-canvas {{ background-color: {NIGHT_CANVAS}; border: 2px solid #55555E; border-radius: 4px; }}").encode("utf-8")


def drawing_colour(colour: str) -> str:
    """A drawing colour at night: its NIGHT_DRAWING colour, else its text night tone, else unchanged."""
    c = colour.upper()
    if len(c) == 4:
        c = "#" + "".join(ch * 2 for ch in c[1:])
    return NIGHT_DRAWING.get(c) or NIGHT_TONES.get(c) or colour


def night_svg(svg: str) -> str:
    """An SVG drawing in night colours: every colour through drawing_colour, on a NIGHT_CANVAS backdrop."""
    out = _NAMED_ATTR.sub(lambda m: m.group(1) + _NAMED[m.group(2).lower()], svg)
    out = _HEX.sub(lambda m: drawing_colour(m.group(0)), out)
    start = re.search(r"<svg\b[^>]*>", out)
    if start is None:
        return out
    backdrop = (f'<rect x="-100000" y="-100000" width="200000" height="200000" fill="{NIGHT_CANVAS}" '
                'data-kitt-night="canvas"/>')
    return out[:start.end()] + backdrop + out[start.end():]


def drawing(svg: str) -> str:
    """The SVG to draw for the theme in force (day: unchanged)."""
    return night_svg(svg) if _ACTIVE[0] == NIGHT and svg else svg


def console_look(day: Mapping[str, str]) -> Dict[str, str]:
    """The Console's colours for the theme in force (its day palette is link_admin.LINK_CONSOLE)."""
    if _ACTIVE[0] == DAY:
        return dict(day)
    out = {}
    for key, colour in day.items():
        out[key] = bg(colour) if key.endswith("_bg") else fg(colour)
    return out


# -- the remembered choice ----------------------------------------------------------------------

def settings_path() -> pathlib.Path:
    base = os.environ.get("XDG_CONFIG_HOME") or str(pathlib.Path.home() / ".config")
    return pathlib.Path(base) / "kitt-link" / "settings.json"


def load_choice(path: Optional[pathlib.Path] = None) -> str:
    """The saved choice (DAY when nothing usable is saved). Never raises."""
    try:
        data = json.loads((path or settings_path()).read_text(encoding="utf-8"))
        choice = data.get("theme") if isinstance(data, dict) else None
    except (OSError, ValueError):
        return DAY
    return choice if choice in CHOICES else DAY


def save_choice(choice: str, path: Optional[pathlib.Path] = None) -> str:
    """Save the choice for this user. Returns "" or why it could not be saved (the choice still applies)."""
    if choice not in CHOICES:
        return f"unknown theme {choice!r}"
    path = path or settings_path()
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
            if not isinstance(data, dict):
                data = {}
        except (OSError, ValueError):
            data = {}
        data["theme"] = choice
        fd, tmp = tempfile.mkstemp(prefix=".settings.", suffix=".tmp", dir=str(path.parent))
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            json.dump(data, fh, indent=1, sort_keys=True)
        os.replace(tmp, path)
    except OSError as exc:
        return f"not saved ({exc})"
    return ""


# -- contrast (WCAG) -----------------------------------------------------------------------------

def _luminance(colour: str) -> float:
    h = colour.lstrip("#")
    channels = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def contrast(a: str, b: str) -> float:
    la, lb = sorted((_luminance(a), _luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def distance(a: str, b: str) -> float:
    """How far apart two colours look, roughly (RGB distance weighted for the eye)."""
    ha, hb = a.lstrip("#"), b.lstrip("#")
    ra, ga, ba = (int(ha[i:i + 2], 16) for i in (0, 2, 4))
    rb, gb, bb = (int(hb[i:i + 2], 16) for i in (0, 2, 4))
    r = (ra + rb) / 2
    return (((2 + r / 256) * (ra - rb) ** 2) + 4 * (ga - gb) ** 2 + ((2 + (255 - r) / 256) * (ba - bb) ** 2)) ** 0.5


def night_pairs() -> Sequence[Tuple[str, str]]:
    return [(day, NIGHT_TONES[day]) for day in NIGHT_TONES]
