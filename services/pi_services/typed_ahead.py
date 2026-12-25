"""Keys typed before a question is shown never answer it (AUD-B2-07, AUD-B7-06).

A terminal keeps what is typed until the program next reads it: whole lines, and a line not yet ended with
Enter. Without this, an Enter pressed while the lap was clearing leftover state answers the ON question when it
comes, and a second one answers GO, without the person having seen either. The same goes for several lines
pasted at one question: the first line answers it and the rest wait for the next ones.

discard_typed_ahead() throws away what is waiting (tcflush TCIFLUSH). The lap, the supervised drive and the
run-now confirmation call it immediately before each question is shown, after the text that leads up to it.
If it fails (input that is not a terminal, a terminal that has gone away) the caller does not ask, and the
answer is no: unknown never reads as a yes (D-001).

It cannot delay or swallow a stop. It is one call that does not wait. Ctrl-C and Ctrl-\\ are turned into signals
by the terminal the moment they are pressed; they are never among the waiting input, so there is nothing of
them to throw away, and the signal's handler runs as soon as the call returns. KITT LINK's STOP LAP sends a
signal too. The drive's single-key stops (SPACE, 0, q) are read only while driving, after the last question,
and nothing is discarded there.

Enter on a question that is on the screen still accepts its pre-typed answer (D-374): that is the person's
answer to a question they can see.

Python 3.11 compatible. Standard library only.
"""

from __future__ import annotations

import sys
from typing import Optional


def discard_typed_ahead(stdin=None, termios_mod=None) -> Optional[str]:
    """Throw away what was typed at the terminal and not read yet: whole lines and a line not ended with Enter.
    Returns None when that was done, or why it could not be done (then the caller must not ask)."""
    try:
        if termios_mod is None:
            import termios as termios_mod   # Unix only; imported here so the module imports on other platforms
        stream = sys.stdin if stdin is None else stdin
        termios_mod.tcflush(stream.fileno(), termios_mod.TCIFLUSH)
    except Exception as exc:  # noqa: BLE001 - any failure means the keys may still be there: the answer is no
        return f"{type(exc).__name__}: {exc}" if str(exc) else type(exc).__name__
    return None


def not_asked(why: str) -> str:
    """What to tell the person when the keys could not be thrown away (``why`` from discard_typed_ahead)."""
    return f"could not throw away keys typed before this question ({why}): not asked, so the answer is no"
