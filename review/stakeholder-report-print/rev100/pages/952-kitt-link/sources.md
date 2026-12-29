# 952 KITT LINK Operator Screen: sources

Revised 27 December 2026 for host marks p162 (struck from "It never": moves a train on its own; moves a turnout), p166 ("BUILD IT" at "B · not built yet"; "DONT USE FAKE NAMES JUST SAY name"), p167 (struck: "First step" and "Message to operator on duty"), p10 (a cancelled beer is still delivered). LM = origin/main docs/link-monitor.md; PM = origin/main docs/permission-modes.md; SAFETY = origin/main docs/SAFETY.md (main at e60094dd).

| Fact on the page | Source |
|---|---|
| Not a safety device; shows what was last seen; can be stale | LM:13-15; SAFETY; fact sheet H 6.2 |
| Tap socket, kernel USB monitor, mega_feed, files as inputs | LM "How it works", usbmon section; kitt_mega README; fact sheet H 4.4 P1, P6, P9 |
| View only today; opens no serial port; KITT LINK itself sends nothing to a board (no tab can send anything to a board) | LM:29-32, 984-985 |
| Today: orders; MUTE of a running lap; Test & routes starts the supervised lap as its own program (developer mode). The lap itself is a live sender, refused live today, so "no power or motion" is no longer written next to it | LM:29-32; PM "The Test & routes tab moves to developer mode" (lines 70-79); fact sheet H 9.4; Orders tab |
| Not barred, not designed yet: moving a train on its own; moving a turnout | host mark p162 (both struck from the "never" list); computed task (host decision of 27 December) |
| Never: replaces an emergency stop; proves track power is off | sample p162 items kept by the host; CL:86; LM:13-15 |
| Orders panel redrawn from the program: WHERE TO, ORDER BEER (saved name, 1 to 24 beers), ORDER CLOCKS, Cancel… | LM "Orders tab" (Where to, Order clocks, Order beer); sample p166 screenshot |
| "name" in place of example names | host mark p166 |
| B reads "not built yet"; no place is built; an order to B waits | LM Orders tab "Where to" |
| Host mark "BUILD IT" read as: build the unloader and wall lift at B | host mark p166; reading |
| A cancelled beer is still delivered; no return to the fridge | host marks p10 ("NO RETURN A CANCELLED BEER AFTER BEING ORDERED IS STILL DELIVERED"); computed task |
| Program on main offers Cancel only while no can is loaded (return to the fridge not designed) | LM "Order clocks" |
| Special guests first, never ahead of a started order; then first come, first served | LM "Special guests first" |
| One order served at a time (one fridge, one elevator) | LM "Live queue", Beer trains bullet |
| Tabs and what each shows; Alarms without "first step" and "who was called" | LM "Tabs (graphical window)"; host mark p167 |
| Why it matters (under the tab table): watching and ordering need no password; users, roster, routes and the lap need admin or developer mode | the table's "Who" column; PM; added for host mark p50 (every table says why it matters) |
| Acknowledge records that it was seen and resets nothing | sample p167 bullet; LM Alarms |
| Admin: "admin" + Pi password; re-lock 15 min idle; developer: "dev" + password, 10 min idle, 60 min limit; remote session view only | PM:62, 65, 76, 131-139; fact sheet H 9.5, 6.1 |
| Developer today: admin plus Test & routes; the minimal developer mode "turns on no developer switch"; safeguard switches designed, not built, each starts ON and goes back ON at exit; X13 (enter an occupied block by hand) and X14 (throw without the IR foul check) refused in every mode | LM:366-367 ("Not built yet: the developer switches"); PM:70-79, 87-89, table 3.3 rows X13, X14; fact sheet H 9.5 (Fable check of 27 December: the page had shown the switches as existing) |
| Not settled: dev from normal mode (PM) against only from admin (CLAUDE.md, SAFETY:47-49) | fact sheet H 7 C3 |
| Never bypassed list; modes not a security boundary | fact sheet H 9.5; PM:105-110 |
| Cannot show: traffic while port closed; hut 0 while mega_feed not running; real signal lamps; blocks without a detector (UNKNOWN) | LM "What it cannot show"; fact sheet H 6.1 (D-310) |
| Merged on main with tests | LM "Tests" |

Boxes on the right of the first drawing made taller after the Fable check (text touched the borders). Removed: the 3-wrong-passwords line, the stop-circuit file details (on the stop pages), the separate occupancy bullet (folded into "Cannot show").

## Host answers of 28 December (D-826)

Source for every line below: decisions.md D-826 (01:20 UTC 29 December, 18:20 Vancouver 28 December, UTC-7).

- Checked against D-826 items (1) to (4); no text on this page is settled by it (no "to be confirmed" triangle reading, no place C, D or E lettering, no 24 V machine supply text, no KITT name). No change; page not re-run.


## Host answers of 28 December (D-827)

- Pre-ordering: the dispatcher orders every train's moves in advance (host 'yes'); the page already reads this way.
- Orders for a later time, 15-minute steps, through KITT LINK: added to the project scope by the host; not designed (decisions.md D-827 (2)).
- Cancel bullet shortened to fit; the detail that the program on main offers Cancel only while no can is loaded stays in the row above (D-827 edit).
