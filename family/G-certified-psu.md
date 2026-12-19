# G-certified-psu: Certified power supply shortlist

| Field | Value |
|---|---|
| Task id | `G-certified-psu` |
| Title | Certified power supply shortlist: Canadian-certified supplies for the control enclosure, with ratings and links, confirm-first |
| State | up for grabs, not started. Interim packet: the owner questions are not yet consolidated (Phase 1 plan section 6). Coordinate with Ron's `R-protection-study` and Q-012 before finishing |
| Proposed assignee | up for grabs |
| Items covered | Mom-era hand-off "Certified power supply shortlist" (up for grabs 2026-12-13, `history/mom-dashboard-2026-12-13.md`, Hand-offs; handbook section 4b: "cUL/CSA-marked supplies for the enclosure (Pi, CSB1, Mega, 5 V lights/servos) with ratings and links, confirm-first"); question 7 of `POWER.md` on branch `feature/control-enclosure` ("should the Datasheets session propose certified ones?") |
| Kind | research and docs only; no hardware, no buying, no mains work |
| Last checkpoint | 2026-12-19 (Ron) |

## 1. Goal and done means

Goal: a shortlist the owner can buy from once Q-011 and Q-012 are decided: for each load, one or two
certified plug-in supplies (or desktop bricks with a C14 inlet), with the certification mark checked at
its source, the ratings that matter, the price in $CAD and a Canadian link. Nothing is bought.

The doc covers:

