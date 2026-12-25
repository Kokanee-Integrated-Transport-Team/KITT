# KITT Link Monitor

A permanent, read-only window on the Pi. Its Monitor tab is in quarters. The top-left quarter is
the layout's track plan (the same drawing as in the layout's README), recoloured live to show which
blocks were last reported occupied and which way each turnout is set, with the locomotives in a
panel at its side. The top-right quarter lists the blocks, turnouts and sensors. The bottom half
shows the serial traffic between the Pi and the EX-CSB1 command station (left pane), and on the
Mega side everything between the Pi, the Arduino Mega and the tag reader (right pane).

Related documents: [throttle-design.md](throttle-design.md) (the Throttle window, throttle debug,
HALT override), [commissioning.md](commissioning.md) (proving each sensor sits at its block),
[sensor-pins.md](sensor-pins.md) (design only: reassigning sensor pins from admin mode).

> **The Link Monitor is not a safety device.** It shows what was *last seen* on a link. That can
> be stale, incomplete or missing entirely. **Never use this screen to decide that track power is
> off** or that a train has stopped. Use the e-stop and look at the layout.

## Tabs (graphical window)

The graphical window (`--gui`) has nine tabs for everyone, two **admin tabs** (Users & totals,
Roster) shown only in **admin mode**, and two developer tabs (**Test & routes** and **cirKITT Designer**,
D-217) shown only in **developer mode**, which includes admin mode (see "Admin mode" and "Developer mode"
below). The number keys switch between the tabs that are shown: `1` is the first, `0` the tenth, `-` the
eleventh and `=` the twelfth (developer mode shows 13 tabs: click the last one). `--tab NAME` opens on one
(`monitor`, `alarms`, `sensors`, `system`, `schedule`, `statistics`, `orders`, `runmode`, `console`; the old
name `wiring` opens System); an admin or developer tab (`users`, `roster`, `test`, `cirkitt`) is refused,
because those modes are entered only on the Console tab.

No tab can send anything to a board. Two controls reach *other programs* (never the CSB1): the
Test & routes tab starts the supervised lap as its own program and can send it Ctrl-C, and the MUTE
button along the top saves the mute setting and asks a running lap to apply it. See "Test & routes
tab" and "MUTE button" below.

"Debug" means only the Throttle window's debug mode (`docs/throttle-design.md`). The tab that
was called Debug is now **Test & routes**.

| Tab | What it shows |
|---|---|
| **Monitor** | In quarters: the track plan top left (always a quarter of the tab, whatever the window size) with the locomotives in a panel at its side that folds away; BLOCKS & TURNOUTS and SENSORS top right; the two link panes across the bottom half. See "Monitor tab" below. |
| **Alarms** | At the top the **stop panel**: why the layout stopped, where, the first step, and who was called. Below it every alarm that is active or not yet acknowledged, the worst first, or the whole history, with the details and what to do for the one selected. **Acknowledge…** writes the alarm log and resets nothing. See "Alarms tab". |
| **Sensors** | Every sensor, grouped by type: track power and current, block detectors, RFID readers, turnout positions (one row each), IR sensors, the EX-RAIL sensors of the flashed sketch, the lift, elevator, fridge and load cell, the layout's **lights** (see "Lights on the Sensors tab"), and the board links. Click a group to open it (all start closed; **Expand all** / **Collapse all**). Each row shows the status, the reading now, the last report and the value before that. Select a row for its details, the board and pin it is wired to and what it serves. **Double-click** a sensor for "Where this sensor is used". Sensors that are planned but not wired are grey PLACEHOLDER rows. See "Where a sensor is used" below. |
| **System** | One BMS-style view of the whole system (replaced the System drawing and the Wiring tab, owner 2026-12-12): power supplies, e-stop, Pi, CSB1, Mega, sensors, track and outputs, with power (red) and logic (blue) links, each device coloured by what KITT LINK sees now. Filters along the top: layer (Both, Power, Logic), Systems, Kind, Status, Focus on an area and Find. Click a device for its details (tag, system, area, units, live facts, connections); double-click or **Focus here** for it and what it connects to; the wire schedule of what is shown, under the details, with the Wiring tab's wire numbers. See "System tab" below. |
| **Schedule** | Every timed or automatic job and the train it drives: the timed lap test (run times, next run, last run, whether `lap_scheduler serve` is running and in which mode), the supervised lap (its log), the PROG track reader, the CSB1's own EX-RAIL routes and automations from the flashed sketch, and the beer delivery (PLACEHOLDER until it is built). Click a job to open its side panel with the written description (while it is open, the table hides When, Next and Last run, which the panel shows); **Show code** in it shows the job's EX-RAIL code, read-only. See "Schedule: a job's code" below. |
| **Statistics** | Total beers, total volume, delivery distance and deliveries, the weekly and all-time leaderboards (every saved user, 0 too), deliveries per train, and the test laps run. An **Order beer… (Orders tab)** button opens the Orders tab. |
| **Orders** | **Where to** (the place the order goes to), a clock for each open order and the switches of the places; **Order beer** (a name box that completes saved names, 1 to 24 beers, Order), the fridge line, the big-order question when it applies, and the live beer queue: place, name, beers ordered, delivered and outstanding, state, train, and a **Cancel…** button per open order. See "Orders tab". |
| **Run mode** | Commissioning, with a person at every run, is the only mode; normal mode is shown as LOCKED. Then the acceptance tests, and the emergency stop buttons ("source not built" today). Nothing on the page can be pressed. See "Run mode tab". |
| **Console** | A few KITT commands (`help`, `status`, `alarms`, `stops`, `mode`, `locos`, `users`, `order`, `stats`, `whoami`, `clear`). It is not a shell. Admin and developer mode are entered here. See "Console", "Admin mode" and "Developer mode". |

Admin tabs, shown only in admin mode, and the developer tab Test & routes, shown only in developer
mode (or while a lap runs):

| Tab | What it shows |
|---|---|
| **Test & routes** (developer mode) | Every route and automation under a descriptive name, the last route run, ★ quick-access pins; the supervised test lap in a terminal on the tab with a STOP LAP button; and a live readout of the CSB1 link, the Mega link and every sensor. |
| **Users & totals** | **Add user…** at the top (it asks for a category); every user with their category, this week's and all-time beers, and a **Show** filter by category; select a user, then **Edit <name>** to rename, delete, set the category, save a member's organization email or correct a total (with a reason); the backups with **Backup now** and **Restore selected…**; the newest admin changes. |
| **Roster** | The four locos: picture, ID, name, model, road, TYPE and priority; click one for its history and the write-ups. The same view as the read-only Roster window, plus the edit controls: a loco's train type, its own priority, and the priority of each type. |
| **cirKITT Designer** | Developer-mode tab, shown only in developer mode (D-217). Design: the pin-level wiring drawn with wire colours and gauges (zoom, pan, click for details) over the wire schedule. Simulate: the gauge and load checks and the electrical rules check. Build: wire list, cut list, BOM, netlist, and an export with printable labels. Edit draft: changes to the wiring as a draft (never the repository files), exported as a patch. LIVE: the wiring coloured by what KITT LINK hears, read only. Test: passive commissioning steps, stage changes kept in a test draft with a strict admin audit line and exported as a patch (`docs/cirkitt-designer.md`). |

The System tab draws `hardware/wiring/kitt-system.toml`. **It is a draft.** Items
taken from KITT's firmware and BOM notes are drawn solid, but they have not been checked against
the layout. Everything not known yet is a **PLACEHOLDER**: its box is grey and dashed, and its line is
dashed in its layer's colour (power red, logic blue). Do not wire from it. Fill
in the placeholders in that file, then regenerate the drawings in `hardware/wiring/`:

```bash
python3 -m services.pi_services.link_system --write
```

`services/pi_services/link_sensors.py` keeps each sensor's newest and previous readings, and
`services/pi_services/link_system.py` loads and draws the system file. Neither opens a device.

### Monitor tab

- **Top left, LAYOUT:** the track plan fills the quarter (owner, 2026-12-11). The tab is a grid of
  equal rows and columns, so the plan keeps the top-left quarter as the window is resized. On this tab
  the drawing is cropped to the track and its labels (`link_plan.panel_svg`: the legend row is
  dropped and the white margins trimmed), so it scales as large as the quarter allows. The colour
  key opens from the **Key** button in the panel's title line; the "Occupancy unknown" and picked-loco
  notes sit in that title line too, one line each (point at them for the full text), so nothing
  covers the plan. At its right side, a tiny **LOCOS** strip lists each active loco as its number (in
  its control colour) and speed; point at a row for the rest (model, TYPE, who controls it, where it
  is, route, history). The strip is always shown (no fold-away bar).
  Click, double-click and Esc work as before (see "Locomotives, and the path ahead").
- **Test oval | Full layout (planned):** the two buttons at the start of the panel's title line choose the
  drawing. Every start is on the test oval; the choice is not remembered. See "Full layout view".
- **On the plan:** after each block's name, where its occupancy comes from: `[S]` sensor, `[L]` logic,
  `[S+L]` both, `[?]` UNKNOWN (amber hatching); the Key button explains them, and "Occupancy unknown
  in N blocks" in the title line warns when any block is UNKNOWN. **Click a train's ID** on the plan
  for its info card, with **View entire roster** (see "Locomotives, and the path ahead").
- **HALT banner:** when the occupancy engine halts KITT, a red banner under the header gives the
  reason. Its **Acknowledge halt** button is shown only in admin mode. See "Occupancy and the HALT
  banner".
- **Checked by eye… (admin mode):** under BLOCKS & TURNOUTS, records a block you saw empty, a loco
  you saw in a block, or an unidentified train that is not on the track. See "Occupancy and the HALT
  banner".
- **Top right:** BLOCKS & TURNOUTS (each block's state and age, the PROG track, the turnouts, whether
  the CSB1's replies are live), and **SENSORS**: every sensor with its status and reading. **Click** a
  sensor for a small popover: what it is, the board and pin it is wired to, the block or turnout it
  serves, its reading now and the one before, whether it is a placeholder, and how many files name it.
  **Double-click** opens it on the Sensors tab, selected and scrolled to, with only that sensor listed
  and a bar "Showing sensor X · Show all" to list them all again. The popover waits the desktop's
  double-click time, so a double click does not flash it.
- **Bottom half:** the CSB1 pane and the ARDUINO MEGA pane (its sensor link: BD20, RFID and,
  later, the lift, elevator, fridge and IR sensors).

### Full layout view

The **Full layout (planned)** button shows the full-size layout beside the test oval's page (D-765). It is
**planned, not built**, and the drawing says so.

- **What it shows:** the whole track, 16 blocks and 16 turnouts by name, and the places A to D. Not to scale.
- **Phases by line style and label:** Phase 1 single line, Phase 2 double line, Phase 3 dashed. The colours
  are none of the test oval's state colours. The **Key** button lists every block.
- **No state, ever:** every block is "planned, not built". None is free, occupied or unknown, whatever a
  board reports.
- **Trains only with `--demo`:** the planned trains, each in a dashed box that starts with DEMO.
- **Warnings stay on the screen:** the alarm count, the stop banner and the HALT banner show in this view too.
  They are about the layout that KITT runs on, never about the planned one.
- **Everything else keeps reading the test oval:** the header, BLOCKS & TURNOUTS, SENSORS, LOCOS, the link
  panes and every other tab (System and Alarms too). While the full layout is shown, the labels of
  BLOCKS & TURNOUTS and LOCOS and the notes in the title line say "test oval".
- **Drawing only:** it adds no command and no input from a board.

The files are in [`kitt/layouts/full-size-planned/`](../kitt/layouts/full-size-planned/README.md), marked
`planned = true`. The dispatcher, the supervised lap and drive, the Throttle window, the right-of-way plan
and the occupancy engine refuse a layout with that mark, and so does `--layout`.

### System tab

One BMS-style view of `hardware/wiring/kitt-system.toml`, built by `services/pi_services/link_bms.py`
(design: [kitt-link-bms.md](kitt-link-bms.md)). It replaced the separate System drawing and the Wiring
tab (owner, 2026-12-12: "Yes, remove Wiring when System lands"). View only: nothing on it reaches a
board or another program.

- **Layer:** Both, Power or Logic.
- **Systems, Kind, Status:** chips; none chosen shows all, several chosen show any of them. Systems are
  the equipment tags' systems; until the tag registry is on main every device is **Unassigned** and the
  line under the filters says so. Kind comes from the inventory (`hardware/wiring/inventory.toml`).
- **Focus:** an area (from the equipment tags; greyed until they are on main). **Find:** a tag, name or id.
- A placeholder that doesn't match a filter is still shown ("N placeholders kept"): only Status can
  leave the unknown out.
- Systems, Focus, Find and **Focus here** also draw what the chosen devices connect to, **one step out**
  (faded, "N more hidden"). A link to something the filters leave out ends in a grey "→ name (hidden)"
  stub: click its label to show that device. A device with no power link recorded gets a dashed red
  **power ?**: its supply is not known, and nothing is guessed. (Leaving filtered items out is the
  default; drawing them faint instead is one setting, `link_bms.FILTERED_OUT`, for the owner to choose.)
- **Show all** clears the filters; the layer stays. Esc on the tab (also while typing in Find) clears the
  filters and the selection. Changing anything on the toolbar ends "Focus here".
- **A fault is never filtered away silently.** The line above the drawing starts with what the filters
  leave out that needs attention, for example "Hidden by the filters: 1 FAULT (EX-CSB1)", also for stale
  devices and those with no report yet; the line is red when a FAULT is hidden. A device drawn one step
  out keeps its fault, stale or no-report text.
- Each drawn line has its wire number (P1…, L1…, as on the old Wiring tab); a line whose board link KITT
  LINK does not see now is dotted; the key is in an empty corner of the drawing, or under it when none is.
- The panel at the right: the device's tag, system, area, its units (inventory items, with stage;
  a part that left service says RETIRED with the date), what
  KITT LINK sees now, notes and connections. **Focus here** (or a double-click) shows it and its
  neighbours.
- The wire schedule under the details lists the links drawn or stubbed, power first, with the wire numbers
  the Wiring tab used (P1…, L1…): from and to, then pins, voltage and status; the selected device's wires
  are bold. It sits beside the drawing so the drawing has the tab's whole height.

### Lights on the Sensors tab

The **Lights** group lists the layout's lights (owner, 2026-12-12), from `services/pi_services/link_lights.py`.
View only: nothing on it switches a light. It shows only what a board reported:

