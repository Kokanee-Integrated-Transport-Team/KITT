# Team, outside work, report, usage and purchases

Written 01:35 UTC 2026-12-25 (18:35 Vancouver 2026-12-24) for Ron XXIII. Read only: nothing was posted, pushed or changed. Records read at coordination e85ee1a1 (D-718 to D-720 included), main 52f7dcc9, and GitHub live. (E) = estimate. UNVERIFIED = not checked. Paths without a folder are on the coordination branch.

## The short version

1. riley316: two pull requests and five issues are visible. Newer design files are only described in comments. Best way to show them: a pushed branch plus a **draft pull request**, one per machine. The rules already allow it.
2. The three KITT LINK jobs can go out now, in this order: rolling stock roster, consist builder (drawing only), programming page (design paper first). None may send anything to the railway without a review.
3. Until the report is done, joe-braun-FLOW (track supports, #267) and riley316 can work on their own papers. #263, #280, all reviews, the report and the board stay with one coordinator.
4. The report is not ready. Draft 3.1 is about 137,000 words, stops at D-630, and has no PDF and no short print version. This is the biggest risk before Sunday noon.
5. One full 5-hour window has used about 17 % of the weekly limit (range 16 to 18 %), and about 28 to 30 % of the Fable limit (one reading only).
6. For Boxing Day, only three BD20 detectors have a fresh, clear yes. riley316's list waits (D-667). Older approvals exist; two of them need a check first.

---

## 1. riley316's work

### What is visible now

| Where | What | State |
|---|---|---|
| PR #189, branch `feature/bos-1`, 681375a, last push 2026-12-20 | 210 files: BOS-1 firmware, case and boards, Rev G elevator firmware, turnout and reader tests, unloading test, bottom frame, control panel | Changes needed, to be split (review/pr189-review-2026-12-24.md). Board v1 must not be ordered: its sockets are mirrored |
| PR #160, branch `member/riley316/beer-elevator`, a6d956c, last push 2026-12-20 | 26 files: Rev H elevator board | Not ready on paper. D-695 accepts the isolation gap behind a separate rated isolator. Socket holes, reversed back labels and the STOP stay open |
| Branch `feature/bos1-rfid-housing` | Older work | Fully contained in `feature/bos-1`; nothing extra |
| Branch `feature/test-track-sensor-design`, cced23d | 2 files, sensor layout of the test track | No PR |
| Issues #153, #159, #172, #173, #190 | Order lists, fridge tester, unloader, wall door. Latest comment by this login: 2026-12-23 01:38 UTC on #173 | Open |
| Forks, public repositories of the login | None found | |

### What is described but not in git (review/riley-notes-2026-12-23.md item 8, and #173)

- Glacier Station (unloader): scripts, print files, rock cover, electronics sled, pinch study, bench test script, wiring sheet, step list with fault cases.
- Gondola lift and its sensor brackets, elevator FLOW panel, snow shed, wall door (two versions), fridge tester and the plan to use a whole fridge.
- BOS-1 board v1.1 and v1.2 (the notes say they are on no branch).
- Rev H firmware with the stop (asked on #153, 2026-12-23): no reply and no branch seen.

Whether there is still more on that computer is not known. Only riley316 can say.

### Recommendation: a pushed branch and a draft pull request

| Way | For | Against |
|---|---|---|
| **Draft pull request (choose this)** | Everyone can read and comment. GitHub blocks the merge of a draft until it is marked ready [1]. Tests run by themselves. Already allowed by FAMILY.md step 0 and CLAUDE.md "Branches" | It is listed among open PRs |
| Branch only, named `member/riley316/<topic>` | Fastest; good as the first push | Easy to miss: more than 100 branches exist |
| A wip folder on main | None that a draft lacks | Puts unfinished work on main, needs review and approval each time, and others may build from it. **Do not use** |

CONTRIBUTING.md says only: short branches, PRs against main, one review. It says nothing about drafts, and its branch names are older than CLAUDE.md's `member/<login>/<topic>`. Suggested one-line rule for FAMILY.md (Ron's file; needs the host's yes):

> Unfinished work: push it the same day to `member/<login>/<topic>` and open a draft PR titled "WIP: ...". Drafts do not count towards the 5 open PRs per area (D-236). Nobody builds, orders or merges from a draft.

What it costs: a few minutes per topic, and more PRs in the list. **Caution:** the repository is public, so a pushed branch or draft is public at once and stays in the history.

### Message for riley316's Claude (ready to send, after the host's yes)

> Hello from Ron, the KITT coordinator. riley316 has more finished and half-finished work than the team can see, and we do not want to lose it or design around it. Could you please make it readable? It does not have to be finished.
>
> 1. Tell your user first: the repository is public. Leave out names, email addresses, order numbers, private photos and `services/data/`.
> 2. List for your user what exists only on their computer (designs, scripts, print files, notes).
> 3. For each topic, make a branch from `origin/main` named `member/riley316/<topic>`, for example `glacier-station`, `gondola-lift`, `wall-door`, `fridge`, `bos1-board-v1-2`, `revh-firmware`. Commit the source files with a short README: what it is, what state it is in, what is measured and what is a guess, and what must not be built or ordered yet.
> 4. Push it and open a **draft** pull request titled `WIP: <topic>`, with `gh pr create --draft`. Ask your user before each push and each PR. Do not mark it ready.
> 5. Put firmware and anything about safety in its own draft. Please do not add more to #189; it will be split. Do not force-push or delete any branch.
> 6. Post one comment on #173 that starts with `for-ron` and lists the draft links.
>
> Please start with Glacier Station (the step list with the fault cases and the pinch study), then the Rev H firmware, even if it is only a plan. The stakeholder report closes Sunday 2026-12-27 at noon Vancouver; what is pushed by Saturday noon can still be mentioned in it.
>
> Two quick questions: has the order for the ten Rev H boards been placed, and which Rev H parts do you already have (see #159)? Nothing here is an approval to buy, power or build anything. The power ban stands.

Still open with this login: the answer to #190 and the J5 note for #160 are drafted (review/drafts/riley-190-reply-2026-12-23.md, riley-j5-note-2026-12-23.md) but were never posted. The J5 note needs an update for D-695 first.

---

## 2. Three jobs for an outside developer

### Rules for all three

- **KITT LINK is not a web app.** It is a Python 3.11 desktop program with GTK 3 windows (`services/pi_services/link_monitor_gui.py`). `webapp/` on main holds three data files only; the old web app is out (D-313).
- Standard library only (GTK is already used). Tests: `python -m unittest discover -s tests -p "test_*.py"`. Tests never open real hardware.
- Work from a fork with a draft PR; no write access is needed (the repository is public, MIT licence). One PR per job. New code in new files, with only a small hook in the main window, because open PRs #127 and #144 change the same window.
- **No live control.** KITT LINK never opens a port and never sends a train command (CLAUDE.md, D-223). No wider command list without its own approved design (D-255). A remote session is view only (D-497). No power, no serial port, no flashing (D-451).
- Nothing new may use JMRI. DecoderPro itself stays for programming (D-004).
- Do not touch: `dccex_serial.py` (the list of allowed commands), `supervised_lap.py`, `supervised_drive.py`, `drive_guardian.py`, `dispatcher.py`, `throttle_*.py`, `kitt/ex-csb1/`, the list of locos in `roster.toml`, `services/data/`. Job 1 part B alone may propose a change, in its design paper.
- Ron reviews. SAFETY or MAJOR work also needs the Fable final review (D-659) and the host's approval. Ron gives version numbers.
- The map field will later be replaced by a control view (D-717). Do not build on the old map drawing.
- D-720 names these three jobs for outsourcing. The track planner in the same row is a later job; its research has not started and it is not part of this.

### Job A (first): roster of all rolling stock, with lengths

- **Goal.** One list of every locomotive and car, with its length, so that anyone can see how long a train is and where it fits.
- **Exists.** `kitt/locos/roster.toml` (four locos: 6313, 3176, 645, 688; picture, type, history, no length). Roster tab and window: `link_roster.py`, `link_roster_view.py`, `link_locos.py`. No list of cars on main or in an open PR that I found. D-386 left open where the car record goes. D-702: all cars get RFID tags and resistor wheelsets. D-704: planned trains, lengths (E). D-705: 0.30 m for a full-length passenger car (E).
- **Build.** (1) A new file `kitt/rolling-stock/cars.toml`: id, kind, road and number, model, owned or planned, length over couplers in mm, how the length is known (measured with date and login, maker, or estimate), height, width, mass, tag id, wheelset fitted, notes. (2) Loco lengths in a second new file keyed by loco number, so the file the drive programs read stays unchanged. (3) A read-only "Rolling stock" view: filter, sort, totals. (4) A train length sum that shows "estimate" as soon as one part is an estimate.
- **First data.** Four locos, six box cars (D-704), the 53 ft beer flatcar (D-710), and PASS-01 marked planned. All lengths empty until the host measures. Never invent a number.
- **Acceptance tests.** A missing or negative length gives "unknown", never 0. One estimate makes the sum an estimate. A double id or double tag is refused with a clear text. A broken file gives a message, not a crash. The existing roster tests pass unchanged. A test shows that no port is opened.
- **Interface.** `load_stock()` and `train_length(ids)` return a value, a state (measured, estimate, unknown) and reasons.
- **Safety.** Information only. No program may use these lengths to move a train without a separate review.

### Job B (second): consist builder

- **Goal.** Put locomotives and cars together on the screen as they really stand: any unit, at any place, facing either way. Elephant style (all face the same way), back to back, nose to nose, a unit in the middle, a unit at the rear.
- **Why.** D-693: the facing of each coupled unit must be recorded and **proven by a check** before the train may run.
- **Exists.** No builder. Side pictures of the four locos (all drawn nose to the right). The throttle refuses consist commands and the consist settings CV19 to CV22 (`throttle_modes.py`). The logic is a draft: review/drafts/test-oval-2026-12-24/multi-train-logic.md section 6. The attack on it found that the coupling steps cannot be done in the written order (multi-train-attack1.md B3, S11). Use the corrected order there.
- **Background.** The draft uses the decoder's own consist address, CV19: 1 to 127, plus 128 for a unit that is turned round. While CV19 is set the decoder should ignore speed sent to its own address [2]. UNVERIFIED for these four decoders.
- **Build.** (1) Drag units and cars into a row; one button turns a unit round. (2) Mark the front of the train; work out the style name. (3) Show for each unit "same way" or "reversed", and the CV19 value that would be needed, as text only. (4) Show total length from Job A. (5) Save as a draft file with units in order, front end, who and when, and state `not proven`. (6) A printable check sheet with the corrected proving steps.
- **Important.** What a person draws is a claim, not proof. The builder never writes "proven"; only a later, reviewed check may.
- **Acceptance tests.** All styles, with 2, 3 and 4 locos and with units in the middle and at the rear, give the right sense for every unit. Reversing the whole train turns every sense once. The same unit cannot be in two trains. Two trains cannot have one consist address. Any reversed unit shows "not allowed yet: needs its recorded reverse test and the host's approval" (D-301, D-693). After any change the state returns to `not proven`. No port is opened and no command is made.
- **Safety.** No send button. Units in the middle or at the rear may be drawn, but not approved to run: push forces on 22 in curves are not checked.
- **Open for the host.** Which end of 688 (no cab) counts as its front? Suggested: mark the end that leads when its decoder is told "forward", found in its first test.

### Job C (third): programming-track page

- **Goal.** A basic version of what DecoderPro does: see which loco is on the programming track, read its settings (called CVs), change a few, and keep a dated record.
- **Exists.** The map shows whether a loco is on the programming track (today a 1 ft piece in the middle of the table). `prog_reader.py` sends one command only (`<R>`, which loco is it), after a typed YES for every read. The throttle's debug mode can write some CVs and blocks the dangerous ones. The roster has a place for one proven setting, `cv122` of 645 (D-494). Wanted: the map confirms the loco as often as is reasonable (D-376), and analog mode off on every decoder, checked in CV29 (D-438).
- **Build in two parts.**
  - **Part A, no commands.** A page with the loco on the track, its saved readings, plain-word meaning of CV1, 7, 8, 17, 18, 19 and 29, warnings (analog mode on, 645's speed memory not proven off), and a comparison of two saved readings.
  - **Part B, design paper first, then code after approval.** A **separate program** that alone opens the command station port. It is a dry run by default. It reads one CV or a fixed set, and writes one CV: show the old value, ask for a typed confirmation, write, read back, save the record. DCC-EX has the commands for this: `<R cv>`, `<V cv value>`, `<W cv value>` [3].
- **Not in the basic version.** Speed curves, sound and function maps, decoder definition files (do not copy them from JMRI), programming on the main track, decoder reset, firmware. DecoderPro stays for these. **Note:** D-720 wishes for a drive-on programming track or programming on the main, so that nobody climbs. On the main there is no normal read-back, so a write there cannot be proven the same way; that choice needs its own design. Build the page so that the track's place does not matter.
- **Part B limits.** A person at the terminal; refused from a remote session (D-497). Port by its fixed name only, never `ttyUSB0` (D-545). Refused while any drive, lap or dispatcher runs. Programming track output only. Never `<1 JOIN>`, which makes the programming track live at full power. Address, CV19 and CV29 get their own confirmation. A reply that is missing or different means "unknown", never "written".
- **Acceptance tests (with a fake command station).** No answer, a wrong answer, a late answer and a lost link all end as "unknown" and are logged. Nothing is sent without the typed word. Words typed ahead do not count. A write is "OK" only if the read-back matches. Every command outside the approved list is refused by a test. Part A has no code that can open a port.
- **Interface.** A record per loco: CV, value, date, login, how read. Changes to `cv122` in the roster stay a separate approved PR (D-494).

**What the jobs cost.** The outside work costs nothing here, but each review uses this account's weekly limit. Suggested: start no review of them before the report is printed. **Open:** who the developer is, and whether they agree to work through a fork.

---

## 3. Who can do what until Sunday noon

| Work | Who | Now or later | Reason |
|---|---|---|---|
| Track supports, research | joe-braun-FLOW, in a session of its own | **Now** | Decided in D-720. Facts go to Ron; joe-braun-FLOW does not edit the report |
| #267 wall hatches | joe-braun-FLOW | **Now** | Docs only. The last review was at da8cafc; the head is now ae45ca05 with later fixes nobody else has checked. The coordinator owes one short re-check and one answer: does the D-702 beam design belong in this note or in its own task? Advice: its own task |
| #280 turnout confirmation | joe-braun-FLOW | Wait | 4 BLOCKING. Waits for draft 2 of the multi-train logic, which waits for the host's measurements (D-698, D-709) |
| #263 signals | matthew-wahl-FLOW's PR; **coordinator only** | Wait | One SHOULD open (B263-1). Needs the same agreement table as the oval logic, and the yellow light (D-719) |
| #160 Rev H board | riley316 | **Now**, small | Answer whether the order is placed; back labels, socket holes, STOP firmware (D-695) |
| #189 BOS-1 and more | riley316 | **Now**, split only | Split into BOS-1, elevator firmware, tests, control panel (D-235). No review before the report |
| Follow-up of #261, then AUD-A1-01 | One person for both: flowylinds if they want it, else Bassam | After the report, or now by flowylinds | Same files, so never two people at once. No branch yet. SAFETY code: worker Opus high, then Fable review. The report does not need it |
| Board upkeep | Coordinator's helper (Bassam) | Keep, at low pace | Only admin accounts can write shared rows, and two writers would mix up the state |
| Stakeholder report, whole-system checks, decisions.md, merge queue | **Ron XXIII only** | **Now, first** | Decided in D-718: one writer until the report is done |
| Fresh reader of the print version | BD-FLOW or flowylinds | Saturday | A person who has not seen it finds unclear text. Remarks only, no edits |

- Why not hand out more: every handed-out PR comes back as a review here, and reviews are what uses the Fable limit.
- **To confirm with the host:** Ron reads D-718 as cancelling the handover to matthew-wahl-FLOW's host on Friday 2026-12-25 at 12:00 UTC (D-684). A change of lead in the middle of the report would cost time.
- Asking a login to work is allowed; it is their choice. No task card or start report was checked on the board today (not read).

---

## 4. The stakeholder report

### State

| Item | Finding |
|---|---|
| Newest draft | review/stakeholder-report-draft-2026-12-22/kitt-stakeholder-report-draft3.md, "draft 3.1", stamped 03:10 UTC 2026-12-23, later touched for D-629 |
| Length | 136,757 words, 13 drawn figures and 14 cited ones. **No page count exists.** About 270 to 300 pages at 500 words a page (E) |
| Decisions worked in | Up to about D-630. Later rows, D-631 to D-720, are missing, except one entry waiting in rev3/register-additions.md (D-667) |
| Short print version | **Not found anywhere.** Not started, as far as the files show |
| Print-ready PDF | None |
| Figures | 8 of the 14 cited are marked out of date; of the 13 drawn, two are out of date and seven in part. Power and data diagrams per whole system are still to do |
| Whole-system check (D-683) | Test oval: power, data and pins held on paper, stop and start logic not yet, and it must now carry several trains (D-692). Full-size phase 1: draft 2 written, not yet attacked, 12 open points |

### Print rules (D-683)

Under 50 pages **with** diagrams, in colour, spiral bound, with a backing and a clear cover. Ron's working rules (handoff/stakeholder-report-tasks.md): letter size, wide binding margin, plan for 40 to 45 pages, every page looked at. D-683 is newer than the 15 to 20 page pack of D-627 and I read it as replacing that pack as the print version (to confirm); the full report stays the reference.

Room for text: about 45 pages, 15 of them diagrams, leaves 30 text pages, about 12,000 words (E). So it must be **written new**, not cut down from 137,000 words.

**Dates.** D-718: due Sunday 2026-12-27 noon, **printed that weekend**, meeting Monday 28 or Tuesday 29 December. The task file still says PDF on Sunday evening and print by 30 December noon; it needs correcting. That leaves only Sunday afternoon to print and bind in colour. Whether the printer is open then is not known: the host should check today. If not, the PDF must be ready on Saturday.

**New content asked in D-718.** The layout map with its three phases; what is ordered on Boxing Day; and, named for later, the full prefabrication of all supports and the wiring done before and after they go up. None of this is in the draft in today's form.

### What must change because of D-691 to D-717 (and D-718 to D-720)

| Decision | Change in the report |
|---|---|
| D-690 | Use the name RONALD (0 times in the draft) and keep it apart from Ron |
| D-691, D-692, D-693, D-698 | The oval runs several trains at once; three trains; coupled units with proven facing. No track change before measuring |
| D-694, D-707, D-711 | Merged safety work; main is now 52f7dcc9. Code statements still rest on 2c4fc6d |
| D-695 | Rev H boards behind a separate rated isolator; three points open |
| D-696, D-697 | Loading and delivery on the north bypass; three more BD20s |
| D-699, D-703 | Wellness junction turned round; a wye with one auto-reverser. **Both need matthew-wahl-FLOW's agreement**; show them as proposed |
| D-700, D-706, D-708, D-714, D-715, D-719 | New route map; places A, B, C, D. Tags are now ELEV-LOAD-01 (loading), ELEV-UNLOAD-01 with BOS-01 (unloading), ELEV-UNLOAD-02 at D. Final places open |
| D-701, D-702 | Two-way track and signals from the start, reverse running in stages; station cable on Cat; tags and wheelsets on all cars; beams at hatches |
| D-704, D-705, D-710 | Four named trains; PASS-01 is a future purchase; siding for 24 cars and two locos (north fits by about 0.15 m, south does not, E) |
| D-709 | One rule for a train crossing a turnout |
| D-712 | **Phase 1 kitchen, 2 wellness room, 3 office.** "Phase 1" is on 111 lines of the draft; each needs a look |
| D-717 | Simulator and control view as future work, not as a promise |
| D-719, D-720 | Yellow light and 5 mm LEDs in the signals are decided. No ladder ever, 24 V along the track by a Red Seal electrician, and the other wishes: show as wishes, not as decided. The words yellow and Red Seal are 0 times in the draft |
| No D-number found | The rule that the 120 V wiring is done only by a Red Seal electrician (D-720 names 24 V). **Record it, then print it** |

Also missing from before: zone arms (D-639 to D-662), stops when the Pi stops (D-670), parts ordered (D-686, D-687), and no site measurements, only photos (D-685).

### Suggested order

1. Today: fix the facts list from the table above. Freeze it Friday evening: no new decisions after that go into the print.
2. Friday: write the 40 to 45 page version new: the beer chain, the incident, oval, full-size in three phases, safety, open decisions, bench tests.
3. Saturday: diagrams, fresh reader, corrections. Sunday morning: final Fable read, page-by-page look, PDF by noon.
4. The full report gets a cover note: "draft 3.1, decisions to 2026-12-23; the print version wins where they differ". It is not brought up to date now.

What is lost: the full report stays behind, and the full-size layout can only be shown as "checked in part on paper". The report must say that no system has passed its whole check yet, if that is still true on Saturday.

---

## 5. Usage: what one 5-hour window costs of the week

**Answer: about 17 % of the weekly limit (all models), range 16 to 18 %. Fable: about 28 to 30 %, from one reading only.**

| Account and time (UTC) | 5-hour meter | Weekly meter | One full window |
|---|---|---|---|
| matthew-wahl-FLOW, 12-23, 01:40 to 03:44 | 8 to 87 | 59 to 72 | 16.5 % |
| matthew-wahl-FLOW, 12-23, 07:49 to about 09:15 | 34 to 93 | 80 to 90 | 16.9 % |
| kitt-FLOW, 12-23, 19:18 to 19:53 | 1 to 80 | 0 to 14 | 17.7 % |
| kitt-FLOW, 12-23 23:52 to 12-24 00:41 | 0 to 93 | 15 to 31 | 17.2 % |
| kitt-FLOW, 12-24, 09:51 to 10:52 | 0 to 83 | 0 to 14 | 16.9 % |
| kitt-FLOW, 12-24 07:00 to 12-25 01:33 | two windows (at least 83 and 94) plus 4 | 0 to 33 | 16.5 to 18.2 % |

Sources: bassam/log.md, handoff/ron.md (log lines and state notes), and the live meter at 01:33 UTC. The meters show whole points and lag up to three minutes, so each line is right to about 1 point.

**Fable.** The live meter shows 55 % of the weekly Fable limit used, over the same 1.8 to 2.0 windows: 28 to 30 % per window (E). It depends on how much of the work runs on Fable: on matthew-wahl-FLOW's account it was only 4 % when the week stood at 80 %.

**What it means.** On kitt-FLOW 67 % of the week is left (about 4 full windows) and 45 % of Fable (about 1.5 windows with the same mix), until 2026-12-31 07:00 UTC. So Fable runs out first. Advice: keep Fable for the whole-system checks, the final report read and SAFETY reviews; use other models for writing, diagrams and board work. Keep about 15 % of Fable for Sunday morning. Paid credits stand at 0.23 CAD, unchanged (D-673).

---

## 6. Purchases for Boxing Day

No decision row lists one "Boxing Day order", but D-718 wants it in the report. The tables show what may be ordered now and what waits.

### Confirmed, order not recorded

| Item | Quantity | Decision | State |
|---|---|---|---|
| BD20 block detector | 3 | D-697 | **Clear yes.** The host buys |
| Raspberry Pi 5 16GB and official M.2 HAT+ | 1 each | D-401 | Approved, owner orders. The 27 W supply only if the old one fails its check |
| 3.3 kohm 1206 resistors, conductive glue | 200 and 1 | D-386 | Approved, for 36 cars. D-702 now wants all cars done; the planned trains have 38 cars, so 200 (four per car) is still enough (E) |
| GST40A12-P1J 12 V supply | 1 more | D-634 | Approved for "the next order". Its adapter (at least 3.34 A) and cord are not named yet: name them first |
| Wall basket lift parts, riley316's list | 1 set | D-426, D-427 | Approved; riley316 decides. Rail and screw were out of stock on 2026-12-21 |
| Unloader and gondola parts, #173 list | 1 set | D-480 | Approved for riley316. The design has changed since: riley316 should check the list first |
| Rev H boards | 10 | D-530, D-695 | Approved, not on hold. riley316 orders; whether it is placed is not recorded |
| Turnout controllers (Mega 2560, shield, CAN) | 4 sets | D-408 | Approved, **but advise to wait**: D-539 puts "Mega or Nano, one per turnout or per pair" back to the report |

### Waits

| Item | Quantity | Decision | Waits for |
|---|---|---|---|
| Filament | 6 spools (3 grey, 1 white, 1 black, 1 dark green) | D-667 | The report; also a new weight total from riley316 |
| Screw kits, magnets, BOS-1 headers, cables and supply, USB hub, crane servo, spare reader | as listed on #159 | D-667 | The report (D-526, D-533) |
| Parts and modules for the other 7 Rev H boards | 7 sets | D-667 | The report |
| Hand-fitted parts, ESP32-S3-Zero, TMC2209 and J5 adapters for the elevator, fridge and lift boards; elevator belt | 3 sets; belt 2-pack | D-344, D-667 | riley316's stock list, then Ron's approval per line |
| Further BD20s | the rest of the 18 | D-378 | The bench check. Whether the 3 of D-697 are part of the 18 is not stated |
| Anti-metal RFID tags for the bench test | 1 pack | D-584 | The cost must be shown before any order |
| Separate rated isolator for each Rev H link | not stated | D-695 | A condition, not a purchase approval. The four ordered isolators are meant for other links (D-686) |
| GFCI and feeder plug | not stated | D-327, D-451 | A yes to buy. 120 V work only by the electrician |
| Signal LEDs, 5 mm | not stated | D-719 | Type confirmed, with yellow. No quantity and no word to buy yet |

**Already ordered, do not buy again (D-686, D-687):** 4 USB isolators, 4 Micro USB cables, 1 clock, 2 CSB1, 15 PN532 readers, 50 tags. In hand: 8 AD002 servos, 16 microswitches. So the two isolators on riley316's list are settled, and a spare reader is probably not needed (15 ordered, 12 planned, D-409).

Buying is not powering: the power ban stands (D-451).

---

## Sources outside the records

- [1] GitHub Docs, changing the stage of a pull request (a draft cannot be merged): https://docs.github.com/en/pull-requests/how-tos/create-pull-requests/changing-the-stage-of-a-pull-request
- [2] CV19, from decoder references, not the NMRA text itself (S-9.2.2 was not opened): https://docs.tcsdcc.com/wiki/CV_19 and https://dccwiki.com/Configuration_Variable/Configuration_Register_CV29
- [3] DCC-EX command summary: https://dcc-ex.com/reference/software/command-summary-consolidated.html (search summary read; exact forms must be checked against firmware 5.6.6 before coding)
