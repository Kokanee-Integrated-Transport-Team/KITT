# cirKITT Designer: design for review

**Status, 2026-12-22: built in part.** On `main`: Design with the draft editor, Simulate (checks,
the circuit view with DC current on every wire, the animated current view, the virtual oscilloscope
and the DCC packet view, PRs 89 to 92), Build, and the read-only LIVE panel (PR 93). The tab is shown
only in developer mode (C49, PR 252, D-217). The Test panel is not built (PR 94 was closed unmerged).
Where a section below still reads as a plan, `docs/cirkitt/CIRKITT_DEVELOPMENT_STATUS.md` has the
current state. The decisions the owner still has to make are listed at the end
([Decisions for the owner](#9-decisions-for-the-owner)), each with a recommendation.

cirKITT Designer is a planned **developer-mode tab in KITT LINK**: a circuit diagram and wiring
IDE that maps every wire in KITT, checks it, helps build it, proves the build matches the design,
and then shows the real layout's readings on the same drawing. It is for troubleshooting both the
4' x 8' test track and the full-size layout.

It has five panels:

| Panel | What it does | Touches hardware? |
|---|---|---|
| **Design** | Draw and edit the wiring: parts, pins, wires with colour, gauge and length | No |
| **Simulate** | Load, voltage-drop, gauge, resistor, LED, fuse and PSU checks; Falstad-style animated current and a virtual oscilloscope; DCC track waveform | No |
| **Build** | Wire list, cut list, labels, BOM, netlist; later KiCad export | No |
| **Test** | Commissioning checklists that prove each real wire and sensor matches the design | Reads only. Any step that would *command* hardware needs its own owner approval (none planned) |
| **LIVE** | The design coloured by real readings from the track and boards | Reads only, exactly as KITT LINK does today |

How developer mode is entered, and what it may do, is set in `docs/permission-modes.md` (PR 55).
In short: type `dev` in the KITT LINK Console, then the Pi password, checked as for admin mode
(PAM `sudo` and the Pi's `sudo` group; KITT stores nothing). This document does not redesign the
permission model. Section 7 maps each panel to that design's rows X10–X12.

Contents:
1. [What the owner asked for](#1-what-the-owner-asked-for)
2. [Research: the reference tools](#2-research-the-reference-tools)
3. [What KITT has today, and how cirKITT builds on it](#3-what-kitt-has-today-and-how-cirkitt-builds-on-it)
4. [The data model](#4-the-data-model)
5. [The five panels](#5-the-five-panels)
6. [Architecture: simulation, drawing, performance](#6-architecture-simulation-drawing-performance)
7. [Safety boundaries and who sees what](#7-safety-boundaries-and-who-sees-what)
8. [Phased plan in small PRs](#8-phased-plan-in-small-prs)
9. [Decisions for the owner](#9-decisions-for-the-owner)

---

## 1. What the owner asked for

From the owner, 2026-12-11 (lightly cleaned up):

> Developer mode should have a circuit diagram/builder IDE for fully mapping out the wiring of
> KITT, as a tab named "Cirkitt Designer". Look at LTspice, Logisim-evolution, Cirkit Designer,
> KiCad's schematic editor, KiCad PCB design (to be developed later, but allow for it in the code),
> and Falstad. Falstad's visualisation is important, especially its virtual oscilloscope. It should
> have wire colours and gauges, do load calculations, and advise whether wire gauges, resistors and
> so on are appropriate. It should have Design, Simulate, Build, Test and LIVE panels, with LIVE
> showing real feedback from the track. It will be used to help troubleshoot the test layout and the
> full-size layout.

Ground rules this design keeps (CLAUDE.md, `docs/SAFETY.md`, owner decisions in the shared memory):

- **One source of truth.** cirKITT extends `hardware/wiring/kitt-system.toml`; it does not start a
  second wiring model.
- **KITT LINK never writes to a board or a serial port.** cirKITT lives in the viewer process and
  obeys the viewer import ban: the same static safety tests as `VIEWER_MODULES` run over every
  cirKITT module (`CirkittStaticSafetyTests` in `tests/unit/test_cirkitt_checks.py`).
- **Standard library only** for services, GTK3 via `gi` (and pycairo, already used by GTK) in GUI
  code. Any extra package is proposed to the owner, never installed.
- **No code copied** from GPL or proprietary tools. Ideas, published standards and documented file
  formats are fine; calling an external program is possible but not needed by this design.
- **Never guess.** A placeholder or unknown value is shown as unknown, never filled in with a
  plausible number. A check that lacks the facts it needs says "cannot check: gauge not recorded",
  not "OK". A value from a recorded design is `planned` (4.1): shown with its source. A gauge, load or
  voltage drop check on it says "OK if built as planned", never a bare OK. A link or pull-up that rests on
  planned wires is INFO and names them.

---

## 2. Research: the reference tools

Researched 2026-12-11 from each project's own site, repository, licence file and docs (links
below). Facts the research could not confirm from a primary source are marked *unconfirmed*.

### 2.1 Summary

| Tool | Best idea for KITT | Licence | Reuse in KITT |
|---|---|---|---|
| **Falstad** (CircuitJS) | Animated current dots, voltage-coloured wires, the scope dock | GPL v2 | Ideas only. Optional "export to Falstad" text file. No code |
| **Logisim-evolution** | Logic-state wire colours, sub-circuits you can open while running, chronogram | GPL v3 | Ideas only. No code |
| **LTspice** | Probe-to-plot, `.meas`-style readouts, parameter sweeps | Proprietary freeware | Nothing: no Linux or Pi build |
| **ngspice** | A real SPICE engine, scriptable | Modified BSD core (some parts LGPL/MPL/GPL) | Could be called as a separate program later (owner installs `ngspice`). Not needed by this plan |
| **Cirkit Designer** | Real-looking boards with pin labels on hover, wire colour picker by net role | Proprietary SaaS; terms forbid copying its parts and images | Ideas only. No files, no images |
| **KiCad schematic** | Pin electrical types → ERC; net labels; hierarchical sheets; stable reference designators | GPL v3+; libraries CC-BY-SA 4.0 with a design exception | Write a KiCad netlist from our model (a documented file format). `kicad-cli` only if the owner installs KiCad |
| **KiCad PCB** | Netlist → PCB flow; IPC-2221 trace width calculator; DRC | GPL v3+ | Later: export the netlist into Pcbnew. Model carries what that needs now (4.4) |

No code from any of these goes into KITT. Calling an external program would be a separate process
with no linking, so its licence would not reach KITT's code; but no phase in this plan needs one.

### 2.2 Falstad Circuit Simulator (CircuitJS1)

Sources: <https://github.com/pfalstad/circuitjs1> (README, COPYING.txt, INTERNALS.md),
<https://www.falstad.com/circuit/directions.html>. Licence **GPL v2** (COPYING.txt). Originally a
Java applet by Paul Falstad, then GWT, now TypeScript.

**Does well.** It makes current visible. Dots move along every wire at a speed proportional to the
current, scaled by an exponential "current speed" slider, so milliamps and amps can both be seen;
when a dot would jump too far in one frame it draws a solid line instead, so fast currents never
alias into backward-looking motion. Wires are shaded from red (negative) through grey (0 V) to green
(positive) over a voltage range the user sets, with a gradient along each wire between its two end
voltages. A power mode colours parts by whether they consume or supply power.

**The scope.** Scope panels sit along the bottom. Any element's menu has "View in Scope". Each scope
holds several plots (voltage green, current yellow, power and more), with a time scale, auto or
manual "max scale", readouts for peak, peak-to-peak, RMS, average, frequency and duty cycle, an
FFT, V-vs-I and X–Y plots, triggers and cursor cross-hairs. "Stack All" and "Combine All" arrange
the panels.

**How it simulates.** Modified nodal analysis with "stamps" per element (from the Pillage/Rohrer
textbook); connected wires merged into one node first; a purely linear circuit is factorised once
and only the right-hand side changes each step; capacitors and inductors become companion models;
diodes and transistors are re-linearised and re-solved until they converge, halving the timestep if
they don't.

**KITT borrows:** the dot animation (phase per wire, exponential slider, solid-line cap), voltage
colouring with a range per net kind (0–16 V for track, 0–5 V for logic), the scope dock with its
readouts, Stack/Combine and X–Y. The solver approach is textbook MNA, which KITT writes itself.

**Reuse:** running Falstad itself is possible as a separate offline web app in Chromium (it needs
Node to build), but embedding it in GTK3 would need WebKit2GTK, which is not installed, and it would
not know KITT's parts or readings. *Not recommended.* Writing Falstad's circuit text format, so a
selected sub-circuit can be opened in Falstad for comparison, is cheap and clean (later, optional).

### 2.3 Logisim-evolution

Source: <https://github.com/logisim-evolution/logisim-evolution> (README, LICENSE.md, built-in
guide). Licence **GPL v3**. Java 21; release 5.1.0, 2026-11-26.

**Does well.** Digital logic you can poke while it runs. Wires are coloured by state: bright green
1, dark green 0, blue floating (nothing drives it), red conflict (two outputs fight), orange width
mismatch, grey unconnected. Sub-circuits are defined once, used many times, drawn as a box with
pins, and you can open a running instance to see inside. The chronogram shows chosen signals on a
shared time axis with a cursor and text export. It also runs headless for test vectors.

**KITT borrows:** logic colouring for sensor and signal wires (a BD20 output with no pull-up shows
*blue floating*; two outputs on one wire *red*); board sub-circuits (the Mega, a detector card, a
signal driver as a box you can open); a chronogram for sensor events in LIVE (occupancy, RFID tags,
power state on one time axis); a "poke" that highlights a whole net and its value.

**Reuse:** none needed. Its `.circ` files are plain XML, and the jar can run headless as a separate
program, but KITT's logic is simple enough that its own colouring covers it.

### 2.4 LTspice

Sources: <https://www.analog.com/en/resources/design-tools-and-calculators/ltspice-simulator.html>
(page timed out; versions from search snippets, *unconfirmed*), <https://en.wikipedia.org/wiki/LTspice>.
Licence **proprietary freeware**. Windows x64/ARM64 and macOS only; no Linux build.

**Does well.** Schematic, a fast SPICE engine and a waveform viewer in one tool, with thousands of
vendor part models. Click a node to plot it; `.meas` directives print numbers (peak, RMS, drop);
`.step` sweeps a value; simulation settings are text on the schematic. (*The feature list is from
experience, not a primary page.*)

**KITT borrows:** click-to-probe into the scope; measurement readouts with cursors (Δt, ΔV);
sweeps in Simulate scenarios ("feeder length 1 ft to 10 ft", "PSU 12 V to 16 V"), shown as a table.

**Reuse:** nothing. It would need Wine plus x86 emulation on the Pi, which is impractical.

### 2.5 ngspice

Sources: <https://ngspice.sourceforge.io/> (manual, shared-library page),
<https://sourceforge.net/p/ngspice/ngspice/ci/master/tree/COPYING>,
<https://packages.debian.org/search?keywords=ngspice>. Licence: core **Modified BSD**; some parts
LGPL v2, MPL 2.0 or GPL v2+. Debian packages for arm64: trixie `ngspice` 44.2 (this Pi runs trixie;
not installed).

**Does well.** The open SPICE engine: DC, AC, transient analysis with real device models. It runs in
batch mode (`ngspice -b deck.cir`, writing columns of numbers with `wrdata`), or as a shared library
(`libngspice`) that Python could call through `ctypes` (stdlib), *unconfirmed but low risk*.

**Fit for KITT.** A DCC track waveform is routine work for it (a pulse source with 58 µs
half-bits, wire resistance and inductance, a loco load). But KITT's circuits are small and mostly
resistive, and its own solver (6.2) covers them without a new package.

**Reuse:** the one external engine worth keeping in mind. If SPICE-model accuracy is ever needed,
the plan is batch mode through `subprocess` (simplest, and a crash cannot take KITT LINK down), and
only after the owner installs `ngspice` (9.8).

### 2.6 Cirkit Designer

Sources: <https://www.cirkitdesigner.com>, <https://www.cirkitdesigner.com/terms-of-use.html>,
<https://snapcraft.io/cirkit-designer>. Licence **proprietary**, free to start with a paid tier.
The terms forbid reverse engineering, scraping and large-scale copying of content, including part
images and designs. Mainly a web app; an older desktop Snap (2024) exists, arm64 support
*unconfirmed*. Project file format: not published (*unconfirmed*). BOM export *unconfirmed*.

**Does well.** Makes wiring approachable: drag real-looking Arduino boards, sensors and modules onto
a canvas or breadboard, wire them pin to pin, and switch to a "net view" that hides the breadboard.
Pin labels appear on hover. Some parts can be simulated with the Arduino code running. Custom parts
are defined by a pin table.

**KITT borrows (ideas only):** the Board view (5.1): a drawn outline of the Mega's headers, the
CSB1's terminals, a terminal strip, with pin labels on hover; wire colour defaults by net role (DCC
track, 5 V, GND, signal); a part defined by its pin table; a "can simulate" marker in the parts
library. KITT draws its own board outlines; it must not use Cirkit Designer's images or library.

### 2.7 KiCad schematic editor (Eeschema)

Sources: <https://www.kicad.org/about/licenses/>, <https://www.kicad.org/libraries/license/>,
<https://dev-docs.kicad.org/en/file-formats/sexpr-schematic/>,
<https://docs.kicad.org/9.0/en/cli/cli.html>. Licence **GPL v3 or later**; symbol and footprint
libraries **CC-BY-SA 4.0** with an exception that frees designs made with them. Debian trixie has
KiCad 9.0 for arm64 (not installed).

**Does well.** Professional schematics: large symbol libraries, hierarchical sheets, net labels so
wires need not cross the page, automatic reference designators, an electrical rules check (ERC)
driven by each pin's electrical type, and BOM and netlist export. `kicad-cli` does ERC, netlists,
BOM, PDF and SVG headless.

**KITT borrows:** pin electrical types and the ERC rules they allow; net labels; sheets per board or
area; reference designators that never change; fields for value, footprint, part number and supplier.

**Reuse:** **write a KiCad netlist** from KITT's model (S-expression or XML; small, stable, and
Pcbnew imports it). Writing a full `.kicad_sch` is possible but harder (symbol graphics must be
embedded, and the format moves between versions), so it comes later if wanted. `kicad-cli` only if
the owner installs KiCad, which is large.

### 2.8 KiCad PCB editor (Pcbnew)

Sources: <https://dev-docs.kicad.org/en/file-formats/sexpr-pcb/>,
<https://docs.kicad.org/9.0/en/pcb_calculator/pcb_calculator.html>. Licence **GPL v3 or later**.

**Does well.** Board layout from a netlist ("Update PCB from Schematic" matches footprints to symbols
by UUID, then reference), design rules check, Gerber and drill export, and a calculator whose track
width tool uses the IPC-2221 formula.

**KITT allows for it now** (4.4): v4 UUID and stable reference per part, a `Library:Footprint` slot,
pin numbers that match pad numbers, pin names and types, unique stable net names, optional net class
(track width, clearance), and free fields (MPN, supplier). When a board exists, its traces are just
wires with a width instead of a gauge, checked with IPC-2221:
`I = k · ΔT^0.44 · A^0.725` (I in A, ΔT in °C, A in mil²; k = 0.048 outer layers, 0.024 inner),
a conservative formula since superseded by IPC-2152.

### 2.9 Facts the checks will use

These come from the same research and are cited again in the code when it is written.

- **Copper wire** (solid, 20 °C): diameter `d = 0.127 × 92^((36 − AWG)/39)` mm. Resistance per
  metre: 14 AWG 8.29 mΩ, 16 13.2, 18 20.9, 20 33.3, 22 53.0, 24 84.2, 26 134, 28 213, 30 339.
  Resistance rises about 0.39% per °C. Ampacity: two ratings per gauge (`cirkitt_wire.RATING_BASIS`):
  60 °C / 75 °C for 10 to 14 AWG (NEC 310.15(B)(16)); "confined" / "free air" for 22 to 28 AWG from the
  chassis-wiring Table 10 (vaden_1_1100.pdf p.3); 16, 18, 20 and 30 AWG UNVERIFIED. E.g. 22 AWG 5 / 7 A, 24 AWG 2.1 / 3.5 A,
  18 AWG 10 / 14 A; bundle derating 2 wires 94%, 3 89%, 4 83%, 5 76% (MIL-W-5088, *secondary
  source, unconfirmed*). <https://en.wikipedia.org/wiki/American_wire_gauge>
- **EX-CSB1** (dcc-ex.com product page and full guide): input 10–25 V (the product page says
  12–25 V) on a 5.5 × 2.1 mm jack; track voltage = supply voltage (HO: 14–16 V recommended); two
  outputs, A = MAIN and B = PROG by default, up to 5 A each; terminals take 16–28 AWG; DRV8874
  driver with hardware overcurrent detection; MAIN trips at about 5,000 mA, PROG at 250 mA. With a
  supply under 5 A the trip limit should be lowered to about 90% of the supply, or a short will not be
  detected. Trip time and retry: *unconfirmed* (in the firmware source).
  <https://dcc-ex.com/mkdocs-test/support/ex-csb1/ex-csb1-full-guide/>
- **NMRA S-9.1** (2026 draft) and **S-9.2**: "1" half-bit 58 µs (55–61 sent), "0" half-bit 100 µs
  (95–123 sent, stretched up to 9,900 µs); edges at least 2.5 V/µs; HO peak track voltage 8.5–22 V,
  15 V nominal; preamble at least 14 ones, then start bit, address, data, XOR error byte, end bit;
  idle packet `FF 00 FF`. RailCom cutout (S-9.3.2) does not affect the BD20.
  <https://www.nmra.org/sites/default/files/standards/sandrp/DCC/S/s-9.1_electrical_standards_for_digital_command_control.pdf>,
  <https://www.nmra.org/sites/default/files/s-92-2004-07.pdf>
- **NCE BD20** (manual rev 07/01/02): a current transformer, one rail's feeder through the hole;
  trips at 8 mA with one turn (4 mA two turns, down to 1.5 mA at five); open-collector output, active
  low, **no pull-up of its own** (spec'd with 10 kΩ to 5 V; the Mega's `INPUT_PULLUP`, which the
  `wip/power-lamp` sketch uses, should do); long blocks can false-trigger through rail capacitance,
  cured with a 500 Ω–10 kΩ desensitising resistor.
  <https://ncedcc.zendesk.com/hc/en-us/article_attachments/200554199>
- **Wiring for DCC** (Allan Gartner): HO bus 16–12 AWG, feeders 24–20 AWG kept short; a feeder every
  6 ft for code 83 rail; twist the bus about one turn per foot where there is block detection (more
  twists cause false occupancy); the quarter test must trip everywhere. Gartner's experiment with a 5 A
  booster: 22 AWG feeders marginal at 4 ft, failing at 6 ft, although Ohm's law alone says they should
  pass. So the predicted short check must keep a wide margin (9.5).
  <https://www.wiringfordcc.com/track_2.htm>, <https://www.wiringfordcc.com/trakwire.htm>

---

## 3. What KITT has today, and how cirKITT builds on it

| Today | What it is | What cirKITT does with it |
|---|---|---|
| `hardware/wiring/kitt-system.toml` | 23 devices and 27 links (power and logic), each `known` or `placeholder`, with positions for the drawings | **The model cirKITT extends.** New optional fields and tables, same file family (section 4) |
| `services/pi_services/link_system.py` | Parses that file; draws the System page and the Power/Logic wiring drawings with a wire schedule; `live_health()` colours devices from what KITT LINK sees; `--write`/`--check` keep the SVGs in step | Its parser becomes the shared loader (moved into `cirkitt_model.py`, re-exported so nothing breaks). Its drawings stay; cirKITT adds a pin-level layer underneath |
| KITT LINK System tab | View-only drawing of the same file, power and logic, with filters and a wire schedule table (the Wiring tab was merged into it) | Unchanged. Later it gains gauge, colour and check results, read-only, so normal mode benefits (section 7) |
| `services/pi_services/link_sensors.py` | `SensorBook` keeps the newest and previous reading of every sensor, from tapped lines only; `sensor_rows()` joins that with the system file | LIVE reads the same `SensorBook`/`MonitorState`. No new data source, no new port |
| `link_tap.py`, `link_usbmon.py`, `mega_feed` | The only ways KITT LINK hears the CSB1 and the Mega: the port owners' taps and read-only usbmon | Same, read-only. LIVE gets CSB1 track current (`<* TRACK A NORMAL … mA *>`), track alerts, power state, `<Q n>` sensors, and the Mega's `OCC`, `TAG` lines |
| Occupancy engine (`occupancy.py`, `link_occupancy.py`, layout `occupancy.toml`) | Which detector sits at which block, `commissioned` and `date` per detector | Test builds its sensor steps from it and writes the same `commissioned`/`date` fields. cirKITT does not keep its own commissioning record for sensors |
| `docs/commissioning.md`, `python3 -m services.pi_services.occupancy --layout …` | The written sensor commissioning procedure and printed checklist | Test is the "admin wizard later" that page promises, plus wire and voltage checks |
| `docs/sensor-pins.md` | Design for one pin table (`hardware/wiring/pins.toml`) checked against firmware | Superseded: the pin table is the device inventory's `hardware/wiring/inventory.toml` (`kitt_inventory.py`, 4.5), which also checks pins against the sketch. cirKITT checks its wires against those assignments (decision 9.2) |
| `hardware/bom/parts.csv` | Three commented-out rows | Replaced by a BOM generated from the design (Build) |
| `kitt/layouts/oval-4x8/diagram.toml`, `block_signals.toml`, `map.toml` | Track plan, blocks, gaps, signals, dispatch map | Track is referenced by block name, never redrawn. cirKITT adds only the electrical facts: feeders, gapped rail, rail length per block |

### A gap cirKITT would have caught already

On 2026-12-11 `kitt-system.toml` said the track-power lamp was on Mega pins **22 (green) and 23
(red)** through 220 Ω, while the lamp sketch used **33 green, 32 red and 31 yellow**. One of them was
wrong and nothing noticed. `kitt-system.toml` now says 33, 32 and 31, as `firmware/arduino/mega_io/`
(`kGreenPin`, `kRedPin`, `kYellowPin`) and `firmware/arduino/kitt_mega/` do. The device inventory's
checker compares its pin table with the sketch (`kitt_inventory.py`), and cirKITT compares its wires
with that pin table (`cirkitt_inventory.py`, 4.5), so this kind of gap is caught once the Mega is
placed in the wiring.

### What the model is missing for load and gauge checks

None of the 27 links records a wire gauge, a length, a fuse, or a current. No power supply has a
rating. So the very first calculation run on today's file will mostly say "cannot check", and that
is the honest answer: the first PR adds the fields and the checks, and the report becomes the to-do
list of facts to measure on the layout.

---

## 4. The data model

### 4.1 One model, three levels of detail

```
System level   devices + links          (today: kitt-system.toml; the System tab)
   └── Wiring level   parts + pins + wires + nets    (new: what cirKITT draws and checks)
         └── Board level   footprints + tracks          (later: PCB, KiCad export)
```

A **link** stays the system-level summary ("CSB1 track A → main track"). A **wire** may say which
link it details (`link = "csb1 -> track_main"`); the link itself is not edited. A link without wires
is drawn as today and counted as "not detailed yet". The ERC flags wires that say they detail a link
but do not join its two devices, so the two levels cannot drift apart.

`status` says how sure the drawing is:

| status | Meaning | Drawn |
|---|---|---|
| `placeholder` | Not known yet | Grey, dashed, PLACEHOLDER (as today) |
| `planned` | A design value with its source in the notes: not installed, not measured (wires and places only) | Dashed, PLANNED, also on the wire's label; a wire in its planned colour |
| `known` | From KITT's firmware, BOM or notes; not checked on the layout | Solid (as today) |

`planned` counts two ways:

- **Arithmetic uses it.** Gauge, load and voltage drop are worked out from planned numbers and read "OK if
  built as planned", "WARN as planned" or "FAIL as planned". What the design does not give stays CANNOT
  CHECK, with the fact named. The circuit solver and the scope use the numbers too and list the wires.
- **Nothing that must be fitted accepts it.** A planned USB isolator, or one with a planned wire or hub
  anywhere on the USB path from the Pi to the board, is not a fitted one (CANNOT CHECK). LIVE never
  paints a planned or placeholder wire green: it is grey, with what its link reports as text; a fault still
  shows. The Test panel refuses a meter reading for a planned wire. An item that the inventory calls installed
  on a wire that is only planned is a WARN. The build lists stay DRAFT.
  Turnouts, `[[short]]` and `[[no_short]]` records take only `known` or `placeholder`.

`length_estimated = true` on a wire marks a length worked out from a plan. It is shown with "est." and
listed as "measure before cutting".

How far each device has got is a separate axis, its **stage**, kept in the device inventory (4.5). A stage
also has a value `planned`; the two are not linked.

### 4.2 Files

Everything stays TOML under `hardware/`, read with `tomllib`. Big layouts are split by `include`,
so the full-size layout does not become one 5,000-line file:

```
hardware/wiring/kitt-system.toml        devices, links (as before) + include = [...]
hardware/wiring/test-track.toml         places and wires for the 4' x 8' oval (included)
hardware/wiring/full-layout/*.toml      later: one file per area or bus (included)
hardware/parts/*.toml                   the parts library (one file per part)
hardware/wiring/inventory.toml          the device inventory: stages and pin assignments (4.5),
                                        read by kitt_inventory.py; not included, loaded on its own
```

Writing TOML back: `tomllib` only reads, so the editor (step 8) has its own small writer for its own
schema, with stable ordering and the files' comments kept, so an exported change diffs cleanly. The
editor never writes these files: it keeps a draft on the Pi (`services/data/cirkitt/draft/`, outside
git) and exports a patch, which a person applies in a worktree for a pull request.

### 4.3 The schema as built (steps 1 and 2)

`schema_version` stays 1: every addition is optional, and files written before cirKITT still load.

On **`kitt-system.toml`** (step 1, read by `link_system.py`, used by `cirkitt_checks`):

```toml
include = ["test-track.toml"]      # wiring files in the same folder

[[devices]]                        # existing fields unchanged; optional electrical facts:
mains = true                       # on the mains side (an outlet, strip, relay or switch on mains): see
                                   # "Mains and voltage domains" in hardware/wiring/README.md (D-612, #261)
supply_v = 12.0                    # a supply's output voltage
supply_a = 5.0                     # a supply's current rating
draw_a = 0.2                       # worst-case draw of the device itself (on a track: its trains)
dcc_source = false                 # true: a command station or booster output stage; false: passes or uses DCC
part = "adafruit-usb-isolator-2107" # the exact part id; today read only to know a USB isolator (cirkitt_usb)

[[links]]                          # existing fields unchanged; optional electrical facts:
net = "dcc"                        # dc | ac (mains: not checked) | dcc | logic; mains is also found by place or volts
volts = 5.0                        # when no supply upstream records supply_v
awg = 14                           # 10-30
colour = "red/black"
length_m = 1.8                     # one way, metres (shown in feet and inches too)
bundle = 3                         # wires with load current run together, this link's own pair included
current_a = 2.0                    # running current, when known or measured
fuse_a = 5.0
trip_a = 5.0                       # a booster output's short-circuit trip
output = "OUT_1"                   # on a booster output link: its output terminal (tells outputs apart)
resistor_ohm = 220.0               # with resistor_w, led_vf, led_if_a, pin_limit_a for LED checks
```

In an **included wiring file** (step 2, read by `cirkitt_model.py`, checked by `cirkitt_erc`):

```toml
schema_version = 1

[[place]]                          # one physical unit placed in the wiring
id = "bd20"                        # a kitt-system.toml device id, or a wiring-only item ...
part = "nce-bd20"                  # -> hardware/parts/nce-bd20.toml
ref = "U5"                         # stable reference designator, never reused
title = "..."                      # ... which then needs its own title
status = "known"                   # known | planned | placeholder (how sure the drawing is)
pullups = ["D24"]                  # pins with a pull-up (INPUT_PULLUP or a fitted resistor)
notes = ["..."]

[[wires]]
id = "W003"                        # printed on the labels at both ends
from = "track_main:RAIL_2"         # place:PIN, pins come from the part
to = "bd20:SENSE_IN"
net = "TRACK_A_2"                  # nets are worked out from the wires; this names one
link = "track_main -> bd20"        # the system link this wire details (optional)
colour = "red"
awg = 20
length_m = 0.3
length_estimated = true            # worked out from a plan, not measured (optional)
status = "planned"
notes = ["Gauge, planned: 20 AWG. Source: D-566."]     # each planned value names its source
```

Not built yet, and still planned: `[[fuses]]` as their own entries (today `fuse_a` on a link),
`cable` ids for bundles (today a `bundle` count), per-view positions (`[views.schematic]`; today the
Design drawing makes its own places from the wires, `cirkitt_scene.py`), and `uuid` for KiCad export.
How far each device has got (its stage) and which board pin it uses are the inventory's (4.5), so
there is no `verified` status and no firmware table in these files.

A **part** (one file in `hardware/parts/`) carries what the checks need, and what PCB export will
need later:

```toml
id = "ex-csb1"
title = "DCC-EX EX-CSB1 command station"
datasheet = "https://dcc-ex.com/…"
# bridges = [["SENSE_IN", "SENSE_OUT"]]  # top level, before any [table]: pins that are one conductor
#                                        # inside the part (see hardware/parts/nce-bd20.toml)
# track_through = ["SENSE_IN", "SENSE_OUT"]  # top level: pins that are the user's own insulated track feeder,
#                                        # with no rating of the part's own (hardware/parts/README.md)
[ratings]
v_in = [10.0, 25.0]                # allowed input range, from dcc-ex.com (cited)
wire_awg = [16, 28]                # what the track terminals accept
[[pins]]
name = "TRACK_A_1"                 # what wires use: csb1:TRACK_A_1
number = "TRACK_A-1"               # the physical pin, as KiCad would number it
type = "power_out"                 # KiCad ERC types: input | output | bidirectional | tri_state |
                                   # passive | power_in | power_out | open_collector | open_emitter |
                                   # no_connect (rails and ground pins are passive)
i_max_a = 5.0
[footprint]                        # later, for PCB: a KiCad footprint name; empty for now
kicad = ""
```

Starting library (each with its datasheet cited; values not yet confirmed are marked unknown, never
guessed): EX-CSB1, EX-MotorShield8874, Arduino Mega 2560, Raspberry Pi 5, NCE BD20, Grove 125 kHz
RFID, PCA9685 board, SG90-class servo, generic PSU (V, A), terminal block, barrier strip, fuse and
fuse holder, resistor (value, watts), LED (colour, Vf, If), IR emitter/receiver pair, track section
(rail code and metal, length), feeder, insulated rail joiner, push button, e-stop switch.

**Not in the library:** JMRI and the EX-WebThrottle. Both are being removed from KITT (owner,
2026-12-11). The only part of JMRI that stays is the DecoderPro install on the Pi for programming
decoders; if it appears at all, it is a note on the programming track ("programmed with
DecoderPro"), not a device with wires or live readings.

### 4.4 Allowing for PCB later

The PCB editor itself is a later project. What the model must carry **now** so a later export to
KiCad is easy, rather than a rewrite:

- **Stable reference designators** (`ref`) on every placed part, never reused: *built*. **UUIDs**:
  *still planned*.
- **Pin numbers** that are the physical pin numbers, separate from pin names: *built* (parts files).
- **Pin electrical types** using KiCad's set (so ERC rules carry over): *built*.
- A `[footprint]` slot on every part (empty for now): *built*.
- **Named nets** as things in the model of their own: *still planned*; today a net is worked out from
  the wires and named by them.
- A `kind = "pcb_trace"` for wires, with `width_mm` and `layer` instead of `awg`, so the same load
  checks run on traces (IPC-2221 formula) when a board exists: *still planned*.
- Positions per view (`[views.*]`), so a later `[views.pcb]` is just another view: *still planned*.

### 4.4.1 KiCad netlist export: what Build carries, what is missing (design, 2026-12-12)

**Status: design only.** No part has a KiCad footprint yet (every `[footprint] kicad` is empty), so
no KiCad file is written. This records what a later PCB step needs and what is already there.

**What Build's netlist carries today** (`netlist.txt`, `cirkitt_build.netlist`): every net by name
(from its wires, or `N?<first pin>` when no wire names it), and on it every pin as
`<ref>.<pin name>(<pin number>)`. The parts library gives each pin a number, a name and a KiCad
electrical type. That is most of a KiCad netlist.

**What KiCad's netlist (S-expression, version "E", what Pcbnew imports) needs**, per
<https://dev-docs.kicad.org/en/file-formats/sexpr-intro/> and KiCad's own exports:

| KiCad netlist | Cirkitt today | Gap |
|---|---|---|
| `(comp (ref "U1") ...)` | `ref` on every place: built | none |
| `(value "...")` | the part title; a resistor's `ohms` (#89) | resistor values are still unknown |
| `(footprint "Lib:Name")` | `[footprint] kicad` slot on every part | **empty for every part** |
| `(libsource (lib) (part))` | the part id | none (a `kitt` library name) |
| `(tstamp "uuid")` | none | **a stable UUID per place** (planned in 4.3) |
| `(net (code) (name) (node (ref) (pin) (pintype)))` | nets, names, pin numbers and types | unnamed nets get `N?` names; give them real names first |
| pad numbers = footprint pad numbers | pin `number` | the Mega's pins are numbered by Arduino name (`D24`), not header position |

**KITT's wiring is not one circuit board.** The EX-CSB1, the Mega, the Pi and the BD20 are bought
modules joined by wires; a PCB would be one *carrier* board, for example a Mega breakout or shield
holding the temperature bar's LEDs and resistors and the detector inputs. So the exporter will:

1. take the places on one board: a new optional place field `board = "<name>"`;
2. turn every wire that leaves that board into a pin of a connector part (a screw terminal or a
   header) placed on it, so the off-board modules appear only as connectors;
3. write KiCad's netlist for that board, refusing (with the list) while any part on it has no
   footprint, any place no UUID, or any net only an `N?` name.

**Footprints are the owner's choice**, part by part, because they depend on what is bought: for
example the kit's LEDs (5 mm or 3 mm, through-hole), the resistors (1/4 W axial), the screw terminals
(pitch). Nothing is guessed: until a part's footprint is recorded, its board cannot be exported.

**Plan, each its own small PR, when a board is wanted:**

1. A stable UUID on every place: the editor adds one when it places a part; existing places get theirs
   in one recorded change.
2. `board` on places, and a connector part family (screw terminal, pin header) in the parts library.
3. Footprints recorded for the parts on the first board, with the owner's choices.
4. The exporter (`cirkitt_kicad.py`, standard library), tested by reading its output back. If the
   owner approves installing KiCad (`kicad-cli`, a large package), it can also be checked with
   `kicad-cli` (ERC, and a trial import).

Questions for the owner when a board is wanted: **which board first** (a Mega breakout carrying the
temperature bar and detector inputs is the obvious one); **through-hole or surface-mount**; and
**whether to install KiCad on the Pi** or use it on another computer.

### 4.5 Device stage and pin assignments (agreed with the device inventory, 2026-12-12)

The owner asked (2026-12-12) for a full list of every sensor, servo and board with how far each has
got, and for every Arduino pin to be assigned, working with cirKITT as one model. The "KITT device
inventory, status and pin plan" session owns that part:

- `hardware/wiring/inventory.toml` (read by `kitt_inventory.py`): one item per physical device, with
  its **stage**: `planned` → `acquired` → `installed` (built, not tested) → `tested` (tested, not
  confirmed working) → `confirmed` (confirmed working), with the date and the evidence.
- Its `[[items.pins]]` rows are **the pin assignment table**: board pin, the device's own pin, role,
  pull-up, sketch and constant, and whether the assignment is in the firmware or only proposed.
  Changes to the Mega's pins are proposals to the Mega sketch's owner (`firmware/arduino/kitt_mega`).
- An item names cirKITT's `[[place]]` when it has one; the place's part and system device are then
  not repeated in the item.

So each fact has one home: the wiring files hold parts, places and copper (wires); the inventory
holds stage and pin assignments; `occupancy.toml` keeps `commissioned` for the occupancy engine.
cirKITT reads the inventory and checks that a wire landing on a board pin agrees with its
assignment. Every panel shows each device's stage (badge and shading in Design; "to buy" and "to
build" in Build; Test is where `installed` becomes `tested` and `confirmed`; LIVE shows `installed`
and later). A "Devices & pins" view in the cirKITT tab shows the inventory and the free pins of each
board, to answer "do we need another Arduino?".

### 4.6 Turnouts and their drivers (backlog item 8)

A turnout is modelled by a `[[turnout]]` table in a wiring file, read by `cirkitt_model.py`. The
controller that moves it is not decided, so the driver is an abstraction (scope section 6, D-204):
the turnout names a driver of any type, and the controller's own part file holds the pin facts.
When the owner picks a controller, only that part, its place and the wires change.

```toml
[[turnout]]
id = "T1"
title = "East crossover"
driver_type = "servo"                  # servo, stall_motor, solenoid_pair or other (D-204)
driver = "hut1_pwm:CH0"                # the controller's output pin(s): one for a servo, two for the others
actuator = "t1_servo"                  # the servo, motor or solenoid place
power = "t1_servo:V+"                  # the actuator's supply pin
power_switched = true                  # D-579: the servo is powered only during a move
switch = "t1_servo_sw"                 # the place that switches that supply
spring = "peco_over_centre"            # D-579: the spring holds the blades between moves
feedback = ["t1_ms_n:COM", "t1_ms_r:COM"]   # point contacts, one per position
feedback_type = "microswitch"          # D-567 JQ-4
feedback_side = "tie_bar"              # D-567 JQ-4
foul_sensors = ["t1_ir", "t1_ir_tx"]   # the IR foul beam's receiver and emitter places (D-416)
```

Every field except `id` is optional, so a turnout can be drawn before its driver is chosen. A name
that is not placed, a pin its part does not have, or a key the table does not take is a model error. `cirkitt_turnout.py` checks
each turnout, one row per check, each OK, WARN, FAIL, CANNOT CHECK (naming the missing fact) or NOT
CHECKED:

1. Driver: the pin count suits the type; a pin that cannot drive (input, power, no_connect) FAILs, a
   passive pin WARNs; a serial, I2C or status pin of a board whose outputs are listed (`DRIVE_PINS`)
   FAILs; type `other` is checked for its pins only. A board whose outputs are not listed is CANNOT
   CHECK, never OK, here, in the wiring row and as the source of the servo supply switch's control
   input; only a pin that is wrong on its face (cannot drive, a supply or a ground) FAILs.
2. Point feedback: microswitches on the tie-bar side (D-567 JQ-4), else FAIL; fewer than two
   separate switches FAILs, as one switch cannot tell the far position from mid-travel (D-001:
   ambiguous is STOP). Switches are counted by place, so the NO and NC pins of one SPDT are one
   switch; a contact recorded twice also FAILs.
3. Actuator power: the actuator is required and its power must be a supply input (power_in, not a
   ground) on the actuator place, else FAIL. A servo (driver_type servo, or a servo part as the
   actuator, which also WARNs on the driver row) on a supply that is always on, or with no spring,
   FAILs (D-579); a switch that is the actuator, the controller, or a servo, contact or foul sensor
   part FAILs; a switched supply with no switching place is CANNOT CHECK; an OK row says the switching
   part and its pin still need their datasheet check (D-527). Supply rules for the other types are
   NOT CHECKED.
4. Foul sensor: OK needs a TSSP4038 receiver and a TSAL6200 emitter (D-416); none recorded, or a
   place whose part is not a confirmed beam part, is CANNOT CHECK (D-001, D-204). The foul check
   itself runs outside cirKITT; the beam's wires are checked in the wiring row.
5. Wiring: each driver pin must reach its own signal pin of the actuator (two driver pins on one net
   FAIL). Each recorded contact pin must sit on its own input of the controller (the driver's own place),
   and the contact's other leg on that controller's ground; two pins of one switch on one net FAIL, as
   the reading can never change. The foul beam's receiver output sits on its own input in the same way,
   its supply on a dc supply output that is not switched with the servo, its ground on the controller's,
   and the emitter's pins are wired; a beam with no receiver or no emitter recorded is CANNOT CHECK.

   These nets are checked against what may be on them, not against a list of bad pin types. Besides the
   pins above and plain terminals (a part whose passive pins its own bridges join), a supply, ground or
   return pin, an output, another turnout's pin or place, or any passive pin of a board or supply FAILs:
   a servo rail such as the PCA9685's `CH0_V` is typed passive and its part file does not join it to the
   terminal block that feeds it. A pin that is not followed (a resistor, a diode, an unjoined connector,
   another board's plain input), a net named as a supply, or a net that shares its name with a supply's
   net is CANNOT CHECK. So an external pull-up or series resistor on a contact reads CANNOT CHECK today.

   The controller's inputs are the ones `READ_PINS` lists for its part: the Mega's D2 to D53 and A0 to
   A15 (D0 and D1 serve its USB link), the Maestro's channels, none on a PCA9685. Another pin of a listed
   part FAILs; a part not listed is CANNOT CHECK. Contacts read by a board other than the driver's (a
   PCA9685 drives the servo, the Mega reads the contacts) are not modelled yet and FAIL (fail-safe). A
   missing wire is CANNOT CHECK, never OK. Pull-ups, the emitter's drive and the receiver's active level
   are not checked, and the OK row says so. A driver pin on a place another turnout uses (one of its
   contacts, say) FAILs double use on both.

   Double use: a driver pin, actuator, switch, contact or foul sensor used twice, within one turnout
   or across turnouts, FAILs. A multi-channel switching part placed once and serving two turnouts
   FAILs too (fail-safe).
6. Power-up: D-204 asks that nothing moves at power-up; NOT CHECKED, said in the row.
7. Frog relay: D-328 asks that the frog relay switches with the points; no frog is modelled yet, so
   NOT CHECKED, said in the row.

Point feedback counts only places whose part is a confirmed contact part, so a controller pin or a
servo pin is not a second switch; the two must be two physical switches, which the model cannot see.
The servo supply switch must be a confirmed switching part (none is confirmed yet, D-527): its
output on the servo's power pin, its input fed by a dc supply output (a switch fed only by another
switch's output is CANNOT CHECK; that path is not followed) and its control input on one controller
output that is no turnout's driver pin. Nothing else may be on the power pin's net or the control
input's net: another output, a board's supply rail or a return pin on either, a second servo on the
switch's output, or a second switch on the control input FAILs (D-579), and the row names the pin. A
resistor, diode or other part that is not followed there is CANNOT CHECK, a pull-down on the control
input included, as the control input's active level is not recorded. A switching part with more than one
supply input, output or control input is CANNOT CHECK until the model records its channels. A place in two roles in one turnout FAILs the double use row. A
placeholder turnout is marked `[placeholder]` in every row.

Feedback contacts must also be on a confirmed contact part. A part counts as a servo, contact or foul
beam part only when `cirkitt_turnout.py` lists it; a chosen model's part is added there first.

Shorts through turnout positions (backlog item 9, SAFETY). A turnout also records `blocks` (the
blocks its routes join). A short found on the layout is a `[[short]]` table in a wiring file, and a
test that found no short is a `[[no_short]]` table. After a fix, add `fixed` (what was done and where it
is recorded) and `retested` (the date a retest of those positions found no short) to the `[[short]]`; it
stays an ERROR until both are there (D-323). An example of the format, not a record of a real fix:

```toml
[[short]]
blocks = ["B5"]
turnouts = { T3 = "closed", T4 = "closed" }
source = "M-15"
fixed = "what was done, and the record of it"
retested = "YYYY-MM-DD"

[[no_short]]
turnouts = { T1 = "closed", T2 = "closed", T3 = "closed", T4 = "thrown" }
source = "the test record"
```

Put the retest of a fixed short in `retested` on the `[[short]]`, not in a `[[no_short]]` that names the
same turnouts and blocks: the two would contradict each other. A fixed `[[short]]` speaks only
for the blocks it lists, and covers nothing in a group that has more turnouts than it names.
`retested` is one real date in quotes, written YYYY-MM-DD and not later than today (UTC); anything else
is refused. While it is missing the short is not fixed, whatever `fixed` says, so work that is only half
done can be written down honestly ("gaps cut, retest to do"). With a `retested` date, `fixed` text that
says there is no fix ("no", "not fixed yet", "TBD", "pending") is refused, and so is a `[[no_short]]`
whose `source` says the test is not done. These checks do not prove a retest or a test: write a date only
for a retest that was done.

`blocks` on a `[[turnout]]` lists every block it joins, the block it sits in included. On the oval
(`kitt/layouts/oval-4x8/README.md`): T1 is B1, B3, B4; T2 is B2, B3, B4; T3 is B2, B5, B6; T4 is B1,
B5, B6. All four then form one group of 16 combinations. Before the rule can read OK, the oval needs:

- four `[[turnout]]` records, T1 to T4, each with at least its three blocks above;
- two `[[short]]` records that name T3 and T4 only, B5 with both closed and B6 with both thrown, each
  with `fixed` and `retested`;
- 16 `[[no_short]]` records, one for each combination of the four turnouts, each naming all four and
  listing no `blocks` (or all six). The combinations with T3 and T4 both closed or both thrown are
  tested after the fix, and B5 and B6 are not left out of them.

With a `[[short]]` or a test missing it reads CANNOT CHECK; with a short not fixed or not retested, ERROR;
a record that names a turnout with no `[[turnout]]` is refused. A wiring file or `kitt-system.toml` with an
unknown table name (`[[shorts]]`) is refused, so a misspelled short is not dropped, and so are two
spellings of one block that differ only by case or spaces.

The ERC's `turnout short` rule reads each `[[short]]` as ERROR until `fixed` and `retested` are recorded,
then OK naming both. An OK does not lift D-323: `supervised_drive.py` keeps its own guard until the owner
records the fix there. These are the M-15 shorts (B5 with T3 and T4 both closed, B6 with both
thrown); each reads CANNOT CHECK until a matching `[[short]]` is recorded. A turnout with no
`blocks`, with one block only, or with a block of the oval's map left out is CANNOT CHECK. Turnouts
that share a block, or are named together in one record, form a group; a record that names only a
turnout with no blocks joins it to the turnouts on the blocks the record lists. For every combination
of a group's positions, every block its turnouts join needs a fixed `[[short]]` that lists it or a
`[[no_short]]`, each naming every turnout of the group, since a test of one turnout alone cannot rule
out a short that two make together; a combination with a block left over is CANNOT CHECK (D-001). While
any short on the group is unfixed, the group row reads ERROR. A `[[no_short]]` that lists `blocks`
covers its positions only when it lists every block the group's turnouts join, less those a fixed
`[[short]]` at the same positions lists; one with no `blocks` covers them all. The group row cannot
read OK while the blocks of one of its turnouts are not fully recorded, or while a turnout that the
oval's map puts on one of its blocks is not recorded. A `[[no_short]]` and a `[[short]]` on the same
positions with a block in common read
CANNOT CHECK. An M-15 short matches only a `[[short]]` with the same positions and block. Records take
`status` like turnouts, and placeholder turnouts and records are marked `[placeholder]` in the rows. Blank text counts as missing,
and a short's blocks must be blocks its turnouts join. The real wiring files record no turnout yet,
so today the rule reads two CANNOT CHECK (the M-15 shorts).

The generic parts `servo-hobby` and `microswitch-spdt` stand in until models are chosen;
`ir-foul-sensor` (TSSP4038) and `ir-foul-emitter` (TSAL6200) are the D-416 pair, generic until their
datasheets are read. None has a rating recorded; anything not from a datasheet is marked UNVERIFIED.
cirKITT only describes the turnout and adds no turnout command path: nothing is sent to hardware
(D-229).

---

## 5. The five panels

All five share one layout: the drawing fills the panel; a side panel shows the selected item's
properties; a table below lists the same items (wires, checks, steps). Clicking in any one selects
in all three, like the System tab's "Go to System" highlight today. Colours and the D-DIN font
follow the rest of KITT LINK (owner decision 2026-12-11); only real terminals stay dark.

### 5.1 Design

**The editor.** A Cairo canvas showing parts as symbols with numbered pins. Two views of the same
model, switchable:

- **Schematic view**: tidy symbols, nets by name (KiCad-style net labels so long runs don't cross
  the page), hierarchical sheets for the full layout (one sheet per board or area; a sheet appears
  as a box on its parent, as in KiCad and Logisim).
- **Board view** (the Cirkit Designer idea): a drawn outline of the real board, e.g. the Mega's
  header rows with every pin label, so "which hole does this wire go in" is answered by looking.
  Hovering a pin shows its name, number, what is wired to it, and what the firmware uses it for.

**Wires.** Each wire has: colour (from a palette of the colours actually bought, plus stripe), AWG
gauge (drop-down 10–30), length, cable/bundle, net, label text, status. The canvas draws each wire
in its real insulation colour and with a line width that grows with the gauge, so a thin wire on a
fat bus stands out. Wire colour convention (`hardware/wiring/README.md`: red/black track power,
yellow/black accessories) is checked: a track or accessory wire in another colour gets a WARN, never a
refusal (9.5, D-334).

**Wire schedule.** The table under the canvas: number, from (device:pin), to, net, colour, AWG,
length, current, status, and the device's stage. It is editable in place and sortable; it is the same data
as the drawing.

**Editing** (developer mode only): place a part from the library; drag from pin to pin to make a
wire; set properties; undo/redo; delete with confirmation. **Electrical rules check (ERC)** runs as
you edit, KiCad-style: two outputs on one net, an input pin with nothing driving it, an open-collector
input with no pull-up (BD20 → Mega without `INPUT_PULLUP`), a power pin on the wrong net, a net with
one end only, a device pin used twice. Saving writes a draft, not the live file (9.1).

**Track.** The layout's own track plan (`diagram.toml`) is shown read-only as a strip; cirKITT adds
feeders, which rail is gapped, BD20 sense loops, and rail length per block. It never redraws or
edits the track plan.

### 5.2 Simulate

Two levels, so useful answers come early and the hard part comes later.

**Level 1: checks (no solver).** Pure arithmetic over the model; each result is OK, WARN, FAIL or
CANNOT CHECK (with the missing fact named). Runs in milliseconds, re-runs on every edit.

| Check | How |
|---|---|
| Wire current | Sum of the loads downstream of the wire (the wiring is a tree per supply) |
| Wire gauge vs current | Compare with a conservative ampacity table for the gauge and bundle size (table and source chosen in 9.5) |
| Voltage drop | I × R, with R = copper Ω/m for the gauge × length × 2 (out and back). Warn and fail thresholds per net kind (9.5; adjustable settings, D-334) |
| PSU budget | Sum of worst-case loads on each supply vs its rating (WARN above the psu_warn_share setting, 80% by default; FAIL above 100%) |
| Board regulator heat and rail back-feed | On a device with `regulator_v` (its own linear regulator, such as the Mega's LD1117S50), for each power link recorded `into = "regulator"`: the input voltage FAILs above the cited `regulator_vin_max` and WARNs outside `regulator_vin_low` to `regulator_vin_high` or below `regulator_v` plus `regulator_dropout_v`; heat = (input volts - output volts) x load against the recorded safe dissipation `regulator_w`, WARN above the regulator_warn_share setting (50% by default) and WARN, never FAIL, over 100% (R-08); the load WARNs above `regulator_a`. Each supply recorded `into = "usb"` or `"5v"` FAILs outside `regulator_v` +/- the rail_v_tolerance_pct setting. Back-feed WARNs: two or more supplies other than the Pi on the rail, a 5V-pin supply beside a regulator feed, two regulator feeds. USB beside a regulator feed is OK (the board switches USB out). With the Raspberry Pi on the rail beside another rail supply the row reads NOT CHECKED, since the ERC's D-267 Pi USB VBUS rule covers back-feed into the Pi. A missing fact or `into` reads CANNOT CHECK |
| PSU vs booster trip | A CSB1 supply rated below the trip current (about 5 A) means a short may never trip it: warn unless the trip limit was lowered to about 90% of the supply (DCC-EX guidance). Every booster output on one supply is added at its trip current, with the supply's other loads: over the rating is WARN, a missing trip, draw or net is CANNOT CHECK. The trips of a booster behind a second supply are not converted to the first, so an output whose supply is itself fed by another supply, at any depth, is CANNOT CHECK, naming every upper supply (compare it by hand); a rated source on an ac link counts as one, unrated mains does not (record no `supply_v` or `supply_a` on the mains). A known overload still reads WARN |
| USB isolator (SAFETY, D-327, D-451, D-267) | A Pi USB path to an EX-CSB1 or a Mega with no isolator part in its wires is an ERROR; any path from the Pi to one in `kitt-system.toml`, straight or through any other device (a hub, an adapter, a CAN gateway), is CANNOT CHECK until an isolator is recorded in it: a device of its own, known by its part id (`part`, or the part it is placed as) and status `known`, never by its title, and not while it or one of its links is a placeholder, it joins more than two devices, or its title or spec says "not fitted", "removed" or the like (notes are not read). A board, a Pi or a track section by any recorded fact, or one named as such, never counts as an isolator, whatever its part id. The row names the reason, a part id that looks mistyped included. Then the row is NOT CHECKED, never OK, and CANNOT CHECK while no Pi is recorded beyond it. A USB link into a board from a device that is no isolator, no supply feeding it and not behind an isolator from a known Pi is CANNOT CHECK too, since it may be the Pi under another name. Not seen: such a Pi on a link that does not say USB, on the board's side of an isolator, or recorded as a supply with only a power link. Wires drawn through an isolator part are OK (CANNOT CHECK while the isolator or a wire on it is `planned`), which says nothing of its rating, whether it is fitted, or a 0 V wire around it; one isolator for two boards is a WARN there (`cirkitt_usb.py`) |
| RailSync (D-440) | Two or more EX-CSB1 that feed track with their RailSync input open: WARN, since only one can be the command station |
| Fuse coordination | Each fuse below the smallest wire it protects can carry; above the normal load |
| Short-circuit "quarter test", predicted | Loop resistance from booster to the farthest point of each block; predicted short current must be at least twice the CSB1's trip current, or a short at that spot may not trip it. Cross-checked against Gartner's measured feeder limits (2.9), because Ohm's law alone is optimistic |
| DCC wiring faults (as built) | Each DCC link is checked over its group: every node joined to it by power links tagged `dcc` or with no net, link direction ignored. The group passes a device with its own supply terminal (sensor, controller or output board) over DCC links only, and stops at a booster (DCC links out, none in, not a track section). Two or more booster outputs in a group FAIL every DCC link in it. A power link of another net (dc, ac or logic) into or out of any node of the group with a DCC link FAILs those links, and its own "net" row FAILs, per link and per wire; its drop is not graded against a supply above the DCC link. Outputs are told apart by the recorded `output` terminal with `trip_a`, never by the link name: with no `output` recorded each booster output link is its own output, so a bus fed twice from one output needs `output` on both links. A device with its own supply terminal with a DCC link and a supply on one node reads CANNOT CHECK until that terminal is modelled as its own node, and so does a DCC-fed supply with `supply_v` (a rectifier or regulator, not a track section) feeding another net out; a track section has no such terminal, so it FAILs. A power link with no net anywhere in the group makes the trip rows CANNOT CHECK, naming that link. A feeder chain that does not start at a booster, or a DCC link from a track section with no DCC in into another device, is taken as recorded the wrong way round: the trip, short and drop rows read CANNOT CHECK, naming the link to re-record (a drop that already FAILs over the known chains stays FAIL). A booster is a device recorded `dcc_source = true`, whatever its link directions (every DCC link at it counts as its output; its DCC signal input is a logic link); `false` is never one. Unset, a device that is not a track section with DCC links out and none in is a booster, and one with a DCC link in (a detector, a hub, a booster recorded backwards) makes its group's trip, short and drop rows CANNOT CHECK, naming `dcc_source` on it; so does a device recorded `false` with DCC links out and none in, which contradicts itself. A feeder chain up from any DCC link in the group that does not reach a booster is named on every link of the group. A DCC link between two boosters is an output of each (FAIL); the other DCC links out of either read CANNOT CHECK until their `output` is recorded. A link of another kind with net `dcc`, `dc` or `ac` at a track section or a non-booster device of the group makes the group's trip, short and drop rows CANNOT CHECK, naming its kind and so does one out of a booster at the group's edge onto a track or a non-booster device (a booster's signal input, from another booster or from the rails, is not affected). A booster with another DCC link, in or out, in a group fed by more than one output or with any fault or fact of its own to record (unless the two links record different `output` values; values compare without case or extra spaces), or an untagged power link in or out of it, makes its DCC links CANNOT CHECK. A DCC wire whose known trip already exceeds its gauge stays FAIL, with the missing facts listed |
| Resistor | Power I²R vs rating, derated to 50% |
| LED | I = (V − Vf) / R vs the LED's If and the driving pin's limit |
| Board pin limits | Mega: per-pin and per-port current; total 5 V draw from the Pi's USB ports. Nothing is wired to the Pi header (D-267). The Pi connects to other boards only through its USB-A host ports (J5 and a USB-to-serial adapter, D-333); a USB-A pin joins only a USB device port of another part (its single `USB` port pin, or a hub's `USB_UP`), never a hub's downstream port, another host, a VBUS pin or a supply pin (power_out or a `[[drives]]` plus), and joins only one device. Its USB-C port is its own power input only, from its own supply, never data: a data use would make the Pi a USB device, against D-553. PWR_IN takes only the plus pin of a dc `[[drives]]` port of 4.75 to 5.25 V on a Pi supply part, and GND only that port's minus, on the same part (one supply on PWR_IN); pins are compared by conductor (a supply's bridged VBUS or GND pins are one), and PWR_IN and GND take the plus and minus of one 5 V port (two 5 V ports, a split rail or a stacked supply are refused). With a supply on PWR_IN or on the Pi's GND net, every wired conductor of that supply is its 5 V plus on PWR_IN or the minus of a 5 V port, on the Pi's GND net, whose plus is on PWR_IN or unwired; anything else (the lower minus of a stacked supply, a second port's minus) is refused wherever it is wired. For every drives port of the supply, whatever its voltage: a plus on PWR_IN has its minus on the Pi's GND net or unwired, a minus on the GND net has its plus on PWR_IN or unwired, and a split rail's COM on the GND net has its other rail unwired. A listed accessory has wires only on its table pins (an RTC battery's BAT_NEG wired anywhere is refused), and any part's drives port whose plus is on a Pi pin has its minus, if wired, on the Pi's GND net. Inside a listed supply or accessory, a source pin (power_out or a drives port pin) reached through its bridges is checked like any other pin, apart from the accessory's own table pins and the supply's 5 V port. The fan, NVMe base and RTC battery connect only to their own accessory parts, pin by pin (FAN_5V to the cooler's FAN_5V, and so on). Every other pin on such a net, through other wires and bridges (followed to the end), must be allowed there; a net other than ground must hold only one Pi conductor (pins the Pi part bridges, such as PCIE_5V_1 and PCIE_5V_2, are one), so a jumper on the accessory side is refused. Pi boards, supplies and accessories are named by exact part id in tables in `cirkitt_erc.py` (the parts library has no field for this); a part id that looks like a Pi or a Pi accessory but is in no table is an ERROR until it is added to one (D-001); the pattern, matched in lower case with `_` read as `-`, catches ids such as `RPi-5`, `raspi-5`, `pi-5`, `cm5`, `raspberry-pi5`, `raspberrypi-4b` and `compute-module-5`; a Pico board itself (`raspberry-pico`, `rpi-pico`, `raspberry-pi-pico-w`) is not caught. A HAT on J8 counts as a wire to Pi header pins. Anything else is an ERC ERROR; the draft editor refuses a change that adds one, even to a draft already holding one, and will not export a draft holding one. A device on a Pi USB path (through hubs) with no USB isolator part between (exact id table `USB_ISOLATOR_IDS`, today `adafruit-usb-isolator-2107`, no part file yet) shares the Pi's ground through the cable: its GND pins are on the Pi ground for this check, so a drives port with two conductors on that ground (a supply across two USB grounds) or a dcc pin on it (a track output) is an ERROR. No supply or accessory part file exists yet, so every wire on PWR_IN, GND, FAN, J20 or RTC_BAT reads ERROR until one is added |
| Logic levels | open collector without pull-up (a BD20 output needs `INPUT_PULLUP` or 10 kΩ to 5 V) |
| Block detection | BD20 turns vs the booster size it allows; long blocks flagged for a desensitising resistor; bus twist rate noted where detection is used |
| Pin table and firmware | Wire's board pin = pin table = sketch constant (the 22/23 vs 31–33 gap above) |

Worked example on today's facts (track-power lamp, if the 220 Ω and 5 V figures are right): a red LED
with Vf ≈ 2.0 V draws (5 − 2.0) / 220 ≈ 13.6 mA. That is under the Mega's recommended 20 mA per pin;
the resistor dissipates about 41 mW, well inside a ¼ W part. Vf is not recorded, so today the
check would say "OK if Vf is 1.8–3.2 V" and ask for the LED's part number.

**Level 2: circuit simulation, Falstad-style.** A small circuit solver of KITT's own (section 6.2)
runs a selected part of the design: a supply, its wires, its loads. On the canvas:

- **Animated current**: dots move along each wire at a speed that grows with the current (log scale,
  so 5 mA and 3 A are both visible), in the direction of conventional current. A speed slider, and a
  pause.
- **Colour mode** (toggle): *insulation* (the recorded or planned insulation colours) · *voltage* (Falstad: green for
  positive, red for negative, grey near 0 V, shading by level) · *current* (thickness and heat
  colour vs the gauge's rating: a wire near its limit glows amber, over it red) · *logic* (Logisim:
  bright green high, dark green low, blue floating, red conflict).
- **Virtual oscilloscope**: a strip of scope panels along the bottom, Falstad-style. Pick any wire or
  pin and "add to scope". Each panel plots voltage, current or power against time, several traces per
  panel, with time/div and volts/div, auto or manual scale, min/max readout, cursors with Δt and ΔV
  (the LTspice viewer idea), a trigger (rising edge, level), and X–Y mode. Panels can be stacked or
  combined.
- **DCC track waveform**: a DCC signal source generates real packets bit by bit to the NMRA timing
  (one half-bit 58 µs, zero half-bit ≥ 100 µs, preamble, address, data, error byte). The scope shows
  the square wave at the booster and at any point on the track, through the bus, feeder and rail
  resistance (and their inductance, roughly), with a loco modelled as a load. Practical uses: see the
  voltage at the far end of the layout under load; see that a dirty or long feeder lowers the
  amplitude; show why a far-away short may not trip. A packet decoder under the trace labels each
  packet ("speed 28 to loco 6313"). What it does **not** do: model a decoder's motor, RailCom, or
  real ringing exactly; those need measured values and are out of scope.

**Scenarios.** "All locos running", "one loco stalled", "short at the far end of B3", "servo stall",
"PSU at 80%": named sets of loads saved with the design, so the same check can be re-run after a
change.

### 5.3 Build

Everything here is generated from the design and written to files; nothing is typed twice.

- **Wire list** (CSV and printable PDF): one row per wire, sorted by area, then by cable.
- **Cut list**: total length per gauge and colour, plus a slack allowance, for shopping.
- **Labels**: a printable sheet with one label per wire end ("W012 · CSB1 A+ → BUS1-1"), sized for
  the labels the owner actually uses (9.6), and cable tags per cable.
- **BOM**: parts with quantity, part number, supplier, datasheet; replaces `hardware/bom/parts.csv`.
- **Netlist**: a plain text netlist of KITT's own; later a KiCad netlist and `.kicad_sch` export.
- **Build progress**: tick wires off as they are installed; this sets `status = "known"` on a
  placeholder or planned wire, and a device's stage to `installed`. Only Test moves a stage past `installed`.
- **Drawings for the binder**: power and logic schematics, per-board views and the wire list as one
  PDF, through pycairo's PDF surface (no new package).

### 5.4 Test

Test proves the real layout matches the design. It is the admin wizard `docs/commissioning.md`
promises, extended from sensors to wires and voltages. Every step is generated from the design, so
a new wire gets a test step without anyone writing one.

Step kinds, all **passive**: a person does something, KITT watches or the person types a reading.

| Step | Person does | KITT checks |
|---|---|---|
| Sensor at its block (owner requirement) | Puts a loco or resistor wheelset on one block | Only that block's detector changes, within 2 s, at both ends and the middle (as `docs/commissioning.md`) |
| RFID reader | Passes a tagged loco over it | One `TAG` line, the right tag, from the right reader |
| Continuity | Power off. Meters the wire end to end | Typed value vs expected R from gauge × length; flags open or high |
| No short | Power off. Meters between nets that must not touch | Typed value must be open |
| Voltage | Power on (only where the step says, with the usual live-test rules). Meters a node | Typed value vs the simulated value at that node, ± tolerance |
| Rail resistance | Meters a known length of rail | Stores Ω/m for the rail; Simulate uses it from then on |
| Track current | Runs a known loco on the test track (via the existing lap process, not cirKITT) | CSB1-reported mA vs the scenario's predicted current |
| Short trip ("quarter test") | Lays a coin across the rails at the step's point, with the e-stop rules for that layout | CSB1 reports the short and cuts that track within its trip time |

A passing step moves the device's stage from `installed` to `tested` in the device inventory, with
the date and the evidence (4.5); the owner's confirmation moves it to `confirmed`. For a detector it
also writes `commissioned`/`date` in the layout's `occupancy.toml`, which the occupancy engine reads;
a cross-check flags a detector whose two records disagree. Results and readings also go to
`services/data/cirkitt_tests.jsonl` on the Pi (not in git, like lap logs). A wiring change on a
tested or confirmed device takes it back to `installed`, as `docs/commissioning.md` already asks for
sensors.

**Commanded steps** (KITT itself switches something, e.g. lights a lamp, moves a servo, turns track
power on): **none are planned.** If one is ever wanted, it is a separate proposal with its own owner
approval, it never runs in the viewer process, and it goes through the port's owner (`mega_feed`,
or a lap-style process) with the same checklist/ON/GO gates the lap uses. The Test panel would only
start that process and watch, as the Test & routes tab does with the lap terminal today.

### 5.5 LIVE

The design drawn with real readings, **read only**, from the same sources KITT LINK already reads
(taps and usbmon). No new device is opened.

- Devices coloured by `live_health()` as on the System page. What is planned or a placeholder never reads OK (4.1).
- Track feeds coloured and annotated with the CSB1's reported current (mA) and alerts; the predicted
  current for the running scenario is shown beside it, so "measured 1.9 A, predicted 0.6 A" is
  obvious.
- Each detector's sense loop and logic wire shows OCCUPIED/CLEAR with the reading's age; a stale
  reading is greyed with its age, never shown as current.
- RFID: the last tag and its age on the reader.
- **LIVE scope**: the same scope panels, but plotting readings over time (seconds to hours): track
  current, occupancy, power state. Clearly labelled "reported readings, not an oscilloscope": the
  CSB1 and Mega report at most about once a second, so no waveform can be shown live. A real live
  DCC waveform would need extra hardware (a DCC sniffer or USB scope, 9.7).
- **Compare**: highlights where LIVE disagrees with the design (a detector that reports but is not
  in the design; a track current with no loco expected; a board that should be there and isn't).
- Replay: LIVE can run on a recorded `.jsonl` log (KITT LINK's `ReplaySource`) for troubleshooting
  after the fact.

LIVE is not a safety device, the same as KITT LINK (CLAUDE.md): it never decides that power is off.

LIVE shows no JMRI or EX-WebThrottle state: both are being removed from KITT. DecoderPro stays on
the Pi only as a decoder programming tool and has no place in LIVE.

---

## 6. Architecture: simulation, drawing, performance

### 6.1 Modules

All new modules go in `services/pi_services/`, are standard library only (the GUI one uses GTK3 and
pycairo), and are covered by `CirkittStaticSafetyTests` (`tests/unit/test_cirkitt_checks.py`): the
viewer's own static safety tests (`tests/unit/test_link_monitor.py`) run over every cirKITT module, so
none of them can import a serial module or a command path, or open a device.

| Module | Job | GUI? |
|---|---|---|
| `cirkitt_wire.py` | Gauge tables: diameter, Ω/m, ampacity, bundle derating | No |
| `cirkitt_checks.py` | Link-level checks: gauge, voltage drop, short trip, fuses, LEDs, supplies | No |
| `cirkitt_model.py` | Parts library and wiring files: places, wires, nets (read only) | No |
| `cirkitt_erc.py` | Electrical rules check over the nets; wires against the links they detail | No |
| `cirkitt_turnout.py` | Turnout driver checks: driver, point feedback, actuator power, foul sensor, wiring, double use, power-up, frog relay (4.6) | No |
| `cirkitt_inventory.py` | Cross-checks with the device inventory (`kitt_inventory.py`) and `occupancy.toml` | No |
| `cirkitt_wirechecks.py` | Per-wire gauge, voltage drop, terminal gauges, colour note; "as planned" on planned wires | No |
| `cirkitt_scene.py` | Where the Design drawing puts boxes, pins, wires and labels so that none overlap; hit-testing | No |
| `cirkitt_build.py` | Wire list, cut list, labels, BOM, netlist | No |
| `cirkitt_toml.py`, `cirkitt_edit.py` | TOML writer; the draft editor with undo, save, patch export | No |
| `cirkitt_mna.py` | The circuit solver (6.2) | No |
| `cirkitt_gui.py`, `cirkitt_editor_gui.py` | The tab, and the editor's toolbar and dialogs | Yes |

Also built (one PR each): `cirkitt_scope.py` (scope traces, trigger and readouts; cursors not yet),
`cirkitt_dcc.py` (DCC packets to a waveform, and the decoder under the scope trace),
`cirkitt_live.py` (LIVE readings onto the model) and `cirkitt_test.py` (Test steps and results).

Each text-only module has a command line (`python3 -m services.pi_services.cirkitt_checks`) and unit
tests, as `link_system` does today. `link_monitor_gui.py` only gains one call that adds the tab when
the permission model allows it.

### 6.2 Simulation approach

**Level 1** is arithmetic (5.2): no solver, instant.

**Level 2** is KITT's own **modified nodal analysis (MNA)** solver, written from the textbook method
(not from Falstad's or any other GPL code): each element "stamps" its conductances and sources into a
matrix, and solving the matrix gives every node voltage and source current.

- Elements: resistor, voltage and current source, wire (a resistor from gauge × length), switch,
  fuse (a switch that opens above its rating for longer than its curve allows), diode and LED
  (Newton–Raphson iteration), capacitor and inductor (trapezoidal companion models), H-bridge as four
  switches driven by the DCC source, a loco as a current sink, a decoder/servo as a scenario load.
- **Speed.** KITT's circuits are small: tens of nodes for a board, low hundreds for the full layout's
  power tree. For linear circuits the matrix is factorised once and each timestep is only a
  back-substitution (n² operations, about 10,000 for 100 nodes). A sparse, tree-ordered matrix keeps
  it smaller still. In pure Python that is roughly 1–5 ms per step for 100 nodes.
- **DCC transients** need small timesteps (about 2 µs) over many packets, so they run on a reduced
  model: the booster, the path to the point being scoped, and the lumped rest of the load (10–20
  nodes), which is fast enough to fill the scope in well under a second.
- **Runs off the GUI thread.** As built, the scope's Run starts a worker thread and stays disabled
  until the result is back, so a long run (a 20 ms DCC window is many steps) never freezes the window.
  The DC solve behind Animate is still on the GTK thread; it is one operating point, quick on today's
  files. A separate worker process (`multiprocessing`, stdlib) remains the step up if drawing ever
  stutters while the solver shares the GIL.
- **ngspice** is not needed for any of the above. It stays a possible later extra for SPICE-model
  accuracy, proposed to the owner only if a real need appears (9.8).

### 6.3 Drawing in GTK3

The existing tabs draw SVG into an image (`PlanView`). cirKITT needs interaction and animation, so
it uses a `Gtk.DrawingArea` with Cairo directly:

- A **static layer** (parts, wires, labels) is drawn once into an off-screen Cairo surface and
  re-drawn only when the design, zoom or colour mode changes.
- A **dynamic layer** (current dots, glowing wires, LIVE values) is drawn on top each frame.
- Animation at up to 30 frames per second, and only while the tab is visible and the simulation is
  running; LIVE redraws only when a reading changes (at most a few times a second).
- Zoom and pan with the mouse wheel and drag; hit-testing for pins and wires uses a simple spatial
  grid, so clicking stays instant with thousands of wire segments.
- The scope is its own `DrawingArea` per panel.
- SVG and PDF output (Build, and the existing drawings) use the same drawing code with a Cairo SVG
  or PDF surface, so what is printed is what is on screen.

### 6.4 Performance on the Pi 5

The Pi 5 (4 cores, 16 GB here) runs KITT's services and KITT LINK already. Budgets for cirKITT:

| Item | Budget |
|---|---|
| Level 1 checks, full layout | under 50 ms, on every edit |
| Static layer redraw, full layout | under 100 ms, only on change |
| Animation frame (dots + overlay) | under 10 ms at 30 fps; drops to 15 fps by itself if slower |
| Simulation worker | one core at most, paused when the tab is hidden |
| Memory | scope buffers capped (e.g. 100,000 points per trace) |

If a budget is missed on the full layout, the fall-backs are: animate only the selected sheet, lower
the frame rate, and simulate only the selected net.

---

## 7. Safety boundaries and who sees what

| Panel | Reads | Writes | Hardware | Needs |
|---|---|---|---|---|
| Design, viewing | Model | Nothing | None | Developer mode (the tab); read-only view of gauges and colours could also appear in the existing System tab for everyone (9.3) |
| Design, editing | Model | A draft of the model (9.1) | None | Developer mode |
| Simulate | Model | Saved scenarios (in the draft) | None | Developer mode; check *results* (warnings) could appear read-only in the System tab for everyone (9.3) |
| Build | Model | Export files the person chooses | None | Developer mode |
| Test, passive steps | Model, LIVE readings, typed readings | stage (`tested`, `confirmed`) in `inventory.toml`, `commissioned` in `occupancy.toml`, a results log | None: a person does the action | Developer mode. The live-test rules still apply to the person (test track: one person; full layout: two people and the e-stop) |
| Test, commanded steps | — | — | Would command hardware | **Not planned.** Each one a separate design, separate owner approval, a separate process through the port's owner, never the viewer |
| LIVE | Taps, usbmon, logs | Nothing | Reads only, as KITT LINK does today | Developer mode (the tab); could be admin or normal mode later (9.3) |

What never changes, in any mode:

- The viewer import ban holds for every cirKITT module (`CirkittStaticSafetyTests`, the same tests as
  `VIEWER_MODULES`): no `serial`, no `dccex_serial` except its `parse_*` parsers, no dispatcher, no
  lap scheduler, no `send_command`.
- No serial port is opened. LIVE uses only what KITT LINK already reads.
- Simulate and Build results are advice. They never arm, unlock or allow anything in the
  dispatcher, the throttle or the occupancy engine.
- Only Test's passive steps can move a device to `tested` or `confirmed`, or mark a detector
  `commissioned`, and only after a person has done the step and KITT has seen the expected result.

cirKITT needs three permissions, and no hardware permission at all. They are rows in
`docs/permission-modes.md` (PR 55), all at developer level, and the tab is shown only while
developer mode is on (`kitt_admin.py`, the `dev` command; `link_admin.py`), with no check of its own
(C49, PR 252). `kitt_modes.py`, named in the earlier design, does not exist:

| Row | Permission | Level | cirKITT panels |
|---|---|---|---|
| X10 | See the cirKITT Designer tab | Developer | All five |
| X11 | Edit the wiring model (`hardware/wiring/*.toml`, `hardware/parts/*.toml`), saved as a draft for a PR | Developer | Design (editing), Build (progress ticks), Simulate (saved scenarios) |
| X12 | Record passive commissioning results (a device's stage in `inventory.toml`; `commissioned` and date in `occupancy.toml`) | Developer, with a strict audit line: if the line cannot be written, the result is not recorded | Test |

**Decided by the owner, 2026-12-11 (D15 in `docs/permission-modes.md`):** recording commissioning
results is developer mode, with a strict audit line, because a commissioned detector is trusted to
say CLEAR, which lets automation use the block. X10 and X11 are developer mode too.

---

## 8. Phased plan in small PRs

Each PR is small, has unit tests, and leaves KITT working. Phases 1–2 have no GUI, so they do not
collide with the sessions restyling `link_monitor_gui.py`.

| # | PR | What it delivers | GUI? |
|---|---|---|---|
| 1 | **Gauge and load checks over today's file** | Optional `awg`, `colour`, `length_m`, `current_a`, `fuse_a` on links; ratings on supplies; `cirkitt_wire.py` tables; `cirkitt_checks.py` level 1 checks with CLI report. On today's file it mostly says "cannot check", which becomes the list of facts to measure | No |
| 2 | **Parts, pins, wires, nets** | `schema_version` stays 1 (every addition optional), `include`d wiring files, `hardware/parts/` with the first parts, pin-level `[[wires]]` for the test track, and the ERC. The pin table and firmware cross-check went to the device inventory (4.5) | No |
| 3 | **The tab, read-only** | cirKITT Designer tab behind developer mode; Design canvas (view, zoom, select), wire schedule, Simulate check list | Yes |
| 4 | **Build outputs** | Wire list, cut list, labels, BOM, netlist, binder PDF | Small |
| 5 | **LIVE** | Overlay from `MonitorState`/`SensorBook`, compare, replay, LIVE scope of readings | Yes |
| 6 | **Solver and animation** | `cirkitt_mna.py` (DC and slow transients), animated dots, colour modes, scope panels | Yes |
| 7 | **DCC waveform** | `cirkitt_dcc.py`, reduced-model transients, packet decoder under the trace | Yes |
| 8 | **Editing** | Place, wire, edit, undo, ERC as you type, save to draft, export patch (9.1) | Yes |
| 9 | **Test, passive** | Steps generated from the design, typed readings, stage and `commissioned`, results log | Yes |
| 10+ | **Later** | KiCad netlist and `.kicad_sch` export; PCB view and traces; optional ngspice; any commanded test step, each approved separately | — |

The smallest useful first step is PR 1. It needs no decision except approval of this design.

### 8.1 Releasing a version (owner rules, 2026-12-12)

KITT LINK versions are numbered by era, `vERA.MAJOR`: era 1 the read-only Link Monitor, 2 the
multi-tab app, 3 operations and admin mode, 4 driving trains. Anything that newly lets KITT LINK or
its tools send commands starts a new era; a new tab, feature or visible layout change bumps the
second number; small fixes get no version.

Our Asian mom (the watcher session) decides every version number and makes the tag, the
`run-vX.Y` worktree and the desktop icon. cirKITT sessions never make them. When a cirKITT PR is
merged into GitHub `main`, the session that built it sends Mom the PR number and one line on what
changed.

For cirKITT, that means:

- PRs that change KITT LINK's window (steps 3 to 9, and later GUI work such as the PCB view) are
  major changes within the current era.
- Text-only PRs (steps 1 and 2, text-only exports) are not KITT LINK releases on their own.
- A Test-panel step that ever commands hardware would start a **new era**, on top of needing its
  own owner approval (5.4, section 7). None is planned.

---

## 9. Decisions for the owner

Each question has a recommendation. Only 9.1 to 9.3 matter before PR 3; PR 1 needs only approval
of this design. Where commissioning results are recorded is already decided: developer mode (D15
in `docs/permission-modes.md`, 2026-12-11).

**9.1 Where do Design's edits go?** *Settled as built (the editor, owner-approved PR 79):*
KITT LINK runs from a clean worktree of merged code (`run-main`, or a versioned `run-vX.Y`, 8.1),
which must stay a clean copy of what was merged (CLAUDE.md). So cirKITT keeps edits as a **draft on
the Pi** in `services/data/cirkitt/draft/` (gitignored); LIVE and System keep showing the
committed model, and Build will not export from a draft. **Export patch** writes the change as a
`.patch` outside every git working tree (it offers `~/cirkitt-patches/`); a person applies it in a
worktree and opens a pull request like any other. cirKITT never writes the repository's files,
commits or pushes.

**9.2 One pin table or two?** *Settled 2026-12-12 with the device inventory session (4.5):* one
pin table, the inventory's `hardware/wiring/inventory.toml`. It replaces `docs/sensor-pins.md`'s
`pins.toml`, and its checker applies the sensor-pins rules (reserved pins, duplicates, wrong type,
firmware must match). cirKITT's wires are the copper and are checked against it.

**9.3 Who sees what?**
*Recommendation:* the **cirKITT Designer tab is developer mode only**, all five panels. In
**normal mode**, the existing System tab gains read-only gauge, colour and length columns and a
count of Simulate warnings, because it costs nothing and helps anyone troubleshooting. LIVE could
move to admin or normal mode later, once it has proved itself. (How developer mode is entered is
set in `docs/permission-modes.md`, PR 55.)

**9.4 Units.**
*Recommendation:* store metres; **show feet and inches first, metres in brackets**, since
model-railway wiring guidance and track lengths are mostly in feet. A setting can flip it.

**9.5 How strict are the gauge checks?**
*Recommendation:* warn, don't block. Wire current: **WARN above the gauge's lower rating, FAIL above its
higher rating** (2.9; 60 °C / 75 °C for 10 to 14 AWG, confined / free air for 22 to 28 AWG), derated for
the bundle recorded. A link's `bundle` counts every wire with load current run together, its own
out-and-back pair included: 2 or fewer is the pair alone, not derated on the NEC and chassis rows (their
values allow for it) and derated to 94 % on an UNVERIFIED row (16, 18, 20, 30 AWG; D-001). Voltage drop: **WARN above 3%** of the
supply on power nets, **FAIL above 5%**; on the DCC bus at the booster's full trip current, **WARN
above 0.5 V, FAIL above 1 V**. Short-circuit check: predicted short current must be **at least twice
the CSB1 trip current** at every point (Ohm's law alone is optimistic). Wire colours: keep
`hardware/wiring/README.md`'s convention (red/black track, yellow/black accessories) and only warn
on a mismatch.

*Decided (D-334, Q-097):* these thresholds are **adjustable settings with recommended ranges**, not
fixed values. The values above are the defaults. The settings, their ranges and which end of each
range is stricter are the `SETTINGS` table in `services/pi_services/cirkitt_checks.py`; the owner
approved the ranges (D-557) and the loose-side hard limits (D-578). Changed values go in a `[settings]`
table in `hardware/wiring/cirkitt-settings.toml` (or the file given with `--settings`). A value
outside its recommended range on the strict side is used and flagged as a WARN on every report; on
the loose side the end of the range is the hard limit, so a looser value is refused (D-578); a value outside its hard limits,
an unknown name or a code limit is refused. Values in the file merge with the defaults, and each WARN
value must not exceed its FAIL value, so tightening a FAIL value below its default WARN needs the WARN
value set too. The per-wire limits are half the link limits. Fixed, not
settings, because they are code limits: the NEC 240.4(D) ceilings, the NEC adjustment factors, the wire
table and the wiring-fault rules. cirKITT stays advice only.

*Not yet approved (#257, regulator check):* three settings are UNVERIFIED (D-527) and for the owner's
approval (D-334); D-557 and D-578 do not cover them yet. `regulator_warn_share` (default 0.5, range 0.25
to 0.75, hard limits 0.05 to 0.75): a regulator dissipating more than this share of `regulator_w` WARNs.
`regulator_example_v` (default 9 V, range 7 to 12 V, the Mega's recommended VIN; hard limits 6 to 15 V,
15 V the LD1117's absolute maximum input): the lower input worked out in the advice, no verdict uses it.
`rail_v_tolerance_pct` (default 5%, range 2 to 10%, hard limits 0.5 to 10%): a supply on a board's 5 V
rail further than this from `regulator_v` FAILs.

**9.6 Labels.**
Which labels do you use (printer and label size), if any? *Recommendation:* start with a plain
A4/Letter sheet of cut-out labels, and add your label printer's size when you tell me what it is.

**9.7 Real waveform capture later?**
The CSB1 and Mega report about once a second, so LIVE cannot show a true DCC waveform.
*Recommendation:* **not now.** After PR 7, decide whether to add an opto-isolated DCC sniffer (read
only, decodes packets into a Mega input) or a small USB scope used through sigrok (an external
program). Either needs your approval as new hardware.

**9.8 External simulators.**
*Recommendation:* **none.** KITT's own solver covers the checks, the animation and the DCC
waveform. ngspice (BSD-licensed core, packaged for this Pi's Debian trixie) stays a possible extra you could approve later
if SPICE-model accuracy is ever needed. Falstad and Logisim-evolution are GPL; cirKITT may offer
"export to Falstad" (a text file) but never bundles their code. No package install is needed for
any phase in section 8.

**9.9 Commanded test steps.**
*Recommendation:* **none** in this plan. Every Test step is passive: a person acts, KITT watches or
the person types a meter reading. If you ever want KITT itself to switch something during a test, it
comes as its own proposal for your approval.

**9.10 Go ahead with PR 1?**
*Recommendation:* yes: gauge and load checks over `kitt-system.toml`, text only, no GUI. The result
is a list of facts to measure on the test track (gauges, lengths, PSU ratings).