| Light | What it shows |
|---|---|
| **Track-power lamp** (Mega D33 green / D32 red / D31 yellow) | the Mega's own answer to mega_feed's lamp letter (`OK green` ... `OK dark`). mega_feed shows an answer only when it changes, so the newest one is **live** while the Mega's link is heard (any line within 5 s), **last known** with its age when the link is silent, and **unknown** after a READY, the link closing or going down, or `WATCHDOG flash` (the next, unchanged answer would not be shown), and when nothing was seen. The letter is in the details, never shown as the lamp's state |
| The inventory's other lights (`kind = "light"` in `hardware/wiring/inventory.toml`) | by stage: **not built** (planned, acquired), **not commissioned** (installed, tested), or built but not readable by KITT LINK. The block signal lamps note the CROR design (PR 129) |
| Planned lights not in the inventory yet | grey **not built** rows naming where they come from: the Pi temperature bar (kitt_mega 2, PR 109), each block's occupancy lights 1-5 (PRs 117, 133), the hut street lamps, EPICAC's rows (PRs 87, 102). Each goes away by itself once an inventory light covers it |

The inventory is read when KITT LINK starts. Equipment tags will name the lights once they are on main.

### Where a sensor is used

Double-click a sensor on the Sensors tab. The window "Where this sensor is used" lists every file
line that names it, in four groups, each with a button:

| Group | Files | Button |
|---|---|---|
| Wiring diagram | `hardware/wiring/kitt-system.toml`: the device and its connections | **Go to System**: the System tab focused on the device and what it connects to, both layers, selected (outlined in blue), its wires bold in the table, and "where <sensor> is wired" in the line above; **Show all** (or Esc) clears it |
| Logic | the layout folder's `block_signals.toml`, `map.toml`, `automation.toml`, `diagram.toml` and `occupancy.toml` (when it exists), and the IR foul check rule in `throttle_modes.py` | **Open file**: the file, read-only, with the line marked |
| Routes and EX-RAIL | `kitt/routes/routes.toml`, the flashed sketch `kitt/ex-csb1/myAutomation.ino` and the oval's candidate sketch | flashed sketch and routes.toml: **Go to Schedule**, the job's side panel with its code shown and the line marked; candidate sketch: **Open file** |
| Firmware pins | the pin constants in `firmware/*/` (pseudocode, not flashed) | **Open file** |

The index is built once at start by `services/pi_services/link_xref.py`, from the files on disk. A
configuration line names a sensor when it holds the sensor's id (`occ:B1`, `turnout:T1`), its block
(`west_curve`), its Mega channel (`B1`) or its turnout (`T1`); comments are skipped. Another layout
file is added by naming it in `LOGIC_FILES` in that module. A file that cannot be read is listed as
a problem on the Sensors tab and never stops KITT LINK. Nothing in this window can change a file or
a board.

The layout's `occupancy.toml` also names sensors of its own: the RFID readers of the direction
pairs (`rfid:RFID-A`, `rfid:RFID-B`), the turnout foul IR sensors (`ir:IR-T1` ...) and the bypass
siding IR sensors (`ir:IR-SB-E` ...). They are listed on the Sensors tab (RFID and IR groups) as grey
PLACEHOLDER rows until they are fitted, and their where-used window shows the occupancy.toml lines
that name them (and, for a foul IR sensor, the IR foul check rule in `throttle_modes.py`).

Two things to know:

- The flashed sketch belongs to a different track plan (main loop, staging siding, delivery spur).
  Its `SENSOR_LOOP_EXIT`, `SENSOR_STAGING_EXIT` and `SENSOR_DELIVERY_EXIT` (VPIN 40, 41, 42) are listed
  as EX-RAIL sensors, PLACEHOLDER until the CSB1 reports them (`<Q n>` / `<q n>`). Its turnouts 1
  and 2 are CSB1 turnout ids 1 and 2, the ids the oval's T1 and T2 use, so they are listed under T1 and
  T2 with the note "flashed sketch".
- How pins could later be reassigned from admin mode is a design only:
  [sensor-pins.md](sensor-pins.md).

### Schedule: a job's code

Click a job: a panel opens at the right with its written description (close it with **Close ✕**).
Under the job's name, **Show code** shows the code behind it, read-only, in a monospace font
(JetBrains Mono when it is installed, else DejaVu Sans Mono):

- an EX-RAIL route or automation: its lines in the flashed sketch, the SEQUENCE it starts with
  `SENDLOCO`, and its entry in `kitt/routes/routes.toml`;
- the lap test (timed or supervised): ROUTE 101 and SEQUENCE 201;
- the PROG track reader and the beer delivery have no EX-RAIL code, and say so.

Sensor and turnout ids in the code (`SENSOR_LOOP_EXIT`, `CLOSE(1)`) are underlined: click one to open
that sensor on the Sensors tab. Changing the code means reflashing the CSB1; KITT LINK never does that.

### Font

KITT LINK uses **D-DIN** for everything except terminal-type views (owner, 2026-12-11), once it is
installed on the Pi; until then it keeps the desktop font and says nothing. The Throttle window does
the same, and the track plan and System drawings put D-DIN first in their font list.

Terminal-type views keep a monospace font, so columns still line up:
- the CSB1 and Arduino Mega link panes (Monitor and Test & routes tabs);
- the Console tab: its output, the `kitt>` prompt and the input line;
- the supervised lap terminal on the Test & routes tab (JetBrains Mono);
- the Schedule tab's code panel and the read-only file window from "Where this sensor is used";
- the Throttle window's "would send" list and its raw DCC-EX command box.

How it works: `link_admin.ui_font` finds the family `D-DIN` (only the plain family counts, not
Condensed or Expanded); `link_admin.ui_font_css` sets it on every widget just below application
priority and puts monospace back on anything GTK marks `.monospace` or KITT marks `kitt-mono`.

**Installing D-DIN on the Pi.** D-DIN is by Datto Inc. (2017), under the SIL Open Font License 1.1:
free to use, and it may be bundled with software, but not sold on its own. Font Squirrel hosts it
(https://www.fontsquirrel.com/fonts/d-din, licence at https://www.fontsquirrel.com/license/d-din):
eight OTF styles (D-DIN Regular, Italic, Bold; Condensed Regular, Bold; Expanded Regular, Italic, Bold).

1. In a browser on the Pi, open https://www.fontsquirrel.com/fonts/d-din and press **Download OTF**
   (it saves a zip, usually `~/Downloads/d-din.zip`). Font Squirrel may refuse downloads from
   command-line tools, so use the browser.
2. In a terminal:
   ```bash
   mkdir -p ~/.local/share/fonts/D-DIN
   unzip -o ~/Downloads/d-din.zip -d ~/.local/share/fonts/D-DIN
   fc-cache -f
   fc-list | grep -i "d-din"
   ```
   The last line should list the D-DIN files. No `sudo` is needed: the font is for your user only.
3. Close and reopen KITT LINK.

To go back to the old font, delete `~/.local/share/fonts/D-DIN`, run `fc-cache -f` and reopen KITT LINK.

### Console

The Console tab runs a few KITT commands. Type `help` for the list:

| Command | What it does |
|---|---|
| `help` | lists the commands |
| `status` | what KITT LINK sees now: link status, track power (last seen), active locos, whether a lap runs, the alarm count, admin mode |
| `alarms` | the alarms that are active or not yet acknowledged (at most 20 lines). Reads only: acknowledge on the Alarms tab |
| `stops` | the stop panel's lines |
| `mode` | the run mode and why normal mode is locked |
| `locos` | the roster: ID, name, model, train type and priority |
| `users` | the saved names for beer orders |
| `order <qty> <name>` | orders beer for a saved name, with the same fridge rules as the Orders tab. A name that is not saved gets "Did you mean …?" and is added only after `yes`; a partial order, or 1 beer when nothing is free, also needs `yes`. The order goes to the only place that is switched on; with several on, order on the Orders tab |
| `stats` | the beer total, the top of both leaderboards and the test laps |
| `whoami` | the Pi user KITT LINK runs as |
| `clear` | clears the Console |
| `exit` (or `leave`) | leaves developer mode (back to the mode `dev` was typed in), else admin mode (listed only while one is on) |

**It is not a shell.** Nothing typed there is passed to the Pi's shell or to any program. The
Up and Down keys bring back earlier commands (never a password).

**Look.** The Console matches the rest of KITT LINK: its normal light background, the same
monospace font as the CSB1 and Mega panes, and KITT LINK's colours: headings, commands and numbers
in blue `#0B6E99`, "ok" in green `#1A7F37`, errors in red `#C62828`, notes in grey `#8A8A8A`, and the
lines that say admin mode is on or off (after `admin`, `exit` or the Leave button) in bold admin
purple `#6A1B9A`, like the admin prompt `kitt#`. (From 2026-12-11 it was briefly a dark Darcula
terminal; the owner asked for it back in LINK's colours the same day. The lap terminal on the Test &
routes tab stays dark.) The output is formatted like a Markdown view: `# heading` is bold and
coloured, `**bold**`, `` `code` `` spans are tinted, `- ` lines are bullets and `> ` lines are dimmed
notes; the markers themselves are not shown. What you type
is shown exactly as typed. The formatting is worked out in
`link_admin.console_spans` (no GTK; tested) and drawn with text tags.

### Admin mode

Admin mode is for light changes (owner, 2026-12-12). It shows the two admin tabs (Users & totals,
Roster). The Test & routes tab moved to developer mode on 2026-12-12 (below).

- **Entering it:** type `admin` on the Console tab (it was `sudo` until 2026-12-12; `sudo` is now an
  unknown command). There is no button, and `help` does not list it.
  The Console asks `[admin] password for <user>:`, and the text box hides what is
  typed. The Pi decides, exactly as for the Pi's own `sudo` command: PAM service `sudo` must accept the
  password, and the user KITT LINK runs as must be in the Pi's `sudo` group. The check runs in the
  background (PAM waits about 3 s after a wrong password), so the window keeps updating. A wrong
  password asks again ("Sorry, try again."); after 3 wrong passwords it locks for 60 s. Esc or
  Ctrl+C cancels.
- **KITT stores no password.** It is used once for the check and is never shown, kept, logged or
  added to the Console's history.
- **While it is on:** a purple banner along the top says `ADMIN MODE · <user> · re-locks after 15
  min idle` with the minutes left, and has a **Leave admin mode** button. The Console prompt
  changes from `kitt>` to `kitt#`.
- **Leaving it:** the Leave button, `exit` (or `leave`) in the Console, or 15 minutes without
  activity. Activity is a key in KITT LINK (keys typed into the lap's terminal included), a command,
  or an action on an admin tab (selecting a user, an edit). The admin tabs disappear, and developer
  mode ends with admin mode.
- **Every admin change is checked again:** if admin mode re-locked in the meantime, nothing is
  changed and the tab says so. Delete and Restore check again after their question is answered, so a
  question left open past the re-lock changes nothing.
- **Logged or not done:** if the audit line for an admin change cannot be written (disk full, file
  not writable), the change is undone and the tab says nothing was changed. **Acknowledge halt** and
  the Orders tab's **Put back in queue…** write their audit line first: if it cannot be written,
  nothing is done (the HALT stays latched; the order stays released).
- **Logged:** entering, a refused or wrong password, leaving, and every admin change go to
  `services/data/admin_audit.jsonl` (who, when, what; for edits the before and after).
- A user who is not in the `sudo` group is told so; no password is asked.

### Developer mode

Developer mode adds to admin mode (owner, 2026-12-12: "dev allows for bigger permissions"). The full
design is `docs/permission-modes.md`; what is built so far is only this:

- **Entering it:** type `dev` on the Console tab, in normal or admin mode. The Console asks
  `[dev] password for <user>:` and checks it exactly as for `admin` (PAM service `sudo`, the Pi's
  `sudo` group, the same 3-try lock). It asks even when admin mode is already on. `help` does not list
  `dev`. Entering it from normal mode turns admin mode on with it.
- **While it is on:** the banner says `DEVELOPER MODE · <user> · ends after 10 min idle or 60 min in
  all`, with the minutes left. The Console prompt is `kitt!`. The admin tabs and the **Test & routes**
  tab are shown (owner, 2026-12-12: the test lap tab "should only be in dev mode").
- **Leaving it:** `exit` (or `leave`) goes back to the mode `dev` was typed in (admin, or normal); the
  **Leave admin mode** button, admin mode's own re-lock, or closing KITT LINK turn both off. It also
  ends after 10 min without activity, or after 60 min in all (type `dev` again).
- **Logged:** `developer_on` (and from which mode), `developer_off` (and why), a refused `dev`, in
  `services/data/admin_audit.jsonl`.
- **Proof for other programs:** the admin proof file (`admin_token.py`) now carries a `level`:
  `developer` while developer mode is on, `admin` otherwise (older files count as admin). A program
  that needs developer mode asks `admin_token.check(token, path, level="developer")`; a developer proof
  also passes an admin check.
- **A running lap is never stranded.** While a supervised lap runs, the Test & routes tab stays
  shown in every mode, so its STOP LAP button never disappears under a running lap. After the lap
  ends it stays shown until you leave the tab, so its last lines (power off confirmed or not) can be
  read; then it disappears. Starting a lap needs developer mode, and so does answering its questions:
  outside developer mode the lap's terminal takes no typing, and Ctrl-C in it does what STOP LAP does.
- **A remote session is view only, in every mode (D-497).** Over SSH, tmux, screen or mosh, or
  while a screen-sharing server runs on the Pi even with no viewer (D-496), the banner shows
  VIEW ONLY, REMOTE (D-497) and every admin or developer action that moves a train or changes state
  is refused with a D-497 message. Every stop stays (D-495). View only lasts until KITT LINK closes.
  See permission-modes.md N14 and 4.2.
- **Not built yet:** the developer switches (right of way, interlocks and the rest), the confirm
  screen and throttle debug moving here. Throttle debug still opens from admin mode.

**Throttle debug opens only from admin mode (2026-12-11).** Double-clicking a loco while admin mode
is on opens the Throttle window with proof of admin mode (a random token in its environment, checked
against a 0600 file in `$XDG_RUNTIME_DIR`; no password is passed). Its DEBUG mode then needs only
typed CONFIRM. Leaving admin mode, or the idle re-lock, ends throttle debug within 2 s: the locos
driven there are stopped and the window drops to full control. Opened outside admin mode, DEBUG is
greyed. Full control still asks for the Pi login password. Details: `docs/throttle-design.md`,
"Throttle debug and admin mode".

### Test & routes tab

A developer tab (see "Developer mode"; an admin tab until 2026-12-12); it used to be called the Debug tab.

**Routes (left).** Every `ROUTE` and `AUTOMATION` in the flashed sketch, under its descriptive name
from `kitt/routes/routes.toml` (Pi only, see `docs/routes.md`). For each one:

- what it does, read from the sketch (turnouts, blocks, sensors, the loco it sends out);
- when the Pi last started it (`</ START n>` seen on the CSB1 link, and what the CSB1 answered),
  and for route 101 the newest supervised lap from its log. KITT LINK reloads its own log at
  start-up, so this survives a restart;
- whether it can be started from here: **supervised lap** (101), **needs debug mode** (the
  Throttle window, Pi password) or **blocked**, with the reason. Routes that set turnouts are
  blocked until each turnout's IR foul check exists.

The **LAST ROUTE RUN** line shows the newest one. **★ pins** across the top give quick access:
click one to select that route. Select a route and press **Pin** or **Unpin** to change them. The
pins are kept in `services/data/link_debug.json`; until someone changes them, the routes marked
`pinned = true` in `routes.toml` are shown (101 and 1). KITT LINK only sees routes the Pi starts.
A route started inside the CSB1 by another EX-RAIL task never crosses the serial link.

**Supervised test lap (top right).** In developer mode, **▶ Run supervised test lap** (or **Run this
route** on route 101) starts exactly the terminal command from `docs/lap-test.md`, with the loco
picked in the **Loco** selector next to it (the D-297 allowlist: 6313, 645, 3176 and 688, not the whole roster;
it shows 6313 when the tab opens).
Both buttons use the loco the selector shows, and neither changes it: pick 645 and **Run this route**
runs 645, exactly like the Start button. Only the person changes the selector; refreshes and roster
reloads keep the choice. With no loco chosen the lap is not started.

```bash
python3 -m services.pi_services.lap_scheduler supervised --port /dev/ttyUSB0 --loco 6313
```

For any loco other than 6313 the lap reserves block 1 itself and does not set the turnouts: see
"Running the lap with another loco" in `docs/lap-test.md`.

It runs in a terminal on the tab, so the lap's own checks all stay: the test-track checklist, the
Mute question, `ON`, `GO`, the CSB1's replies line by line, and the stop sequence with power off
confirmed. In developer mode, type into the terminal as you would in any terminal (Ctrl-C works there
too); each key counts as activity. If developer mode turns off during the lap, the terminal stops taking
typing (so nobody else can answer `ON` or `GO`), and Ctrl-C there stops the lap like STOP LAP. The lap
is its own program and owns the CSB1 port; KITT LINK never writes to the CSB1.

- **■ STOP LAP** sends the lap Ctrl-C (SIGINT), whether it was started here or from another
  terminal. The lap then kills its tasks, e-stops, turns track power off and says whether the CSB1
  confirmed it. Only processes whose command line is `lap_scheduler supervised` are signalled. If
  one can't be signalled (another user's lap), the tab says **COULD NOT STOP** and which process.
- The start button is off while a lap is already running, while another program (DecoderPro, a
  throttle, anything else) holds the CSB1 port, and in `--demo` or `--replay`.
- Closing KITT LINK while a lap runs on the tab asks first. "Stop the lap and close" sends it
  Ctrl-C, then keeps the window open on the lap's last lines (power off confirmed or not). Close it
  again once you've read them. If the lap hasn't ended after 30 s, KITT LINK closes anyway, and the
  lap receives SIGHUP when its terminal goes, which runs the same stop sequence.
- If KITT LINK is told to quit (SIGTERM, SIGHUP, Ctrl-C in the terminal it was started from), it
  stops the lap first and quits when the lap has ended (at most 30 s). A second signal quits at once.
- The lap keeps its log and the MUTE setting in KITT LINK's `--data-dir` (by default
  `services/data`, the same files as from a terminal).