1. **Loads.** One row per load with its need and source: replacement EX-CSB1 track supply (DCC-EX 12 to
   25 V, "4 A or more", 14 to 16 V for HO, per `hardware/parts/ex-csb1.toml` on PR #123), replacement
   Pi 5 (5.1 V 5 A USB-C), the Mega (9 V suits its regulator better than 12 V, PR #123
   `docs/hardware-reference.md:104-114`), the 5 V LED drivers and servos (servo stall currents unknown:
   state the assumption), enclosure fans (12 V), powered USB hubs if any, and the later hut and lift
   supplies as a note only.
2. **Candidates per load** (one or two each): maker and model, output, plug, efficiency level if marked,
   operating temperature and derating, size, the certification mark and where it was confirmed (the
   maker's datasheet, and the certifier's own listing where it can be found; a retailer's page alone is
   "to confirm"), price in $CAD, Canadian stockist link, date read.
3. **Earthing class.** For each candidate: Class I (3-prong, earthed) or Class II (2-prong), and
   whether the DC 0 V is tied to earth. The fault of 2026-12-15 had an unknown current path (D-206,
   Q-041); the HDMI display is the likely return path to earth (`family/H6-check-connected-equipment.md`).
   Ron's protection study decides what is wanted. This shortlist records the facts so the study can use
   them; where the study's answer would change the pick, give one candidate of each kind.
4. **Power bar and branch fuses.** Candidates for the grounded power bar with its own switch and breaker
   (`POWER.md:46-49`), and for low-voltage branch fuses or holders sized to each lead. GFCI devices and
   USB isolators belong to the protection study (Q-011): list them only if Ron asks.
5. **Option fit.** Which candidates fit `POWER.md` option 4 (certified plug-in products, no custom mains
   wiring) and what would change under another option. Option 4 itself is Q-012, not decided.
6. **Open facts and owner questions**, each with its Q-id or marked new.

Done means:

- A PR against `main` from your branch adding `docs/power-supply-shortlist.md` and one index line in
  `docs/README.md`.
- No code; no change to `inventory.toml`, `POWER.md` or any part file. Run
  `python -m unittest discover -s tests -p "test_*.py"` anyway and report the result.
- No code or standard is cited without its edition; if the edition that applies is not known, say
  "edition to confirm" and add it to the owner questions (the same rule as `family/R-protection-study.md`).
- Before you mark the PR ready, read `family/R-protection-study.md` and the dashboard answers for Q-011
  and Q-012 again, and align the doc with whatever they say by then.
- PR description and dashboard card as in section 10, plus a short summary on your card that Ron can use
  in the protection study.

## 2. Fundamentals and safety rules that apply

- `CLAUDE.md:84-86` (`main` `247f7bf`): "**No power after the fault.** No power returns to the layout,
  the test oval or any replacement command station until the owner records in `decisions.md` that the
  cause of the 2026-12-15 120 V fault is found and the fix is in place. A yes in a session does not
  cover this." The conditions are D-215: H6 checks passed and recorded, and Q-011 decided, on top of
  D-208.
- `CLAUDE.md:80-83`: a yes for a hardware action "comes from the owner or the person at the hardware,
  directly in your session". Buying is confirm-first; this task buys nothing.
- `CLAUDE.md:14`: "**The EX-CSB1 is the only authority for track power and motion.**" A supply choice
  adds no other way to switch track power. `POWER.md:58-61` proposes a TRACK POWER STOP in the CSB1's DC
  lead, which only cuts power (owner question 5 there).
- `docs/SAFETY.md:12`: "Track power and lift power circuits are independently isolatable."
- `POWER.md:4-5` (Mom-era design note on `feature/control-enclosure`, not a rule on `main`): "Claude never
  does mains work, and the mains side is for the owner or a qualified person under provincial rules."
  Keep to it: no custom mains wiring in any recommendation.
- D-206 and D-208: the cause as recorded; the vacuum is gone and everything is unplugged when vacuuming.

## 3. Files and line ranges to read, in order

Read with `git show <sha>:<path>` (KITT repo) or from the `coordination` branch; line ranges checked by
Ron on 2026-12-19.

| # | Where | Lines | Why |
|---|---|---|---|
| 1 | `coordination` `family/R-protection-study.md` | whole (26 lines) | Ron's study you coordinate with: options, what it decides |
| 2 | `coordination` `family/H3-replace-csb1-pi.md`, `family/H6-check-connected-equipment.md` | whole | replacements, the Pi supply (CanaKit, model not given), the display's earth |
| 3 | `main` `247f7bf` `CLAUDE.md` | 78-86 | hardware yes and the power ban |
| 4 | `main` `hardware/wiring/inventory.toml` | 151-181 | `psu_pi`, `psu_csb1`, `psu_acc` on `main` (models not recorded) |
| 5 | `main` `hardware/parts/psu-dc.toml` | 1-16 (whole) | the generic supply part |
| 6 | `feature/control-enclosure` `e4b7fd5`, `hardware/3d/control-enclosure/POWER.md` | 1-129 (whole) | loads, the four options, safety points, who may do mains work, owner questions, sources |
| 7 | PR #123, `feature/hardware-reference-2` `9e9134e`, `docs/hardware-reference.md` | 104-129 | the Mega on its own supply and the Mean Well candidates already listed |
| 8 | same branch, `hardware/parts/ex-csb1.toml` | 15-26 | CSB1 supply range (12 to 25 V or 10 to 25 V, sources disagree) |
| 9 | PR #132, `feature/inventory-hut0-map` `3a8f4ac`, `hardware/wiring/inventory.toml` | 190-260, 612-630, 1037-1060 | `psu_pi`, `psu_csb1`, `psu_mega` ("on the CSB1's mains strip"), `psu_acc`, `estop`, `psu_lift`, `psu_huts` |
| 10 | PR #147, `docs/om-manual` `5def1ed`, `docs/om/products.md` | 1-20 | `BD-FLOW`'s products list: 5 V 5 A accessory supply, GFCI row shown as "Added" without a decision |
| 11 | same branch, `docs/om/installation.md` | 125-140 | power circuits on the test oval |
| 12 | `feature/bos-1` `2e38b14`, `hardware/control_panel/README.md` | 20-35 | `riley316`'s single 15 V supply for CSB1 and Pi, Mega on Pi USB |

Also read the Phase 1 records in `review/phase1-2026-12-19.md` on the `coordination` branch for
`### branch:feature/control-enclosure`, `### PR#123`, `### PR#104` and `### PR#147` (fault relevance and
the open power questions).

Skip: the enclosure CAD and renders; the rest of `docs/hardware-reference.md`; Cirkitt; the BOS-1 PCB
files.

## 4. Decisions that constrain it

- D-206: cause recorded, current path not established (Q-041 answered with the facts known).
- D-208: vacuum gone; unplug everything when vacuuming.
- D-212: the owner supervises H3 (buying the replacements) and the other human tasks.
- D-215: power returns only after H6 passes and Q-011 is decided; each power-on still needs a yes in the
  session doing it.
- D-203: one Mega today; separate microcontrollers later (their supplies are a note only).
- M-08 and U-02 (unproven): every Arduino its own supply, USB for data only, LED drivers and servos on
  their own 5 V supply. Use as the working assumption and say it is unproven.
- Q-011 (on hold for `R-protection-study`) and Q-012 (needs-owner, power option 4) are open; this task
  does not decide either.

## 5. Overlaps

| Item | Owner | Overlap | How to reach |
|---|---|---|---|
| `R-protection-study` (GFCI, USB isolation, track-side protection) | Ron | decides Q-011 inputs; your earthing-class facts feed it | dashboard request or `for-ron` comment on your PR |
| H3 replace the CSB1 and the Pi | owner supervises (D-212) | the replacement models set the Pi and track supply ratings | through Ron |
| `feature/control-enclosure` (`POWER.md`) | Mom-era branch, no PR; held for the owner | the options and the enclosure's power design | do not edit the branch; through Ron |
| PR #123 hardware reference (Mean Well candidates) | Mom-era PR; Phase 1 inventory packet | supplies already proposed | through Ron |
| PR #132 inventory `psu_*` rows | Phase 1 inventory packet | where the chosen models are recorded later | through Ron |
| PR #147 O&M | `BD-FLOW` (`family/T-post-incident-bd.md`) | accessory supply and GFCI rows | through Ron |
| `feature/bos-1` control panel | `riley316` (`family/T-bos1-rfid.md`) | a shared 15 V supply for CSB1 and Pi | through Ron |
| PR #120 Cirkitt regulator heat check | Cirkitt (`flowylinds`, `family/T-cirkitt.md`) | the Mega's supply voltage | through Ron |
| `G-pca9685-research` | up for grabs | the 5 V supply for PCA9685 V+ and VDD | dashboard card of that task, or Ron |

## 6. Branch

`member/<your-github-login>/power-supply-shortlist`, from `origin/main`. Never push to `main`, to
`feature/control-enclosure` or to any other task's branch.

## 7. Model, effort and token estimate

- Model: Opus. Effort: high (power safety after the fault; certification facts must be exact).
  `ultracode`: off.
- Estimate about 95k tokens (range 70k to 140k). Basis: start-up files about 61 KB / 3.5 = 17k; the
  ranges in section 3 about 30 KB plus the three family files about 6 KB, / 3.5 = 10k, plus four Phase 1
  records about 16 KB / 3.5 = 5k; datasheets and certification listings for 10 to 14 products about
  50k; output (doc about 12 KB plus PR text) about 4k; self-check about 10k.
- Above 50k, so per the charter (section 8) tell your user the estimate first. Cheaper alternative: the
  Mega and 5 V rows only, checking the marks on PR #123's Mean Well candidates (about 50k).

## 8. Checkpoints, resume and hardware

- Checkpoints: `FAMILY.md` step 7. Resume: `FAMILY.md` step 8.
- Hardware (`FAMILY.md` step 5): none. No buying, no plugging in, no measuring, no wiring, and no mains
  work at any time. The power ban (D-215) stands: nothing on the layout, the test oval or a replacement
  command station is powered.

## 9. Likely questions

| Question | Answer |
|---|---|
| Is power option 4 (certified plug-in products only) approved? | No. Q-012, needs-owner. Write the shortlist for option 4 and say what changes under the others. |
| Should I pick a GFCI or USB isolators? | No. Q-011 is on hold for `R-protection-study`. List candidates only if Ron asks on your card or PR. |
| Which marks count as certified for Canada? | Use a mark with the "C" for Canada from an accredited certification body, as `POWER.md:43-45` cites (Health Canada and the SCC list). Check the current source yourself and cite it with the date read. |
| Which province's rules apply? | Not recorded. Owner question (Mom-era `POWER.md` question 1), no Q-id yet. Write the shortlist so it does not depend on it. |
| Which replacement Pi and CSB1? | Not known: H3 (owner). Size for a Pi 5 and an EX-CSB1 as in the part files, marked to confirm. |
| What track voltage? | Not decided. DCC-EX gives 12 to 25 V, 14 to 16 V for HO (`ex-csb1.toml` on PR #123); the old supply was 12 V (`inventory.toml:162-171` on `main`). New owner question, no Q-id yet. |
| One supply per Arduino, or a fused branch from one shared supply? | Not decided (M-08/U-02 unproven; `POWER.md` question 4). New owner question, no Q-id yet. |
| Can the Pi and CSB1 share one supply, as `riley316`'s control panel does? | Not decided; it conflicts with M-08 and is part of the protection study (Phase 1 BOS-1 record). Give the facts; do not recommend it before Q-011 and Q-012. |
| Is the CanaKit Pi supply reusable? | Depends on H6 (inspect; record make and model). Not for this task to decide. |
| May I cite CSA C22.2 or the CEC? | Only with the edition that applies; otherwise "edition to confirm" as an owner question. |
| May I buy a sample to check its label? | No. Buying needs the owner's yes in the session doing it. |

## 10. Report back

PR description: the load table; the candidates with ratings, earthing class, mark and where it was
confirmed, price and link; what fits option 4; what you did not verify (no hardware, marks not seen on a
physical label); decisions relied on by id; owner questions with Q-ids or marked new; the test command
result; "for Ron".

Dashboard card `members/<uid>/tasks/G-certified-psu`: status, pct, branch, pr, checkpoint_at, next,
model, effort, tokens_used, tokens_left, reserve_5h, reserve_week, plus a one-line note for Ron's
protection study (which candidates are Class I and which Class II).