- The lap runs in a terminal on the tab (the Vte widget, `gir1.2-vte-2.91`, installed on the Pi
  2026-12-11), dark (Darcula text on a dark background) in JetBrains Mono when installed. Before a lap starts it says where the lap
  will appear; nothing runs in it until you press the button. If the widget is ever missing, the
  button opens the lap in an `lxterminal` window instead, with the same behaviour, and that window
  stays open after the lap ends so its last lines can be read. To check which one KITT LINK will
  use: `python3 -c "import gi; gi.require_version('Vte','2.91'); from gi.repository import Vte"`
  (no error: the terminal on the tab).

**Live readout (bottom right).** The CSB1 link, the Mega link and every sensor, updating as on the
Monitor and Sensors tabs.

### Alarms tab

For everyone. The alarms and stops are worked out once a second on every tab
(`services/pi_services/link_panels.py`), so the count along the top is always current. Which alarms there
are, their severity and what to do: [kitt-link-alarms.md](kitt-link-alarms.md).

**Along the top, on every tab:** the alarm button beside MUTE. A click opens the Alarms tab.

| Text | Means |
|---|---|
| ⚠ 2 ALARMS, red | not acknowledged, at least one critical |
| ⚠ 2 ALARMS, amber | not acknowledged, warnings only |
| 2 active, acknowledged (amber) | still active; somebody has seen them |
| alarms: checking (grey) | the first 10 s: some sources have not reported yet |
| no alarms seen (grey, never green) | KITT LINK sees none. It does not mean that the layout is safe |
| alarms: NOT KNOWN (amber) | KITT LINK could not work the list out. The last known alarms and stops stay on the screen, marked as not known now |

Today at least one occupancy warning is always active, because no detector's CLEAR is trusted yet.

**The stop panel** shows each stop with its place, the first step, since when, and the calls. Seen today:
a track overload, a HALT, a stop that was not confirmed, and a takeover by the drive guardian. Stop buttons,
hatches, lifts and the operator call have no source yet: "source not built". While something has stopped
the layout, a banner under the header says so on every tab (HALT keeps its own banner):

- **STOPPED** (red): the stop is known now.
- **STOP NOT CONFIRMED**, **LAST KNOWN STOP**, **STOP SEEN EARLIER**: not known now, or the report of it
  has ended and nobody has acknowledged it.
- **NOT KNOWN WHETHER STOPPED**: a board is silent while a supervised lap or drive runs (a simulation does
  not count).

**Acknowledge…** (the selected alarms, or all shown; an optional note) and **Acknowledge stops** record who
has seen them: the Pi user, in the alarm log first. Anyone at the Pi may do it; a remote session may not
(D-497). An active alarm stays on the list and a stop stays on the banner. Nothing on the layout is reset:
reset only at the machine. An alarm loses its acknowledgement when it is raised again, and when something new
joins it (one more unknown block, a new HALT reason). What changed while the question was open is not
acknowledged: KITT LINK says so.

**Files** (on the Pi, not in git):

- `services/data/alarms.jsonl`: one line each time an alarm is raised, cleared, happens or is acknowledged;
  kept 90 days. The format is in `link_alarms.py`. An alarm that comes and goes is logged at most once a
  minute. A damaged log, or one over 4 MB (then only its newest part is read), is an alarm itself.
- `services/data/alarms.lock`: held by the KITT LINK that keeps the alarm log. A second one shows its own list,
  writes and acknowledges nothing, and has an alarm that says so.
- `services/data/stop_status.json`: the stops, written by a later program. **Nothing writes it today.** It
  counts for 10 s; after that its stops are "last known". The format is in `link_stops.py`. Once a record was
  old or damaged, or held a stop, removing the file ends nothing: those alarms stay "ACTIVE, not known now"
  until a fresh record is written (one with `"stops": []` when nothing is stopped).

  ```json
  {"version": 1, "mono": 812.4, "boot": "...", "at": "2026-12-25T08:00:00Z", "writer": "...", "test": false,
   "stops": [{"id": "s-1", "reason": "hand-beam", "place": "Wall lift", "since": "2026-12-25T08:00:00Z"}],
   "calls": [{"stop": "s-1", "way": "message", "to": "operator on duty", "at": "...", "result": "sent"}]}
  ```

  `mono` is `time.monotonic()` and `boot` the Linux boot id. The writer must never use a stop id twice. Only
  the listed values of `way`, `to` and `result` are shown; anything else reads "not known", so no name or
  address can appear.
- `services/data/stop_ack.json`: which stops were acknowledged (`at`, `by`, the stop's own start `since`, and
  the `reason` and `place` that were on the screen). Only the later message program may read it, to end its
  reminders. No control program may: it is not a reset. An acknowledgement counts only for the stop as it was
  shown: if the record gives the same id another start, reason or place, the stop is not acknowledged.

None of them is read or written in `--demo`, `--replay` or a `--snapshot`. The table's times are UTC (with a Z);
the details give Vancouver's too.

### Run mode tab

For everyone, and nothing on it can be pressed.

- **Mode.** Commissioning, with a person at every run, is the only mode. Normal mode is shown as LOCKED:
  this version of KITT LINK has no way to unlock it, also when every test has passed.
- **Acceptance tests.** The list is `kitt/acceptance.toml`. It is **proposed, not decided**. A pass is an
  owner's record: it is changed by a reviewed pull request, never on the screen, and it counts only with
  `state = "passed"`, a date that is not after today, and where the record is. A damaged file, an id listed
  twice or a missing test shows as "not known".
- **Emergency stop buttons.** Ten buttons on six circuits, "source not built" today. A later program writes
  `services/data/estop_status.json` (on the Pi, not in git), which counts for 5 s:

  ```json
  {"version": 1, "mono": 812.4, "boot": "...", "at": "2026-12-25T08:00:00Z", "writer": "...",
   "circuits": {"A": "closed", "B": "open", "H1": "closed", "H2": "closed", "T": "closed", "M": "closed"}}
  ```

  A circuit is the wire loop through its own buttons: "closed" is ready; "open" is a button pressed, or a
  broken wire. Everything else is "not known", never "ready". It must be the button loops, not a relay that
  also drops for another reason. The buttons work by wire, without KITT LINK.

### MUTE button

Along the top of every tab. One press mutes the sound of every loco with a checked mute function,
and the next press brings it back. Nothing else changes: route, speed, direction, lights, turnouts
and EX-RAIL tasks carry on.

- **Which locos:** those with `mute = <function>` in `kitt/locos/roster.toml`, set only once it has
  been read from the decoder or its DecoderPro roster entry (6313: F8), and only where a program sends it.
  Today that's the supervised lap, for 6313 only. Beside the button KITT LINK names every other
  loco: **not reached yet** (its mute function is checked, but nothing sends it yet) or
  **skipped** (no checked mute function, including any loco the CSB1 reports that isn't in the
  roster). F8 is never assumed. If the roster's function for 6313 differs from the F8 the lap
  sends, that's shown as a problem.
- **In a narrow window** only the details beside the button are cut (which loco, and where the setting went;
  the tooltip has them in full). "Sound on" or "SOUND MUTED" stays whole, and a warning goes on to a new line.
- **Remembered** in `services/data/mute_state.json` across restarts of KITT LINK, the lap and the CSB1.
- **How it reaches the train:** KITT LINK never writes to the CSB1. While a supervised lap runs,
  the button asks that lap (a datagram to its control socket), and the lap sends `<F 6313 8 1>` or
  `<F 6313 8 0>` through its own allowlist. With no lap running, the setting is only saved: the
  next lap's Mute question starts with it and sends it right after power-on. The line beside the
  button says which of these happened, and its tooltip shows the last mute command seen on the link.
- When the lap applies a press: before power-on, it replaces the Mute answer sent at power-on. After
  that, it's sent once the lap has visibly started, never between `GO` and the start evidence,
  because the CSB1 answers an F8 change with the same kind of line (`<l 6313 …>`) that shows the lap
  started. A press made before the lap's Mute question is answered is replaced by the typed answer.
  Presses are ignored once the stop sequence has begun.
- Not covered yet: when the Throttle window (or later the dispatch service) owns the port, it
  should apply the same saved setting. That comes with those programs.

### Firmware check

The Stable and Dev KITT LINK icons share the one Mega and the one CSB1, so a board flashed for one
may not be what the other expects. KITT LINK checks the firmware from lines it already sees (owner,
2026-12-11). **It never sends anything to ask**: a board that has not said what it runs is "not known
yet", never guessed. `services/pi_services/link_firmware.py` does the check.

| Check | What KITT LINK compares | Expected |
|---|---|---|
| **Mega firmware** | the Mega's `READY <firmware> <version> ...` line, printed when it starts or resets (kitt_mega also answers mega_feed's `?`, sent 3 s after mega_feed opens the port if no READY came; not sent with `--no-lamp`). After the port is opened or closed, or the link goes down, an earlier READY no longer counts. A READY reloaded from the log is shown as what the Mega last said, never as confirmed | `kitt_mega 2` (`MEGA_FIRMWARE`, `MEGA_VERSION`), as in firmware/arduino/kitt_mega's READY line (version 2: the Pi temperature bar) |
| **CSB1 firmware** | the CSB1's `<iDCC-EX ...>` line, printed when it starts or when the program that owns its port sends `<s>`. It names the DCC-EX build, not the EX-RAIL sketch | `DCC-EX V-5.6.6 / ESP32 / EXCSB1 G-master-202609231425Z` (`CSB1_BUILD`), the build in [lap-test.md](lap-test.md) "Flashed build" |
| **CSB1 sketch (routes)** | the CSB1's `<jA ...>` route list, its reply when a program sends `<JA>`. A list seen before the CSB1's last restart no longer counts | the ROUTE and AUTOMATION ids in the flashed sketch file `kitt/ex-csb1/myAutomation.ino` (today 1 2 3 101 10 20 30) |

Where it shows:
- **Sensors tab, Board links** (and the Monitor tab's SENSORS list): one row per check. Green OK when it
  matches; amber when it differs, or when the Mega has not said in time (below); grey "not known yet"
  otherwise. Select a row for the full sentence: what the board said, what was expected, and what it means.
  KITT LINK usually opens while mega_feed already runs, after the Mega said READY, and its log rarely
  still holds that line: the row then says "not known yet: KITT LINK started after the Mega", in grey.
- **System tab:** the CSB1 and Mega boxes list the checks in their facts, and turn amber (not red)
  when a check differs.
- **Top bar,** in amber, only when something needs attention: a different Mega sketch or version; a
  Mega that has not said which firmware it runs 10 s after a READY became due, while its link is alive
  (sending lines); or a CSB1 build or route list that differs. A READY is due only after something
  KITT LINK sees live that makes the Mega speak: mega_feed asking `?` (the old `mega_io` and
  `rfid_reader_mega` sketches don't answer it, so they show here), or mega_feed resetting a silent Mega
  with DTR. A port opening alone makes none due, so with `mega_feed --no-lamp` (which never asks) the
  row stays grey "not known yet". While the Mega link is closed, down or silent, the Mega link row
  shows that and the firmware check stays quiet; a normal mega_feed stop leaves "last said …" in grey.
  A CSB1 that has not been seen saying its build is not shown there: KITT LINK cannot ask it.

What it means: the readings from that board may be wrong or missing (a different sketch may use
other pins or other line formats). It is not an alarm, and it changes nothing on the boards.

Keep the expectations in step: after flashing the Mega with a new READY line, change `MEGA_FIRMWARE` /
`MEGA_VERSION`; after reflashing the CSB1 with a new DCC-EX build, record its `<iDCC-EX ...>` line in
lap-test.md "Flashed build" and change `CSB1_BUILD` (a test checks the two agree). The routes come from
the sketch file itself. A reflash that only changes a route's contents (a lap time, say) does not
change the route list, so the check cannot see it.

### Where the Schedule and Statistics figures come from

`link_schedule.py` and `link_stats.py` only read files and `/proc`; they never import the lap
scheduler or the dispatcher. Every figure says where it came from, and nothing is estimated unless
it says so.

- **Timed lap:** the running `lap_scheduler serve` command line (`--times`, `--live`,
  `--state-file`), else the default times; the last run from `services/data/lap_scheduler_state.json`.
- **Supervised laps:** `services/data/supervised_laps.log`.
- **Beers and leaderboards:** three sources added up per person by `kitt_users.py`, on the
  Statistics tab and the Users & totals tab alike:
  - KITT LINK orders in the order database `services/data/orders.db`: each counts its
    `metadata.beers`; a cancelled order counts only the beers it delivered before it was cancelled
    (`metadata.delivered_beers`, written by the beer queue);
  - the web app's beers, from its leaderboards `webapp/backend/data/leaderboard_all_time.json` and
    (this week) `leaderboard_weekly.json`. The web app's `/order` does not store how many beers were
    ordered, so its orders in `orders.db` add no beers (that would count each one as 1); they are
    counted as web app orders only, and their beers come from the leaderboards, never twice;
  - the admin corrections in `services/data/kitt_adjustments.jsonl`.

  "This week" starts on Monday at 00:00 local time for orders and corrections; the web app's weekly
  board is taken as the web app keeps it. Deleted users are left off the leaderboards but their beers
  stay in the total.
- **People categories** (the owner, 2026-12-12): each saved user is **our organization**
  (`member`), a **guest**, a **special guest (client)** (`special_guest`), or **not set**. The
  category is an added field (`category`) on each user in `services/data/kitt_users.json`; older
  KITT LINK versions ignore it and keep it when they save. A user saved without one (by an older
  version, while ordering, or from the terminal) is "not set" until an admin picks one; a name only
  on web app orders counts as "not set". The Statistics tab's **Leaderboards show** picker limits
  both leaderboards to one category (the tiles always count everyone), and a line beside it adds up
  each category: people, beers all time and this week.
- **Deliveries, volume and distance:** `services/data/deliveries.jsonl`, one JSON object per
  completed delivery. Nothing writes it yet; the delivery service will. Format:

  ```json
  {"ts": "2026-12-10T17:05:00", "train": "6313", "beers": 2, "volume_ml": 710, "distance_m": 11.6, "for": "Alex"}
  ```

  `volume_ml` and `distance_m` are optional. A beer without a volume counts as 355 mL (a standard
  can), and the tile says so. Until the file exists, the volume is estimated from the leaderboard
  the same way, and the distance shows "not recorded yet".

- **Consumption totals and peaks** (the owner, 2026-12-12): a table under the **Show** picker, first
  the whole office, then each person (most beers first): their beers, the **busiest hour, day, month
  and year** (beers, and when: the earliest if several tie, with "+N tied"), and the beers this hour,
  today, this month and this year. Buckets go by the Pi's local calendar, so a change of UTC offset
  never splits one. Only beers with a real time are counted: KITT LINK orders, at the time they were
  placed (a cancelled one only its delivered beers). The web app's leaderboard beers (no times), its
  orders (a time but no number of beers) and admin corrections (they change totals, not when anyone
  drank) are never put in a bucket; the line under the table says how many were left out. A person's
  category is their category now; a deleted user counts for the office but gets no row. The **Show**
  picker limits the table to one category, with the left-out figures split the same way. The
  Console's `stats` adds the office's busiest hour, day, month and year.

`--data-dir` and `--webapp-data` point the two tabs at other folders (for example to try them with
sample files).

### Orders tab

For everyone (no admin mode needed). It holds the Order beer box (it used to be on the Statistics
tab, which now has a button that opens this tab), the fridge line, the big-order question and the
live beer queue. The queue's rules are in `services/pi_services/beer_orders.py`; the Console's
`order` command uses the same rules.

**Where to.** An order goes to one place. The buttons are the unloading places that are switched on; with
only one on, it is already picked. The places are listed in `kitt/beer_places.toml`. **None is built
today**, so the button reads "B · not built yet", and an order to it waits in the queue. An order from before
places existed shows "place not chosen".

**Places** lists every place with its switch. A switch says only whether people can choose the place: it
moves nothing. It can be changed in admin mode only, never in a remote session; it goes in the admin audit
first and is kept in `services/data/beer_places.json`. A place stays on when it is the last unloading or
loading place, when an open order goes there, or (a loading place) while an order is with a train. If the
switch file is damaged, the defaults are shown and nothing can be switched.

**Order clocks.** One per open order: the time on the layout since a beer train first started on it, and
under it that time at 1:87 (the seconds times 87). Before that, "--:--". After a restart of the computer the
time is "time not known". Nothing measures a distance yet, and it says so. **Cancel…** beside a clock is
offered only while no can is loaded, because how a can gets back to the fridge is not designed.

**Order beer**

1. Type a name. The box completes saved names (a name, or any word in it, that starts with what you
   typed).
2. Pick the number of beers (1 to 24 per order) and press **Order** (or Enter).
3. A saved name (any capitals) is ordered for at once. A name that is not saved shows "No saved name
   …", buttons with similar saved names ("Did you mean …?", from `difflib`), and **Add <name>…**.
4. **Add** opens a text box with the name as typed, so a last name can be added or the spelling
   fixed, and **Save and order**. The name is saved with the capitals as typed (spaces trimmed). If it
   matches a saved name when capitals are ignored, it is not added: the tab says "<name> is already
   saved as <Saved>. Assign the order to <Saved>?" **Yes** orders for the saved name; **No** goes back
   to the text box.

The order is recorded through the order service (`services/data/orders.db`) with `by` set to
`KITT LINK Orders tab (<Pi user>)`, then put at the back of the queue.

**Special guests first.** The queue shows who each order is for with their category, for example
"Pat Example (special guest, client)". An order for a special guest (a client) goes ahead of every
other open order automatically (shown in gold, noted "served before other orders"); it never goes
ahead of a started order: the one a beer train is on, or one waiting for a restock part-way through. Special guests' orders among themselves are first come,
first served. The category is saved with the queued order when it is placed (`category` in
`beer_queue.json`, and in the log line).

**Fridge rules.** Until the fridge sensors are set up and commissioned, the fridge line says
"fridge level unknown: fridge sensors not set up yet" and orders are accepted with no stock limit
(the order's note says "fridge level unknown"). Once the stock is known:

- beers free = beers in the fridge − beers still to deliver on open orders;
- if nothing is free, a new order may queue only **1** beer (a dialog offers "Order 1 beer");
- if some are free but fewer than asked, a dialog offers a **partial order**: what is free now and
  the rest when the fridge is restocked (or order only what is free);
- a partial restock delivers what it can; an order the fridge runs out on waits for a restock, and
  its beer train goes to the parking siding (PLACEHOLDER: not defined yet) and may be driven.

**Big-order question.** When the order being served needs more beer than the fridge holds and orders
are queued behind it that the stock could serve in full, a box asks whether to pause it after what
it has, serve the orders behind it (as many as the stock allows, in queue order) and then resume it.
Delivery never waits for the answer: until someone answers, orders are served first come, first
served. The box goes away once it no longer applies. The answer is logged.

**Live queue.** One row per open order, in the order they will be served: place, name, beers
ordered, delivered and outstanding, state, train and a note. States: queued, in progress,
dispensing, waiting for restock, partially delivered (paused for the big-order plan), cancel pending,
released mid-order (needs attention). Delivery is not built yet, so orders show "queued: delivery
not built yet". The newest delivered or cancelled orders are listed underneath.

- **Cancel…** (asks first) cancels at once, unless a beer is being dispensed for that order: then
  the order is "cancel pending", the dispense finishes, then it is cancelled and the beer train
  released. A cancelled order still counts the beers it delivered.
- **Beer trains:** the locos with train type beer on the roster (6313 and 3176). An order is served
  by one that nobody is driving; if one is driven by a person the other fills the order; if both
  are, the order waits. One order is served at a time (one fridge, one elevator).
- **Released mid-order:** throttle debug may take a beer train off its order (the Throttle window's
  **Release train from its order**, with a warning and typed CONFIRM; see `docs/throttle-design.md`). The order then shows in red, "check for beer on the train / in the elevator". In
  admin mode, **Put back in queue…** returns it to its place once the train and the elevator were
  checked (an admin change: it goes in the admin audit and counts as admin activity); or cancel it.
  An order that was being cancelled (cancel pending) when its train was released is cancelled
  instead, never put back; RECENTLY FINISHED shows its check-the-train warning in red.

Files (on the Pi, not in git): `services/data/beer_queue.json` (the queue, the fridge state and the
big-order answer, keyed by order id, written whole or not at all) and
`services/data/beer_queue_log.jsonl` (one line per change: when, who, the order, before and after;
a change whose line cannot be written is undone). Each order's status is also kept in `orders.db`
(requested, in_progress, delivered, cancelled, with `delivered_beers`). Orders placed before the queue
existed, and web app orders, are not in the queue.

### Users & totals tab

An admin tab. **Add user…** at the top saves a new name (a dialog; capitals kept as typed; a name
already saved in other capitals is refused with its saved spelling; logged). The left side lists every
user with this week's beers, all-time beers, beers on KITT LINK orders and on the web app's
leaderboard, and corrections. Selecting a user shows only **Edit <name>**; the controls below appear
after it is clicked, and hide again when another name is selected or **Done** is clicked:

- **Rename** them. Orders under the old name still count for them.
- **Delete** them (asks first). They leave the name box and the leaderboards; their orders are kept
  and still count in the grand total. Adding the same name again brings them back.
- **Record a correction**: a number of beers (+ or -) and a reason, which is required. It is stored
  as a correction; orders are never rewritten.
- **Set category**: our organization, guest, or special guest (client). A special guest's beer
  orders are served before everyone else's. A user who stops being a member loses their
  organization email (the audit line keeps what it was).
- **Organization email**: members only; empty removes it. Kept only in `kitt_users.json` on the Pi.

**Add user…** asks for the category too. The **Show** picker above the table limits it to one
category; the line under the totals adds up each category. Only admin mode sets a category (it
sets queue priority); there is no terminal command for it.

A name that only appears on web app orders is listed but cannot be edited here.

The right side lists the backups (newest first) with **Backup now** (an extra backup,
`backups/manual-<time>/`) and **Restore selected…**, which asks first, saves the current state as a
pre-restore backup, then restores. Below that are the newest admin changes from the audit log.

### cirKITT Designer tab (developer mode)

A developer-mode tab (row X10 of `docs/permission-modes.md`; design in `docs/cirkitt-designer.md`).
The tab appears only in developer mode (`dev` in the Console; D-217, owner, 2026-12-19). KITT LINK
builds its page the first time developer mode is on; the page is not built until then.
Save draft, Export patch and Build Export need developer mode, are refused in a remote session
(D-497, view only), and are checked again after their file dialog closes. When developer mode ends the tab is hidden; the page stays built, so an unsaved draft is kept. The
`--cirkitt-preview` flag that gated the tab before is still accepted but ignored. The
tab reads `hardware/wiring/kitt-system.toml`, the wiring files it includes, `hardware/parts/` and the
device inventory. It never writes them: edits go to a draft on the Pi (Edit draft, below). Export
patch writes only outside every git working tree (it offers `~/cirkitt-patches/`); Build's Export
writes its lists into the folder you choose. It opens no port and sends nothing.

```bash
python3 -m services.pi_services.link_monitor --gui      # then dev on the Console tab, then the cirKITT Designer tab
```

- **Design** draws every placed part with its wired pins, and every wire in its insulation colour
  (grey when not recorded), wider for heavier gauges, dashed while a placeholder or planned. Mouse wheel
  zooms, drag pans, **Fit drawing** resets; click a part or a wire for its details. The wire
  schedule underneath selects the same wire. A **PLANNED** value comes from the recorded design: it is
  not installed and not measured, its source is in the wire's details, and "est." marks a length to
  measure before cutting.
- **Design → Devices & pins** shows the device inventory (`hardware/wiring/inventory.toml`, see
  `docs/inventory.md`): every device with its stage (planned, acquired, installed, tested, confirmed
  working), date and evidence, the Mega pin map, and whether everything fits on one Mega. In the
  wiring drawing, each part the inventory knows carries a stage badge.
- **Simulate** lists the gauge and load checks (`cirkitt_checks`), the electrical rules check
  (`cirkitt_erc`) and the inventory cross-checks (`cirkitt_inventory`: a wire on a board pin must
  match the inventory's assignment; a detector commissioned in `occupancy.toml` must be confirmed
  working in the inventory), worst first. Advice only.
- **Build** shows the wire list, the cut list (wire to buy per gauge and colour, with 15% slack),
  the BOM and the netlist, all made from the wiring files. **Export files…** writes
  `wire-list.csv`, `cut-list.csv`, `labels.svg` (a Letter sheet of 3 x 10 labels, one per wire
  end), `bom.csv` and `netlist.txt` into a folder you choose. The same from a terminal:
  `python3 -m services.pi_services.cirkitt_build --out DIR`. While wires are placeholders or planned the lists
  say DRAFT: do not wire from them.
- **Edit draft** (Design → Wiring) edits the wiring as a draft: **Place part…** (from
  `hardware/parts/`), **Add wire…** (from place and pin, to place and pin, net, colour, gauge, length
  in m, cm, ft or in, status, the system link it details), **Edit selected…**, **Delete selected**,
  **Undo** and **Redo**. Every change is checked against the whole model first; a refused change
  says why and changes nothing, and Simulate updates at once. The repository's wiring files are
  never written: **Save draft** keeps the draft on the Pi (`services/data/cirkitt/draft/`, not in
  git; Edit draft resumes it after a restart), **Export patch…** writes a `.patch` to apply in a
  worktree for a pull request, **Discard draft** deletes the saved draft.
- **Per-wire checks** run on every wire, live while editing (`cirkitt_wirechecks`): current against
  the gauge, voltage drop on each conductor (half a circuit's allowance each), terminal gauges a part
  can take (the EX-CSB1's 16-28 AWG), and a note when track power is not red/black. A wire with a
  WARN gets an amber halo in the drawing and a FAIL a red one; the wire schedule's **Checks** column
  and the Simulate list give the details. On a planned wire they read "OK if built as planned", "WARN as
  planned" or "FAIL as planned", never a bare OK.
- **Animate current** (Design → Wiring) solves the wiring as a DC circuit (`cirkitt_circuit`, the
  solver `cirkitt_mna`) and shows the current as yellow dots moving along each wire, faster for more
  current (log scale; the Speed slider scales it). **Colour** shades the wires by voltage (green
  positive, grey 0 V, red negative) or by current against the gauge (grey, amber, red; blue when the
  gauge is not recorded). The note beside it says what the solution assumed or left out (wires with
  no gauge taken as ideal, loads with no draw recorded). Advice only, not a measurement. The
  animation runs only while the tab is showing.
- **Simulate → Scope** is a virtual oscilloscope: pick up to two channels (a pin's voltage or a wire's
  current), a time window (0.5 to 20 ms), a **DCC signal** and **Run**. It steps the wiring in time with
  the solver, the DCC outputs carrying the signal (a run of "1" bits, idle packets, a speed or F0
  packet to loco 3 or 6313; NMRA S-9.1/S-9.2 timing; `cirkitt_dcc`). The first voltage channel is
  decoded back into packets, error byte checked, shown on the trace and listed. It shows 10 x 8
  divisions with each channel on its own 1-2-5 scale, a trigger on channel A, and readouts (per
  division, min, max, peak-to-peak, RMS, frequency). Advice only: a simulation of the recorded
  wiring, not a measurement; the notes say what it assumed.
- **LIVE** (read only) colours the wiring by what KITT LINK already hears: the CSB1 tap and usbmon,
  and the mega_feed lines (OCC, READY). Nothing is opened or sent. Each part and wire is green (OK),
  amber (stale), red (fault) or grey (no report yet, or not watched), with what was heard; a table
  lists them worst first. Each track output's current, as the CSB1 last reported it after power-on,
  is set beside the wiring's DC solution; where either is missing it says "not known". The CSB1
  reports that current once per power-on, so a reading is compared only while the track's power is ON,
  the CSB1 view is live, the track has no alert, and the reading came after this power-on; otherwise
  the row reads STALE or NOT KNOWN with the reading's age, never OK. The track wires and the track box
  follow the same rule: a current from before this power-on reads "current not known" there, not OK.
  If a refresh fails, every part and wire turns grey with the reason; if the wiring did not load,
  LIVE shows nothing and says why. It refreshes once a second, only while the cirKITT tab and LIVE
  are showing. Not a safety device.
- **Test** is passive commissioning: steps made from the device inventory (items installed or tested),
  the wiring and `occupancy.toml`. Nothing is sent to any board, no port is opened and no process is
  started (cirKITT is advice only, D-229). A detector's steps are watched in what KITT LINK already
  hears (CLEAR with nothing on the block; OCCUPIED after you put a loco on it, with no other detector
  changing; CLEAR again when you lift it off). They need DCC on the rails, so they wait for the power
  ban to lift. An RFID reader on a serial pin gets a tag step; a wire with its gauge and length gets
  a continuity step you type from a meter (refused while the wire is planned); anything else is a by-eye yes or no with a note.
  A watch step passes only on a report stamped on the monotonic clock at or after both Start and this
  power-on, with the command station CSB1's power proven ON for every output (a bare ON for all tracks,
  every other entry ON, never names or one letter alone, D-440), no CSB1 track alert, the CSB1 view
  live, a report standing 0.5 s, and a base moved past any CSB1 fault that ended after Start. It
  fails if any other detector changed after Start, and the first CLEAR step fails if its own detector
  was OCCUPIED at any time after Start. D-630 is an allow-list: a detector's watch steps are allowed
  only when exactly one district in the D-440 district map lists it with `station = "command"` (the
  command station CSB1). A booster district (A1, A2, whatever their names after D-589), PROG, a typo,
  an unrecorded district, a detector listed twice or a sensor on two blocks is refused, naming why,
  as KITT LINK does not see a booster's power or trips (D-440, D-441, D-589). The map is read from
  `[[districts]]` tables (`name`, `station`, `detectors`) in `kitt-system.toml` or `inventory.toml`;
  that shape is provisional until the D-440 data lands, and until then every detector step is refused.
  The table must sit in exactly one of the two files (a district in both lists its detectors twice,
  which refuses them), `station` must be exactly `command` (no other spelling, case or spacing), and
  `station` is not yet checked against the CSB1 device that feeds the district. A detector the panel
  does not model (no Mega detectors channel) is refused too. A detector watch step (not the TAG step) fails,
  naming the gap, if the Mega view was not live for the whole window: not live now (checked on every
  tick, with track power on or off), the link opened after Start or less than 1.5 s before it, when
  the link opened not known, a READY line after Start or less than 1.5 s before it (also one glued to
  a half line or after a garbage byte; the first reports after a restart can come after Start, so a
  state from before Start would read as a change), a READY line with no stamp, no stamped Mega line,
  or no Mega line for more than 1.5 s at any time from Start (kitt_mega reports every block once a
  second; 1.5 s is one report period plus margin; a silence of exactly 1.5 s, or a link open or READY
  exactly 1.5 s before Start, counts as live). A step passes only on lines KITT LINK has already read:
  a step that waits for a change needs lines read SETTLE_S (0.5 s) past the change, and a
  `:clear` step needs lines read to at least SETTLE_S after Start and a CLEAR report at least SETTLE_S old.
  The settle period is not checked to be live: a PASS vouches for the detector up to the last line
  read, which can be up to about 1 s before the PASS if the Mega stops or restarts, or lines are lost, just after that line. A change in that time is not
  seen, the same as a change after the PASS. After KITT LINK starts, the reloaded history has no monotonic stamps, so every
  detector step fails (open time not known, READY with no stamp) until mega-feed reopens the port;
  after mega-feed resets a silent Mega the link stays LINK DOWN and every detector step fails too.
  To recover, restart mega-feed after KITT LINK has started, wait for its READY and the first OCC
  reports (at least 1.5 s after READY), then occupy and clear each block whose detector the step reads
  or watches, then press Start: an OCC reading reloaded from the log has no
  change time until its detector changes state once, and until then the step fails ("when it changed is
  not known").
  Not detected: lost tap datagrams (no sequence number; a loss shorter than 1.5 s with no link event
  or READY is not seen, nor is a Mega restart whose READY line is lost and whose silence is 1.5 s or
  less), a silence over 1.5 s that ended less than 1.5 s before Start (only a link open or a
  READY line in that time fails), an rfid line with `OCC ` that does not parse (dropped, but it still
  counts as a heard Mega line, so a blip reported on it is lost), and a program that opens and closes the
  Mega port between two holder scans (which can also garble Mega lines by splitting the bytes with mega_feed).
  A reading from before Start never passes. A reload clears every result. Times are shown
  in UTC. **Mark item tested** needs every step passed; **Owner confirms working...** needs the owner's
  name and the owner's own evidence, never a reading alone (and commissions a Mega detector in the
  same change, only after its three watch steps passed under this power-on; RFID readers and
  detectors not modelled yet (R5) are refused, as `[[rfid_readers]]` is not written yet). Mark tested,
  Confirm, Save and Export need developer mode and are refused in a remote view-only session (D-497);
  each stage change writes a strict line to the admin audit (`cirkitt_stage_change`, under the
  session's user) first, or nothing changes. Stage changes stay in a test draft and are exported as a
  patch outside every git working tree; the repository files are never written.
- **Reload files** re-reads the files after an edit.

### Roster tab

An admin tab. It is the same roster view as the read-only **Roster window** (see "Locomotives, and
the path ahead"), with edit controls added; everything the window shows is shown here too.

- **Table:** one row per loco in `kitt/locos/roster.toml`: picture, ID, name, model, road, TYPE
  and priority. There is no history column. Types are shown in capitals: the beer type is
  **PRECIOUS CARGO** (its key in the files stays `beer`), then **FREIGHT**, **PASSENGER** and
  **NO TYPE**. Priority is shown as `1 (highest)`, `2`, `3 (lowest)`, with the key
  "Priority: 1 is highest". A beer train with no priority of its own shows its rank off a delivery first,
  then on one: `2 (1 on a delivery)` (owner, 2026-12-12: off a delivery it ranks as freight). A `*` marks a type or a priority changed in admin mode.
- **Side panel:** click a loco to see its picture (with a note when the picture is not confirmed),
  marks, model, road, type, priority and where it comes from, owner, serial number, built, built
  as, later numbers, decoder and notes. The **source** of these facts (a web address) is shown only
  in admin mode, here, in the loco table's tooltip and on the info card.
- **Write-ups:** the road, model, owner and built-as entries are links. Each opens a short
  paragraph under the history: what that railway, leasing fleet or locomotive type is, what trains
  it typically pulled and where it ran. They come from `kitt/locos/writeups.toml`. All of them are
  drafts for now, shown with the marker **Draft: for review** and the facts still to check; the
  owner marks one `status = "reviewed"` once checked. A value with no write-up (for example BN 7124)
  is plain text.
- **Edit controls (admin mode):** **TYPE** with **Change type**; **Own priority** with **Set
  priority** (`none: follow its type`, or 1 to 3); and **Priority of each type** with **Save type
  priorities**. Each change is checked again for admin mode, kept in
  `services/data/roster_overrides.json` and logged (see "Train types and right of way"). In a
  `--snapshot-admin` picture they are shown but cannot be used.

### Users, orders and backups

`kitt_users.py` keeps the one user registry and records beer orders; `kitt_backup.py` backs the data
up. Both only read and write files in `services/data` on the Pi; none of these files is in git.

- **Users:** `services/data/kitt_users.json`. If it does not exist, it starts from the web app's staff
  list (`webapp/backend/data/staff_roster.json`). Names are trimmed, extra spaces are removed, and
  capitals do not make a different name; a new name is saved with the capitals as typed. A rename
  keeps the old name with the time it changed, so older orders still count for the same person. A
  deleted user is hidden from the name box and the leaderboards; their orders are kept and still count
  in the grand total. The leaderboards list every saved user, those with 0 beers too.
- **Orders:** recorded through the order service (`services/data/orders.db`) with the person's saved
  name and `{"beers": n, "source": "KITT LINK", "by": ...}`. 1 to 24 beers. A name that is not saved
  is refused; add it first. KITT LINK's orders then go through the beer queue (see "Orders tab").
- **Corrections:** an admin change to a total is saved as a correction in
  `services/data/kitt_adjustments.jsonl` (amount, reason, who, when). Orders are never changed.
- **Audit log:** every admin change (adding a user on Users & totals, rename, delete, correction,
  bringing back a deleted name, restore) is added to `services/data/admin_audit.jsonl` with who, when, before and after.
- **Backups:** `services/data/backups/YYYY-MM-DD/`, at most one per day, kept 30 days. KITT LINK makes
  it by itself at start and then once a day while it runs, in the background; a failure is shown on
  the Users & totals tab and tried again an hour later, and never stops KITT LINK. **Backup now** adds
  `backups/manual-<time>/` (also kept 30 days). A restore first saves the current state as
  `backups/pre-restore-<time>/`. The audit log is never rolled back. No backup is made for a test
  snapshot (`--snapshot`).

From a terminal on the Pi:

```bash
python3 -m services.pi_services.kitt_users add "Name"     # also: list, suggest text
python3 -m services.pi_services.kitt_backup --now         # also: --list, --restore 2026-12-09
```

## How it works

```
lap_scheduler / supervised lap ──SerialTransport──▶ /dev/ttyUSB0 ──▶ EX-CSB1
          │ copy of each line (link_tap)
          ▼
 Unix datagram socket  ($XDG_RUNTIME_DIR/kitt-link.sock)
          │
          ▼
  link_monitor (read-only window)
```

- `services/pi_services/link_tap.py`: KITT's serial transports send a copy of each line as one small
  JSON datagram to a Unix socket. Each send is a single non-blocking call. Every error is swallowed,
  and if no monitor is listening the datagram is dropped. The tap is called only after each decision
  is made: a sent line after its bytes are written, a refused command after it was refused.
- `services/pi_services/dccex_serial.py`: `SerialTransport` and `SupervisedSerialTransport` take an
  optional `tap=`. With no tap they behave exactly as before. `lap_scheduler` passes a tap at both
  places it builds a transport.
- `services/pi_services/link_decode.py`: plain-English meanings for DCC-EX and RFID lines.
- `services/pi_services/link_layout.py`: what each block and turnout was last seen doing (below).
- `services/pi_services/link_plan.py`: recolours the layout's track-plan SVG from that state.
- `services/pi_services/link_planned.py`: the full layout view's drawing, from a layout folder marked
  planned. It gets no tapped line.
- `services/pi_services/link_monitor_gui.py`: the graphical window (GTK 3), `--gui`.
- `services/pi_services/link_usbmon.py`: read-only copy of the CSB1's USB traffic from the
  kernel's USB monitor, whoever has the port ([below](#seeing-the-csb1-whoever-has-the-port-usbmon)).
- `services/pi_services/link_monitor.py`: the window. It listens on the socket, never opens a serial
  port, never writes to a board and has no command that changes power or motion.

Only one program can hold a serial port at a time (KITT's transports `flock` it), so the monitor
never opens a port. A hub daemon that owned the ports would put new code between the stop commands
and the train. Instead, once you have run the one-time usbmon setup, the monitor reads a passive
kernel copy of the CSB1's USB traffic, which needs no change to any program that talks to it.

## What it shows

- **Header, "last seen"**: track power (from the CSB1's `<p...>` replies), loco 6313 state (from
  `<l 6313 ...>` broadcasts), the last RFID tag, when a CSB1 restart banner or an e-stop was last
  seen, with how long ago. These are what the board last *said*, not live truth.
  Track power and loco 6313 are shown while the CSB1 link is watched: by usbmon (below), whichever
  program has the port, or else while a tapped KITT program has the port open. Otherwise they read
  **NOT VISIBLE**, with the reason (for example *chromium has the port, not tapped*, or *no program
  has the port open*) and the old value dimmed as *was OFF 2 h ago*. A value from before watching
  began reads **NOT REPORTED YET** until the CSB1 says it again (it does on every power change and
  whenever a program asks for status).
- **Track diagram** (top-left quarter): see [Track diagram](#track-diagram).
- **Two panes** (bottom half): every tapped line with a millisecond timestamp and its meaning.
  - cyan `→` Pi to board, green `←` board to Pi
  - red `✖` a command the transport refused (nothing was written)
  - yellow `◆` port opened, `◇` port closed, `⚠` link down
  - purple: bytes the RFID reader sent the Mega, as forwarded by the Mega (`BYTES: 02 30 ...`)
  - dim: noise such as `<* ... *>` diagnostics and sensor-list replies

  New lines are added at the bottom; the pane is never cleared and redrawn, so it does not jump.
  While you are at the newest line it follows new lines. Scroll up to read back and it stays where
  you are, with *↓ N newer line(s) below* in the corner; scroll back to the bottom to follow again.
  Long lines wrap, indented under the line text.
- **Who holds each port**, under each pane title. Found by reading the `/proc/<pid>/fd` symlinks; the
  device itself is never opened. If DecoderPro (java) holds the port the pane says *traffic not visible*.
  A holder that is not sending tap events is shown as *not tapped, traffic not visible*.
- **Keys**: `p` pause (the panes freeze, the header keeps updating), `f` filter (all → no noise →
  important only), `q` quit. There are no other keys.

Decoded lines include `<p0>`/`<p1 MAIN>` (power), `<0>`/`<1 MAIN>` (power commands),
`<l cab reg speed functions>` (loco state), `<!>` (emergency stop), `</ KILL ALL>`, `</ START n>`,
`</ FREE n>`, `<F loco f s>`, `<H id s>`, `<iDCC-EX ...>` (CSB1 started or restarted), `<X>` (error),
`<* ... *>` (diagnostics), sensor lines, and the Mega's `TAG`, `READY` and `ERR` lines.

### RFID pane: Pi ↔ Mega ↔ reader

The Pi only sees the Mega's USB port, so the right pane can show:

- **Pi → Mega**: the track-power lamp's letters during a supervised lap (each change once; the
  once-a-second repeats are sent but not shown), `?` if the Mega's start-up line was missed, plus port
  open/close. Nothing else is ever sent to the Mega.
- **Mega → Pi**: `READY`, `TAG <id>`, `ERR <reason>`, `OCC` and the lamp's `OK <colour>` /
  `WATCHDOG flash` lines from `firmware/arduino/kitt_mega` (see its README).
- **Reader → Mega**: only what the Mega forwards. The reader talks to the Mega on its own serial
  line (Serial1/Serial2), which the Pi cannot see. A Mega sketch that prints each burst of reader
  bytes as `BYTES: 02 30 41 ... 03` (the format of `rfid_raw_dump.ino`) has them shown in purple
  and decoded: *reader → Mega: tag frame 0A1B2C3D4E, checksum ok* (or *checksum BAD*, or *no
  complete tag frame*). The reader never receives anything from the Mega.

Nothing reaches the pane unless `mega_feed` holds the Mega's port ([below](#rfid-reader-mega)),
and the reader bytes also need the Mega sketch to forward them. The empty pane says so.

## Track diagram

The top half draws the layout from a layout folder, by default `kitt/layouts/oval-4x8/`
(`--layout DIR` to pick another, `--no-layout` to hide it):

- `map.toml`: the dispatch map. Block names, EX-RAIL block IDs and each block's
  `occupancy_sensor` come from here, so the dispatcher and the diagram always agree.
- `track-plan.svg` (named by `plan` in `diagram.toml`): the drawing the graphical window shows.
  Each piece of track carries `data-block`; each turnout leg also carries `data-turnout` and
  `data-leg` (`closed` or `thrown`); labels carry `data-label` or `data-turnout-label`. The
  attributes do not change how the drawing looks anywhere else.
- `diagram.toml`: the plan's file name, the turnout IDs, the RFID settings, and text drawings
  (`[[views]]`) for the terminal window, each with a mask of the same shape saying which block,
  turnout leg, label or insulated gap each character is. Blocks that meet at a gap (`|` in the
  mask) are neighbours.

What it shows, from what the boards said (never from what the Pi sent):

| Seen | Graphical window | Terminal window |
|---|---|---|
| `<Q n>` from the CSB1, `n` = a block's `occupancy_sensor` | block **occupied**: thick solid Flow blue `#0000DD`, name in that blue | heavy red line (`━`) |
| `<q n>` | block **free**: washed blue `#C4C4F4` | normal line |
| no reply since start or since a CSB1 restart | **unknown**: faded, with amber hatching from the occupancy engine | dim dashed line (`┄`) |
| block has no `occupancy_sensor` in `map.toml` | **no detector**: washed blue, listed as *no detector* | dim dashed line |
| a train's next block (see below) | **next block ahead**: mid blue `#7070EA` | not shown |
| turnout closed or thrown | the leg it is set for: as its block; the other leg thin, dashed grey; name in plain text | other leg dim |
| insulated gap between blocks | short black bar across the track | `|` |
| `TAG <hex>` from the reader | train name beside the reader block's label | name in the block list |
| (computed) | each **signal lamp** red, yellow or green | not shown |

**Colours (owner, 2026-12-11).** Every block is one washed-out Flow Engineering blue; colour is kept
for meaning. An occupied block is solid Flow blue (`#0000DD`, from flowengineering.ca); the block a
train will enter next is mid blue. The next block is shown only when nothing is guessed
(`link_locos.next_block`): the train was placed by its RFID tag, the block it came from is known (so
its direction of travel is), and the way in does not depend on a turnout that is unknown or only
assumed closed. On today's test track (no turnout servos, one detector) it therefore rarely shows.
KITT never guesses where a train is: a block it does not know about stays faded and hatched, never
drawn occupied. The picked-loco colours (magenta block, green clear path, amber dashed stop) are
unchanged.

The colour key opens from the Key button above the plan. In the quarter to the right, BLOCKS & TURNOUTS lists every block's
state and age, every turnout's state and where the reader is.

### Occupancy and the HALT banner (occupancy engine)

KITT LINK feeds the occupancy engine (`services/pi_services/occupancy.py`, through
`link_occupancy.py`) with the same tapped lines: detector reports, RFID tags, the locos' speeds and
directions, and the turnouts as reported (a turnout shown *closed (assumed)* counts as UNKNOWN). Its
settings are in the layout folder's `occupancy.toml`: which blocks have a detector and whether each
is commissioned ([commissioning.md](commissioning.md)), the RFID readers and direction pairs,
reversing sections, the IR sensors (placeholders), the beer trains' parking siding (not defined yet)
and the bypass speed limit. CW and CCW are as seen on the track plan from above: CW runs west to east
along the north side.

The engine never guesses. A train that leaves a detected block is somewhere up to the next detector,
and every block it may be in is OCCUPIED; a turnout or direction that is not known counts both ways.
A block is CLEAR only when a detector whose CLEAR is believed says so, or when an admin checked it by
eye and no train can have reached it since. A detector's CLEAR is believed only when it is
commissioned, track power and its own district are proven live, and it is not a Mega detector
([commissioning.md](commissioning.md), "Commissioned is needed, and it is not enough"). KITT LINK has
no proof that a district is live today, so every detected block that is not OCCUPIED shows UNKNOWN.
On the plan:

| Mark | Meaning |
|---|---|
| `[S]` after the block's name | its state comes from a detector |
| `[L]`, block red and dashed | logic says a train may be there (its span), no detector shows it |
| `[S+L]` | a detector and logic agree |
| `[?]`, amber hatching | occupancy UNKNOWN: by hand only, with a warning; nothing automatic may use it |

Under the plan: "Occupancy unknown in N blocks" and the engine's other warnings (an unidentified
train, a detector that is not commissioned).

**HALT.** A detector reporting a train where no train can be (or where a train's route says no train
should be), a detector going clear under a train reported stopped (unless track power is proven off),
a direction pair reading a train going the other way, or a loco read in two places
latches a HALT: a red banner under the header on every tab, with the reason. The would-be action is
"stop every loco" (`<!>`); track power stays on. Only an admin clears it: in admin mode the banner
has an **Acknowledge halt** button (logged in the admin audit before the latch is cleared; if the
audit line cannot be written, the halt stays). The blocks behind it stay occupied
until their detectors read clear. Throttle debug may override a halt for the locos it drives, with
CONFIRM. Lines reloaded from the log when KITT LINK starts never halt.

**Checked by eye (admin mode).** At the bottom of the Monitor tab's BLOCKS & TURNOUTS panel, admin
mode shows a **Checked by eye…** button. It opens a dialog to record one thing you have just looked
at on the layout:

| Choice | What KITT does | Refused when |
|---|---|---|
| **This block is empty** (a block) | the block may be CLEAR (logic) from now on, until a train can have reached it or its detector reads occupied | a train KITT tracks may be in it, or its detector reads occupied |
| **This loco is in this block** (a loco, a block, CW / CCW / direction not known) | KITT tracks that loco in that block, heading that way (both ways if not known). An unidentified train tracked there (only one) is taken to be this loco | a commissioned detector in that block reads clear |
| **This unidentified train is not on the track** (`?1`, `?2` …) | KITT stops tracking it (a false detection, or a car lifted off) | a detector in a block it may be in still reads occupied; greyed when KITT tracks none |

The loco list is the roster plus any loco the CSB1 reported lately. A placed loco stays in its block
only while the CSB1 has reported it at speed 0: until then KITT counts it as possibly moving, and
every block it could reach stays occupied (the result line says so). A refusal keeps the dialog open
with the reason. Each choice is written to the admin audit log first
(`occupancy_block_confirmed_clear`, `occupancy_train_placed`, `occupancy_unidentified_train_removed`,
with who, the block, the loco and the direction); if that line cannot be written, nothing changes. If
admin mode re-locked while the dialog was open, nothing changes. A refusal, for either reason, is
logged as `admin_action_refused` with the reason. What you record is kept only until
KITT LINK closes (like everything the engine tracks, apart from the HALT latch): after a restart,
check again. Nothing here sends anything to a board.

The latch is kept in `services/data/occupancy_halt.json`, so restarting KITT LINK does not forget it,
and the newest report in `services/data/occupancy_report.json` for the Throttle window. Neither file
is written in `--demo`, `--replay` or a `--snapshot`.

### Locomotives, and the path ahead

Trains run both ways round the oval, so KITT LINK draws **no signal lamps** on its map (removed
2026-12-10 at the owner's request). An occupied block is drawn red and thick. The plan file
still marks where the real block-entrance lamps will stand (`data-signal`), for the README and the
block signal controller.

Beside the plan, **LOCOS** lists every loco the CSB1 has reported or been told about in the
last 30 minutes, with:
- its picture, from `kitt/locos/roster.toml`;
- its TYPE and priority (`PRECIOUS CARGO · 2 (1 on a delivery)`: a beer train ranks as freight off a
  delivery); point at the row to see its model and
  history (the source only in admin mode);
- speed and direction, from the CSB1's `<l …>` reports;
- the automated route driving it: a `</ START n>` of a route that sends that loco out, in the flashed
  sketch. It ends at `</ KILL ALL>`, an e-stop, power off, a CSB1 restart or the lap's length plus 20 s;
- who controls it: automation, manual with the program that last sent it `<t …>` (*another program (name)*
  when a program KITT does not tap has the port), or unknown;
- where it is.

**Where a loco is.** The block an RFID tag last labelled with it, using `tag` in the roster or
`[rfid.tags]` in `diagram.toml`. If it is the only active loco and exactly one block is occupied,
that block, marked *assumed*. Otherwise it is unknown.

**On the plan**, every active loco with a known block shows its **ID** on that block, in its
roster `colour` (magenta when picked). The picture is only in the table. Where the ID sits on each
block is `data-loco-anchor` in `track-plan.svg`.

**Click a loco** to see it on the plan:
- its block is outlined in magenta and its ID turns magenta;
- the clear blocks on its path ahead are green;
- the first block ahead that is not clear (occupied, or no detector) is dashed amber.

The path follows `connections` in `block_signals.toml` through the turnouts as they are set. It
stops at a turnout set against the train or in an unknown position. The direction of travel comes
from the block the loco was last seen in before. Until that is known, both ways are shown. The line
under the table says the same in words. **Double-click** a loco to control it (the Throttle
window). **Esc** clears the pick.

**Click a train on the plan** (its ID) for its **info card**, beside it over the plan: ID, name,
TYPE, priority, model, road, where it is and its speed, with the key "Priority: 1 is highest" (and,
in admin mode only, the source of its history). The click also picks the loco as above. **View
entire roster** on the card, or above the loco table, opens the **Roster window**: the same roster
view as the Roster tab (table, side panel, write-ups), for everyone and view only. Click elsewhere
on the plan, the card's **×**, or **Esc** to close the card.

`kitt/locos/roster.toml` lists KITT's four locos. For each it can give a name, a train type, a
model, a road, a picture (and a note on what the picture does not confirm), an RFID tag and the
prototype's history.

| Loco | Train | Model | Picture |
|---|---|---|---|
| EMDX 6313 | Kokanee beer train 1 | EMD SD40-2 | `sd40-2-emdx-6313.svg` (livery not confirmed) |
| CEFX 3176 | Kokanee beer train 2 | EMD SD40-2 | `sd40-2-cefx-3176.svg` |
| BC Rail 645 | freight | MLW M420W | `m420w-bcr-645.svg` |
| BC Rail 688 | freight | MLW M420B (cabless booster) | `m420b-bcr-688.svg` |

The pictures are original side-view drawings (not copies of photos), nose to the right. Replace one
by changing `picture`. 6313's drawing is the SD40-2 drawing of 3176 in an EMDX-style dark blue with
white "EMDX 6313" lettering; the owner has not confirmed the model's actual livery, and the Roster
says so under the picture (`picture_note`).

**Train types and right of way.** `type` is `beer`, `freight` or `passenger`; KITT LINK shows them
as PRECIOUS CARGO, FREIGHT and PASSENGER (NO TYPE for none). The type sets the loco's priority, by
default PRECIOUS CARGO 1 (highest), FREIGHT 2, PASSENGER 3 (lowest); a loco with no type comes last.
In admin mode the Roster tab can change:

- a loco's **type**;
- the **priority of each type** (1 to 3); setting a type back to its default removes the change;
- a loco's **own priority** (1 to 3), which wins over its type's; `none: follow its type` removes it.

Each change is kept on the Pi in `services/data/roster_overrides.json` (not in git; sections
`types`, `type_priority` and `loco_priority`, written whole and atomically), wins over
`roster.toml`, and is logged to `services/data/admin_audit.jsonl` with who, when, before and after.
If the audit line cannot be written, the change is undone. A priority change applies to the **next**
right-of-way decision: a meet already being resolved keeps its decision until both trains are
clear, and no turnout is thrown because of the change (`right_of_way.py`, `Plan.meets`). The Throttle
window takes each loco's priority from the roster with these changes and reads them again within
2 s of a change.

**History.** `[locos.history]` holds the marks, owner, serial number, build date, the number it was
built as, later numbers, notes, decoder and the source (the rrpicturearchives.net roster page for
each loco; for 6313 https://www.rrpicturearchives.net/locomotives/emdx-6313/45012).
`link_locos.history_lines()` gives it as text: in the roster views' side panel and as the loco
table's tooltip. The source is shown only in admin mode.

### Programming track

The plan draws the programming track: a 1 ft piece at the exact centre of the table, assumed to
run parallel to the straights. Under it, and in the list under BLOCKS, the monitor shows whether a
loco is on it, from what the CSB1 says to any program (with usbmon, whichever has the port):

| Seen | Shown |
|---|---|
| `<r 6313>`, the reply to an address read `<R>` (for example a DecoderPro read) | **6313 on it** (red, thick) |
| `<r -1>`: nothing answered the address read | empty |
| `<* TRACK B NORMAL (after ...) 41mA *>` after power-on, at least `min_ma` (10) | **loco on it** (red; the number is kept if it was read before) |
| the same, below `min_ma` | empty |
| nothing yet, or a CSB1 restart | unknown (faded, `?`) |

The current reading is a hint, not proof: anything that draws current on the PROG output counts,
and the CSB1 only prints it after a power-on alert. An address read is definite. Which output is
the programming track comes from `[prog] track` in `diagram.toml` (B) and follows the CSB1's track
manager replies (`<= B PROG>`). The monitor itself never sends anything.

#### Reading it automatically: prog_reader

Nobody has to type `R` into another program: `services/pi_services/prog_reader.py` asks the CSB1
(`<R>`), after a person at its terminal says YES, and only when that is possible and useful:

- once each time the CSB1 port becomes free (no program has it open: not DecoderPro, not a KITT lap, not anything else),
  including at start-up;
- again as soon as the port is free after the CSB1 reported current on the programming track at
  power-on (seen over usbmon while, say, DecoderPro had the port): something may be new on it.

It never reads on a timer: a decoder answers a read by pulsing its motor, so the loco would jolt
every time. A read holds the port for about a second when a decoder answers and up to 10 s when none
does, in exclusive mode, so another program that
opens the port in that time gets "port busy" (try again) instead of silently losing its replies. It
never reads while `lap_scheduler`, `supervised_lap`, the dispatcher or the orchestrator runs, and
after finding the port busy it waits 30 s. `<R>` is the only command it sends; it was added to
`ALLOWED_PATTERNS` on 2026-12-09 at the owner's request (exactly `<R>`; `<R cv ...>` stays refused).

```bash
python3 -m services.pi_services.prog_reader --port /dev/kitt/csb1-serial                     # dry run: opens nothing
python3 -m services.pi_services.prog_reader --arm-live --once --port /dev/kitt/csb1-serial   # one read, after YES
python3 -m services.pi_services.prog_reader --arm-live --port /dev/kitt/csb1-serial          # watches, asks before each read
```

Its reads appear in the CSB1 pane like any tapped command (`prog_reader`), and the plan shows the loco
number on the programming track.

It is never started armed with nobody there (audit of D-660):

- **No power, no read.** Each read opens the CSB1 port, which can reset the board, and makes the CSB1
  power the programming track. While the power ban stands (D-215 as amended by D-451) do not run it
  with `--arm-live`. After the ban, each power-on still needs the yes of the owner or the person at
  the hardware.
- **No autostart.** The login autostart entry `kitt-prog-reader.desktop` is gone from `deploy/`. If an
  earlier install left a copy, delete it: `rm ~/.config/autostart/kitt-prog-reader.desktop`. A copy
  that is still there can no longer arm the reader, and the reader names it each time it starts.
- **A person at its terminal.** `--arm-live` refuses, and opens nothing, unless its input and output
  are a terminal and the session is not remote (SSH, tmux, screen sharing; D-497). So it does not run
  from a login entry, a timer, a service, or with a redirected log.
- **YES for every read.** When a read is due it says why and waits for `YES` typed at that terminal
  (the dispatcher's rule, D-324). Anything else skips that read; it does not ask again until the port
  is next released or new current is seen. Do not answer YES just after a lap or drive that ended
  without power off confirmed. After the answer it checks the port again before it opens it.
  Keys typed before the question are thrown away just before it is asked, so a YES typed ahead (for
  example during the 10 s of a read with no answer) never answers a later question; if they cannot be
  thrown away, nothing is asked and nothing is read. After YES it says `reading now` and how long the
  read can take: do not type until it reports the result.
- **The terminal is checked for every read.** The terminal and remote-session checks made at start are
  made again before each question and after each answer. If screen sharing or another remote session
  has started since, it says why and does not read.
- **Stopping it.** Ctrl-C (or SIGTERM, or closing the terminal) at an open question ends the question
  as a no and the program stops. During a read, the read finishes (at most 10 s) and then it stops.
- **A named, checked port.** There is no default and a kernel name such as `/dev/ttyUSB0` is refused
  (D-545). `--port` must be a name under `/dev/kitt/` or `/dev/serial/by-id/`. Before every open that
  name must be a link to a `ttyUSB` device whose USB id is the CSB1's (CH340, `1a86:7523`). Both
  EX-CSB1 have that id and no serial number, so with two attached a by-id name is refused and only
  the `/dev/kitt` name is taken.
- **Unknown counts as held.** If any process cannot be inspected (one of root or of another account),
  or `/proc` cannot be read, the reader cannot tell who holds the port and does not read. On a stock
  Pi a normal user cannot inspect root's processes, so today an armed read refuses there; how the
  reader is to tell is an open decision.

Not done yet, because it needs the hardware: the udev rule that makes `/dev/kitt/csb1-serial` for the
command station's own USB socket (`deploy/udev/99-kitt-devices.rules` is still all comments), a check
that tells the command station from the booster, and a check of the board's own banner before `<R>`.
Until that rule exists on the Pi no `/dev/kitt` name exists, and with both EX-CSB1 attached the reader
refuses.

### Turnouts: assumed closed until the servos are fitted

`turnouts_reported = false` in `diagram.toml` (the setting now) means there are no turnout servos:
every turnout is shown **closed (assumed)**, marked `*` on the plan, and the CSB1's `<H id state>`
replies are ignored. That matters today: the sketch flashed on the CSB1 has its own turnouts 1 and
2 for a different track and reports them thrown, which says nothing about this oval.

Once the servos are fitted and the oval's sketch (with real `SERVO_TURNOUT` definitions using these
IDs) is on the CSB1, set `turnouts_reported = true`. Each turnout then starts as unknown (grey `?`)
and follows the CSB1's `<H id 0|1>` replies live, changing colour as it moves.

The train name then follows the occupancy: when a block next to a labelled, occupied block becomes
occupied, the name is copied to it, and when a block goes free its name goes. With one train that
tracks it round the layout. With two trains in neighbouring blocks it is ambiguous, so the name is
dropped rather than guessed. This is display only; the dispatcher does not use it.

The panel subtitle says whether the CSB1 port is open in a tapped program. When it is not, the
drawing is **last seen and may be stale**: between laps nobody holds the port and detector changes
are not seen.

### What to fill in when the hardware arrives

Nothing in the code changes. In the layout folder:

1. **Block detectors (e.g. BD20s).** Wire each detector to a CSB1 sensor input, define the sensor
   in the sketch (`SENSOR_` alias), and set that number as the block's `occupancy_sensor` in
   `map.toml`. The block lights up on the next `<Q n>` / `<q n>`. (This is also what the dispatcher
   needs before it allows a live move through the block.) A BD20 on an Arduino Mega reports instead
   through the rfid link (see *Mega block detector* below).
2. **RFID.** In `diagram.toml`, set `[rfid] block` to the block the reader sits in and list each
   tag under `[rfid.tags]` (`"0A1B2C3D4E" = "6313"`). An unlisted tag is shown by its number. The
   reader's lines reach the monitor while `mega_feed` runs (see *RFID reader (Mega)* below).
3. **Turnouts.** `[turnouts]` IDs must match the sketch. Then set `turnouts_reported = true`
   (above).

`--demo` uses made-up detectors (sensor 100 + block ID), puts the reader in the first block and
names tag `0A1B2C3D4E` as 6313, so the demo shows a train going round. The title says
*DEMO wiring*.

## Seeing the CSB1 whoever has the port (usbmon)

The monitor never opens the CSB1's serial port, and a program that opens it itself (DecoderPro while
programming, a browser, a terminal) bypasses KITT's tap. To see that
traffic anyway, the monitor reads the kernel's USB monitor: `services/pi_services/link_usbmon.py`
opens `/dev/usbmonN` (N = the CSB1 adapter's bus) **read-only**, keeps only the CH340 adapter's
(`1a86:7523`) bulk transfers, and splits them into `<...>` lines: data the CSB1 sent is `←`, data
any program sent to it is `→`. Those lines are marked `usbmon`. It is a passive copy: nothing on
the link changes, and if the monitor falls behind only its own copy is dropped.

While usbmon watches the CSB1 it is the one record of that link, so the tap's copies of the same
lines are dropped; the tap still adds refusals, port open/close and link down. The CSB1 pane's
holder line ends with *traffic seen over USB (usbmon)*, or says why usbmon is not working.

One-time setup, run by you (it changes system settings, so it is never run automatically):

```bash
sudo sh deploy/link-monitor/setup-usbmon.sh
```

It loads `usbmon` at boot and lets your user's group read `/dev/usbmonN`; `--undo` removes both.
The monitor picks it up within a few seconds. **Trade-off:** any program running as your user can
then read all USB traffic on the Pi, including a USB keyboard's. `--no-usbmon` turns the capture
off in the monitor.

## Mega block detector (B1 on the oval)

A BD20 on an Arduino Mega reports through `firmware/arduino/kitt_mega` (pin 24): `OCC B1 OCCUPIED`
or `OCC B1 CLEAR` on each change, and once a second. The monitor takes these from the rfid link, so a
program has to hold the Mega's port and tap its lines. That program is `mega_feed`, started at login by
the user service `kitt-mega-feed.service` (see
[Starting mega_feed automatically](#starting-mega_feed-automatically)). By hand, only while the service
is stopped:

```bash
KITT_MEGA_PORT=/dev/serial/by-id/usb-Arduino...-if00 python3 -m services.pi_services.mega_feed
```

`mega_feed` sends every line the Mega prints (`TAG` and `OCC`) to the monitor. It also writes to the
Mega: the track-power lamp's letters during a supervised lap, and `?` once if the Mega's start-up line
was missed (see [RFID reader (Mega)](#rfid-reader-mega)). It writes nothing until the Mega's `READY`
line has been read after each port opening, so a byte never lands during the bootloader's wait after a
reset. If the Mega falls silent for 3 s (it was reset during lamp traffic and is stuck in its bootloader),
`mega_feed` holds the letters and resets it with a DTR pulse; the RFID pane shows this as LINK DOWN with
the reason. It holds the port exclusively: it is the Mega's one owner. On KITT's Pi HUPCL is off, so opening the port
does not reset the Mega; `mega_feed`'s DTR pulse is the only reset it makes. The block's channel is the `mega` occupancy of `west_curve` in `block_signals.toml`.
A cleared block drops its train label, as a CSB1 report does. The monitor shows the block as occupied,
and a train name only when a tag or an occupied neighbour gives one.

## What it cannot show

- **Another program's traffic, without usbmon.** When another program (DecoderPro, a browser, a
  terminal) holds a port, its traffic does not pass through KITT's
  code. With usbmon set up (above) the CSB1's traffic is still seen; without it the header says
  NOT VISIBLE and names the program. The RFID Mega is not watched over USB.
- **Power the CSB1 has not reported.** usbmon shows what crosses the cable. If power was switched
  before the monitor started and nothing has been said since, it reads NOT REPORTED YET. Only a
  sense circuit on the rails shows the rails themselves.
- **The Arduino/RFID link while `mega_feed` is not running.** `mega_feed` taps the Mega's lines
  while it runs; without it running, nothing from the Mega is seen. Check it with
  `systemctl --user status kitt-mega-feed`.
- **The reader's own serial line**, unless the Mega forwards its bytes (see
  [RFID pane](#rfid-pane-pi--mega--reader)).
- **The real signal lamps.** The plan's lamps are computed from what the CSB1 last reported, with
  the same rules; they do not read the lamps or the controller.
- **Anything while no tapped program has the port open.** Between laps the CSB1 port is closed, so
  a CSB1 restart, a power change made from a throttle, or a short is not seen.
- **Anything while the monitor is closed**, or bytes that are not framed as `<...>` replies.
- Traffic from a program running as another user (the socket lives in that user's runtime dir).
- **Occupancy for blocks without a detector**, or while the CSB1 port is closed (see above).

## Running it

From the repo root:

```bash
python3 -m services.pi_services.link_monitor --gui --demo
```

`--gui` opens the graphical window; without it the monitor runs in the terminal. `--demo` plays scripted fake traffic (clearly labelled DEMO). It needs no hardware and does not
touch the socket or the log.

```bash
python3 -m services.pi_services.link_monitor
```

Live mode. Listens on `$KITT_LINK_SOCKET`, else `$XDG_RUNTIME_DIR/kitt-link.sock`, else
`/run/user/<uid>/kitt-link.sock`, else `/tmp/kitt-link-<uid>.sock` (the tap uses the same rule).
If another monitor is already listening, it shows *NOT LISTENING* and retries every 5 s.

Other options:

- `--gui`: the graphical window (GTK 3, from Raspberry Pi OS: `python3-gi`, `gir1.2-gtk-3.0` and
  the SVG loader in `librsvg2-common`). Keys `p`, `f`, `q` as in the terminal.
- `--compact`: one status line per link, plus one for the layout (terminal only).
- `--layout DIR`, `--no-layout`: the track diagram's layout folder, or no diagram.
- `--layout-view oval|full`: the drawing to start on. `oval` is the default; `full` is the planned
  full-size layout. In the terminal window this option is the only way to see it, as a text drawing.
- `--replay services/data/link_monitor.jsonl`: show a saved log.
- `--demo-panels` (with `--gui --demo`; refused without `--demo`): made-up alarms, stops, order clocks and
  emergency stop buttons, each under "DEMO DATA, NOT REAL". The panels write nothing, and no order can be
  placed, cancelled or changed. The beer queue under the clocks is the one in `--data-dir`. It works with
  `--layout-view full` as well.
- `--headless`: plain text lines instead of the window (also used when `rich` is missing or the
  output is not a terminal).
- `--no-log`, `--log FILE`, `--socket PATH`, `--csb1-port`, `--rfid-port`, `--duration S`.
- `--data-dir DIR`: the `services/data` folder (users, orders, backups, logs). Use a temporary folder
  with sample files to try the tabs without touching the real data.

**Test snapshots only.** `--snapshot FILE.png` draws the window off screen and saves a picture.
`--snapshot-admin` (only with `--snapshot`) draws it as in admin and developer mode so those tabs can be
checked; it never turns admin mode on, and nothing can be changed. `--console-input LINE`
(repeatable, only with `--snapshot`) types Console commands before the picture; `admin` and `dev` are never
run there. `--pick-sensor KEY` (Monitor tab: the sensor's popover, saved as `<snapshot>-popover.png`;
Sensors tab: the sensor selected and its group open), `--focus-sensor KEY` (the Sensors tab showing only
that sensor), `--where-used` (with a picked sensor: its "Where this sensor is used" window, saved as
`<snapshot>-where-used.png`), `--go-ref N` (then its Go button number N, counting from 0), `--pick-job KEY`
and `--show-code` (the Schedule tab's side panel and its code) are honoured only with `--snapshot`.
`--pick-alarm KEY` (with `--snapshot`) selects an alarm on the Alarms tab (for example `mega-silent`).
`--pick-user NAME` (with `--snapshot`) selects a user on the Users & totals tab, and `--edit-user`
also opens its edit controls (drawn only). For example:

```bash
python3 -m services.pi_services.link_monitor --gui --demo --duration 4 --data-dir /tmp/kitt-sample \
    --tab users --snapshot-admin --snapshot /tmp/users.png
```

For the roster views, also only with `--snapshot`: `--card-loco N` shows loco N's info card on the
Monitor tab, as if its ID were clicked (the demo reaches 6313 sooner with `--demo-speed 3`);
`--roster-window` saves the read-only Roster window instead of the main window; `--pick-roster N`
picks loco N in the roster views; `--writeup KEY` opens that write-up (a `key` in
`kitt/locos/writeups.toml`). For example:

```bash
python3 -m services.pi_services.link_monitor --gui --demo --duration 4 --data-dir /tmp/kitt-sample \
    --roster-window --pick-roster 6313 --writeup emdx --snapshot /tmp/roster.png
```

Live events are appended to `services/data/link_monitor.jsonl` (gitignored, rotated to `.1` at
5 MB). On start the last 200 events are reloaded and shown dimmed.

The window uses `rich`, which is installed on the Pi from Debian (`python3-rich`). It is not in
`requirements.txt`: the services stay stdlib-only and the monitor falls back to plain text without it.

## Permanent window on the Pi desktop

The Pi desktop is Wayland/labwc. `deploy/link-monitor/kitt-link-monitor.desktop` opens the
graphical window (`--gui`) once at login. **Closing it (or `q`) keeps it closed**: nothing reopens it
on top of the window you are using (it used to be restarted by `lwrespawn`, which covered
other windows). Reopen it from the menu (Accessories / Utilities: *KITT Link Monitor*), or it
opens again at the next login. Starting it while it is already open does nothing. Install it, or
update it after a change, with:

```bash
mkdir -p ~/.config/autostart ~/.local/share/applications
cp deploy/link-monitor/kitt-link-monitor.desktop ~/.config/autostart/
cp deploy/link-monitor/kitt-link-monitor.desktop ~/.local/share/applications/
```

It runs `deploy/link-monitor/run-link-monitor.sh`. The `.desktop` file names the repo at
`/home/flowtrain/KITT`; edit the `Exec=` path if the checkout is somewhere else. Notes:

- The window opens at 1800 x 1000 and can be resized; the plan scales to fit the top-left quarter.
- The `.desktop` file keeps the old terminal window as a commented-out `Exec=` line. For that one,
  `lxterminal --no-remote` is needed (without it a second `lxterminal` hands its window to the first
  process and exits at once), and `--geometry=132x40` fits the large text drawing.
- If the monitor exits with an error it stays closed; start it from a terminal
  (`deploy/link-monitor/run-link-monitor.sh --gui`) to see the message.
- To stop it opening at login, delete `~/.config/autostart/kitt-link-monitor.desktop`.

Do not create `~/.config/labwc/autostart` for this; the XDG autostart entry is enough.

### Desktop icon

KITT-LINK's icon is a Sasquatch walking in front of snowy peaks and pines, an original drawing in
the spirit of a West Kootenay beer label (not the brewery's artwork). The source is
`deploy/link-monitor/kitt-link-icon.svg`, with 48, 64 and 128 px PNGs in `deploy/link-monitor/icon/`.
It is installed under the icon name `kitt-link`:

```bash
deploy/link-monitor/install-kitt-link-icon.sh
```

That copies it to `~/.local/share/icons/hicolor/scalable/apps/kitt-link.svg` (and
`hicolor/<n>x<n>/apps/kitt-link.png`) and refreshes the icon cache. Every KITT-LINK `.desktop` file,
including each version icon on the desktop (`~/Desktop/kitt-link-vX.Y.desktop`), uses
`Icon=kitt-link`.

## RFID reader (Mega)

The RFID reader is a Seeed Grove 125 kHz reader on an Arduino Mega running
`firmware/arduino/kitt_mega` (pin map, protocol and flashing are in its README). It prints
`TAG <id>` once per tag read. `mega_feed` reads the Mega's port, with an exclusive lock, and passes
every line to the monitor; no separate RFID program is needed. The service below starts it; by hand,
with the service stopped (the Mega's `/dev/serial/by-id/...` name in `KITT_MEGA_PORT`):

```bash
KITT_MEGA_PORT=/dev/serial/by-id/usb-Arduino...-if00 python3 -m services.pi_services.mega_feed
```

`kitt_mega` runs the BD20 detector, the RFID reader and the track-power lamp at once. `mega_feed` is
the Mega's only owner: the supervised lap's `--lamp` sends its letters to `mega_feed`'s lamp socket
instead of opening the port. `mega_feed --no-lamp` reads only and writes nothing; if the lamp socket
cannot be served (another `mega_feed` holds it, or the path is taken), it carries on the same way.

## Starting mega_feed automatically

`deploy/systemd/user/kitt-mega-feed.service` is a systemd **user** service: it runs `mega_feed` as you,
from the moment you log in to the Pi's desktop (the same login that opens KITT LINK), so the Mega's
`OCC`/`TAG` lines reach KITT LINK and a lap's track-power lamp works without anyone starting it. It runs
in your login's `$XDG_RUNTIME_DIR`, so its tap and lamp sockets are the ones KITT LINK and the lap use.

Why a service and not KITT LINK starting it: KITT LINK is a viewer that never opens a port, and closing
its window must not take the Mega's sensors or a lap's lamp away. systemd also guarantees one copy and
keeps its log (`journalctl --user -u kitt-mega-feed`).

**What it does:**

- Starts `python3 -m services.pi_services.mega_feed` from the checkout it was
  installed from. If the Mega is unplugged, `mega_feed` keeps retrying the port every 2 s (KITT LINK's
  RFID pane says *cannot open*).
- Runs unattended, so `mega_feed`'s own recovery runs unattended too: if a reporting sketch goes silent
  for 3 s, it resets the Mega with a DTR pulse (at most 3 in 60 s, then it gives up and says so; see
  [Mega block detector](#mega-block-detector-b1-on-the-oval)).
- Restarts it only if it fails (crashes), 5 s later, and gives up after 5 failures in 2 minutes. A
  `systemctl --user stop` is never undone by a restart.
- Never starts a second one: if a `mega_feed` started by hand already serves the lamp socket, the service's
  copy exits with status 3 (`mega_feed.EXIT_ALREADY_RUNNING`) and is not restarted. Any other problem
  with the lamp socket does not stop it: it keeps reading the sensors, without the lamp, and KITT LINK
  shows *lamp socket not served*.
- During a lap, a restart is a gap and not a fight: the Mega's 3 s watchdog flashes red, the new
  `mega_feed` opens the port (on KITT's Pi this does not reset the Mega, as HUPCL is off), holds the
  lap's letters until the Mega's `READY` line (it asks with `?` after 3 s), and the lap's lamp
  reconnects on its next 1-second heartbeat as the one lamp client. Still, restart it between laps,
  not during one.

**Owner: enable it** (once). First set the Mega's port: copy
`deploy/systemd/user/mega-feed.env.example` to `~/.config/kitt/mega-feed.env` and set `KITT_MEGA_PORT` to
the Mega's `/dev/serial/by-id/...` name (`ls -l /dev/serial/by-id/`). That one setting is the only place
the port is named; `mega_feed` has no default port and exits with status 4 (`mega_feed.EXIT_NO_PORT`,
not restarted) when the setting is missing or is not a by-id name. Install from the checkout KITT LINK's
menu entry runs, `run-main`, once it has this change; the unit remembers that path:

```bash
~/KITT/.claude/worktrees/run-main/deploy/systemd/user/install-mega-feed.sh
```

```bash
systemctl --user enable --now kitt-mega-feed.service
```

```bash
systemctl --user status kitt-mega-feed
```

The installer only writes `~/.config/systemd/user/kitt-mega-feed.service` and reloads your user systemd;
it enables and starts nothing. `enable --now` starts it now and at every login. Stop any `mega_feed`
running in a terminal first (Ctrl-C), or the service's copy refuses to start.

**Day to day:**

- Logs: `journalctl --user -u kitt-mega-feed -f`
- Before uploading a sketch to the Mega, or running `mega_feed` by hand:
  `systemctl --user stop kitt-mega-feed`; afterwards `systemctl --user start kitt-mega-feed`.
- After the checkout moves to new code (for example `run-main` updated), between laps:
  `systemctl --user restart kitt-mega-feed`.
- To use another checkout, run that checkout's `install-mega-feed.sh`, then restart the service.
- To turn it off for good: `systemctl --user disable --now kitt-mega-feed.service`, then delete
  `~/.config/systemd/user/kitt-mega-feed.service`.

It runs only while you are logged in (no lingering). To run it from boot without a login, the owner would
also run `sudo loginctl enable-linger flowtrain`; not needed while the Pi logs in to the desktop.

## Tests

`tests/unit/test_link_plan.py` checks the plan SVG names every block, turnout leg and signal lamp,
the plan colours for occupancy, each turnout direction and each lamp, that turnouts stay *closed
(assumed)* while `turnouts_reported = false`, that the panes only append new lines (a port-holder
rescan redraws nothing), and renders the `--gui --demo` window off screen (skipped without GTK
or a display, as on CI). `tests/unit/test_link_signals.py` checks the signal rules on the oval
(occupied, set against, unknown, dead end) and the `[signals]` validation. `tests/unit/test_link_layout.py` checks the diagram file against the map and sketch, the
occupancy, turnout and train-label rules, and that the window puts the diagram above the panes at
80 x 24, 132 x 40 and 180 x 50. `tests/unit/test_link_monitor.py` checks that the transports behave identically with no tap, a
broken tap and a real tap; the decoder case table; a static check that `link_monitor`,
`link_decode`, `link_tap`, `link_layout`, `link_plan`, `link_signals`, `link_usbmon`, `link_xref`, `link_monitor_gui` and the other viewer modules (`VIEWER_MODULES`, the
alarm, stop, place and run mode panels included) never open `/dev/tty*` or import a write path; and that the viewer runs
headless in `--demo` and live from the socket. No test opens a real serial device (the transport
tests use an `os.openpty()` pair, as `test_dispatch.py` does).

`tests/unit/test_mega_feed_service.py` covers the `kitt-mega-feed.service` template (runs `mega_feed`
with the lamp, restarts only on failure, never into a running feed, started at login as a user
service), its installer (writes the unit for the checkout, refuses a folder without `mega_feed`,
enables and starts nothing; run with `--dest` in a temporary folder) and `mega_feed`'s exit status 3
when another `mega_feed` serves the lamp socket. No device is opened and systemd is not called.

`tests/unit/test_link_xref.py` covers the where-used index: every Sensors tab row has an entry and a
group, each reference points at its own line, comments are skipped, `occupancy.toml` is read when it is
there, Go targets are real devices and Schedule jobs, the code behind a job and its clickable ids, the
`<Q n>` / `<q n>` readings, one row per turnout, and the Monitor, Sensors and Schedule text helpers.

`tests/unit/test_link_admin.py` covers which tabs are shown (admin tabs only in admin mode, Test &
routes only in developer mode or while a lap runs), the number keys, the `--tab` rule, ordering beer (saved, similar and
new names, quantity limits), the Users & totals and Roster text, and that the daily backup never
raises. `tests/unit/test_kitt_admin.py` covers admin mode and the Console with fake password checks
only. `test_link_admin.py` also covers the Console's Markdown-style formatting and font choice.
`tests/unit/test_admin_token.py` covers the proof of admin mode for the Throttle window: made on
entry with mode 0600 and no token in it, refreshed on activity, refused when expired, tampered,
missing, readable by others or written by a KITT LINK that has gone, deleted on leaving and on the
idle re-lock, and throttle debug ending when it goes (always in a temporary folder).
`tests/unit/test_link_roster.py` covers the roster views: exactly the four locos and their
pictures, the write-ups (every road, model and owner has one; all marked as drafts), the table and
info card text with the source only in admin mode, priority changes per type and per loco with their
audit lines, and that edited priorities reach the right-of-way planner while a meet already being
resolved keeps its decision.
`tests/unit/test_beer_orders.py` covers the beer queue: the fridge rules (unknown fridge, the
owner's examples of 13 ordered with 1 in the fridge and 3 + 1 ordered with 2 in the fridge), the
24-beer limit, first come first served, the beer trains, cancel (also during a dispense), release
mid-order with CONFIRM, the big-order question, the log, the Console's `order` rules and the Add
step's name check.

The panels: `tests/unit/test_link_alarms.py` (each source in each state, the log, acknowledging),
`tests/unit/test_link_stops.py` (the stop record in every state, the banner, hidden addresses),
`tests/unit/test_link_panels.py` (the two together, as the window uses them, demo and remote sessions),
`tests/unit/test_link_order_places.py` (places, every refusal of a switch, the clocks) and
`tests/unit/test_link_run_mode.py` (normal mode is always locked; a button is never "ready" without a fresh
record). `tests/unit/test_link_panel_widgets.py` checks what a click on a panel does, and that the header's
warnings are not cut; it is skipped without GTK or a display, as on CI. To run it on a computer without a
screen: `xvfb-run -a python3 -m unittest tests.unit.test_link_panel_widgets`.

`tests/unit/test_link_debug.py` covers the Test & routes tab and the MUTE button:
- the route list, its names and its start rules (every route in the flashed sketch must have a name);
- the route history and the lap log with and without `mute=`;
- the lap launcher: the one fixed command, SIGINT only to `lap_scheduler supervised` processes, and
  a PID re-checked before the signal;
- pins, and the saved MUTE setting;
- the mute request socket, which accepts only mute on or off;
- a static check that the window starts no program but the lap and the Throttle window, and
  signals nothing but SIGINT from `stop_laps`.

`tests/unit/test_supervised_lap.py` checks that a MUTE request changes only F8: before power-on,
during the lap, never during the stop sequence, and that a broken socket never stops a lap.
