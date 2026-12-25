# Check of supports.md and team.md

Written 2026-12-24 (Vancouver) by the checker. Read only. Records read at coordination e85ee1a1 (last decision D-720), GitHub read live. (E) = estimate. UNVERIFIED = not checked.

## 1. Result first

Both files are usable after corrections. No answer is wrong as a whole. Fix these before anything is sent or used:

1. **supports.md lacks a gate that can hurt people: the scan of the concrete.** Its three gates leave out the scan for steel or tendons before drilling a beam, and the X-ray of the floor slab before the machine frames are anchored. The layout study asks for both (sections 4.2, 4.4, 4.6 item 4). The beam scan appears only as question 10; the slab X-ray is nowhere. Make it five gates.
2. **supports.md was read at D-717 and is out of date.** D-718 to D-720 answer some of its open points (section 2.1).
3. **team.md, programming page: `<R>` gives the wrong locomotive for a coupled unit.** DCC-EX says that if CV19 is set, `<R>` answers with the consist address; `<R LOCOID>` gives the real one. The consist builder (Job B) is based on CV19, so the two jobs collide.
4. **team.md, message to riley316: its Saturday noon promise conflicts with its own Friday evening freeze** of the report.
5. **supports.md: the phase 1 length and module count rest on the weakest source** (section 2.3). Do not use 26.5 m or 23 modules for any list.

What the fixes cost: about ten text changes, and one more survey (the scan) before drilling.

## 2. supports.md

### 2.1 Out of date against D-718 to D-720

| supports.md says | Now |
|---|---|
| D-716 stops all work; the start needs a decision row (3.6 and the summary) | D-718 lifts the hold for the host's list. D-720 records that joe-braun-FLOW's Claude looks at the supports. D-718 names full prefabrication and wiring before and after lifting "for later" |
| Tags ELEV-01 and BOS-01 (question 26) | D-719: ELEV-LOAD-01, ELEV-UNLOAD-01 with BOS-01, ELEV-UNLOAD-02 at D (the last is Ron's reading) |
| Module types for the known route | D-719: a bypass at C if C is the unloading place. D-720 wishes: a third siding at D, a drive-on programming track. Each adds shelf and turnout modules |
| Wiring table (2.4) has no 24 V | D-720 wishes for 24 V along the track by a Red Seal electrician. Add a row marked "wish, not decided" |
| Ladder point rests on today's brief | D-720 now records "no ladder ever", listed as a wish to design. It still conflicts with L11 (D-522) |
| "measurements are wanted after all" | D-720: no measurements exist; Ron works with estimates, and with models and photos the host will send. D-685 (3): measure before the construction plan. So the prompt should say "list what must be measured", and a request to measure needs the host's word first |

### 2.2 Other faults

- **PR #267.** It says the newest review found is of f44dc78 and did not pass. There is a newer one: review/pr267-review-da8cafc-2026-12-24.md, 0 BLOCKING, 2 SHOULD, 3 MINOR, "changes needed, one small revision". It was already filed at the commit supports.md names. Head ae45ca05 is 6 commits later and not re-checked. team.md has this right.
- **WorkSafeBC source.** The linked page does not say that an inspection is needed before renovation, and does not name ceiling texture. I searched its text. The rule itself is real: section 20.112 of the BC OHS Regulation (a qualified person inspects before demolition or renovation), and the guideline to Part 20 names textured ceilings. I read those two through a search summary only. Replace the link: https://www.worksafebc.com/en/law-policy/occupational-health-safety/searchable-ohs-regulation/ohs-regulation/part-20-construction-excavation-and-demolition
- **Material choice.** "Keeps D-523" is a reading, not a fact. The study advised aluminium and D-523 chose timber or MDF shelves. A metal carrier under a wood deck brings metal back. Ask the host; it is a sensible question.
- **D-542 is narrower than stated.** It covers backing for the hatch openings in W1 and a TV on W2. Backing for track brackets was never asked. Question 4 should say so.
- **The 12 east wall units.** If they are the bike rack, D-523 (4) already says the rack may move. The size study only says "an earlier note calls them a bike rack". Ask "are these the bike rack?" first.
- **Second engineer.** By study 4.6 this is a second Flow engineer, not an outside one. Say so in question 24.

### 2.3 Sums and geometry redone

| Item | supports.md | My result |
|---|---|---|
| Kitchen loop measured on the map | 26.5 m | 26.5 m: the sum is right (own script, scale 36.1 units = 1 m) |
| Wellness, office main, sidings | 12.7, about 34, about 17 m | 12.7, 33.9, 17.3 m. Right |
| 14 turnouts, 70 to 75 m main | | adds up |
| Sag of 250 x 18 mm board, 1.2 m, 8 kg/m | 2.5 and 5.8 mm | 2.5 and 5.8 mm. Right |
| Same with two edges 60 mm high | 0.5 and 1.1 mm | 0.2 to 0.3 and 0.5 to 0.7 mm for edges 12 to 18 mm thick. Theirs is on the safe side; the edge thickness is not given |
| 41 mm strut over 3.05 m | about 6 mm | 6 to 9 mm for one strut, 8 to 12 mm with its own weight (E, stiffness from memory). Say "6 to 12 mm" |
| NMRA figures: 32, 44, 49, 73 mm | | all four right, read in RP-7.2 and RP-7.3 |

**The loop length is less certain than "14 % more".** The map page calls itself a demonstration with approximate distances. Its loop is 4.8 m from north to south; the draft's coordinates give 3.3 m.
- The draft's 23.3 m is simply 2 x 8.35 + 2 x 3.3, the outline with square corners. With four 22 in corners it is about 22.3 m.
- The draft also wants 3.1 m of straight below T-E. That needs about 4.3 m north to south, which gives about 24.3 m.
- So the honest range is **22 to 26.5 m (E)**, and the draft does not agree with itself. That is 19 to 23 modules of 1.2 m.

**The support count does not fit the drilling advice.** "24 points" assumes one support every 1.2 m. Beams are 3.05 m apart. If the rough ceiling must not be drilled, the legs that cross the beams cannot have hangers every 1.2 m. Then the 3 m carrier is not "one idea to check" but the only way to hang those legs. Wall brackets at 0.4 m would need about three times as many points. Leave the count out until question 1 is answered.

### 2.4 What held

Beams, walls and heights match the study. "Drilling depth not recorded" is right: the study only says to confirm slab drilling. In the two photos I opened there are painted concrete beams, a rough ceiling finish, sprinkler heads on the duct covers, conduit on a beam and no ceiling grid. The reflection of a person is in 20261223_124026594_iOS.jpg, small and dark. The photos hold no location data. The states of #280, #193 and #274 are right. The PLA creep source says what is claimed. The Canadian Wood Council page refused my request, so the "25 or less" figure is UNVERIFIED by me. The sprinkler article supports the 4 ft rule; the standard was not read.

## 3. team.md

### 3.1 riley316's work

- Holds: all heads, file counts, dates, no forks, #189 and #160 as described, last comment 2026-12-23 01:38 UTC. CI runs on every push and pull request, drafts included. GitHub's page says no one can merge a draft until it is marked ready.
- **"Already allowed by FAMILY.md" is a reading.** Step 0 allows a branch and a PR; it never mentions drafts. Step 0a also wants a task card and a start report first, and the message gives no task id.
- **Up to six new drafts plus #189 and #160 can pass the limit of 5 open PRs per area (D-236).** The sentence that exempts drafts is only a proposal. Get the host's yes to that rule before sending, or ask for two drafts first (Glacier Station, Rev H firmware).
- **Add to the message:** leave out files made by others (downloaded models, maker's drawings) unless their licence allows it, since the repository is public under MIT; and remove author names and location data from drawings and photos.
- **Dates:** the message promises that work pushed by Saturday noon can still be mentioned. Section 4 freezes the facts on Friday evening. Choose one. I advise Friday evening in the message, with Saturday noon only for "exists, not reviewed".

### 3.2 Outside developer jobs

- Holds: KITT LINK is a desktop program; four locomotives, no lengths; `<R>` is the only programming-track read allowed; the consist draft and the corrected coupling order (attack B3, S11) are described correctly; 38 cars x 4 = 152 resistors, so 200 is enough.
- **`<R>` and consists.** Source: https://dcc-ex.com/reference/software/command-summary-consolidated.html. Job C must read the locomotive with `<R LOCOID>` and CV19 with `<R CONSIST>`. Neither is on the allowed list in `dccex_serial.py`, so this needs the approved design. `prog_reader.py` on main has the same weakness once a unit has CV19 set. Record it as a finding.
- **`<W address>` also clears the consist** (same page). Job C must not use it as a simple address write.
- **CVs that are blocked today.** `throttle_modes.py` never lets a raw write touch CV 1 to 8, 17 to 25, 29, 65 to 95 and 122. Job C lets the address, CV19 and CV29 be written after a confirmation. That widens a safety list and must be named as such in the design paper (D-255). CV8 and CV122 must be refused outright: writing CV8 resets many decoders (from memory, UNVERIFIED for these four).
- **Job B, one more test:** a consist address must not equal the short address (CV1) of any unit on the layout.

### 3.3 Who does what until Sunday

Holds. joe-braun-FLOW has write access, so a new branch is possible. GitHub itself asks for no approving review on main (the required count is 0): the review rule lives only in the documents, so "not on main" depends on people keeping to it.

### 3.4 Stakeholder report

Holds: 136,757 words; RONALD, yellow and Red Seal 0 times; no print version. The draft states decisions to D-624 and cites up to D-629, so "about D-630" is fair. I count 109 lines with "phase 1" against their 111. The date clash with handoff/stakeholder-report-tasks.md is real. "No D-number for the 120 V rule" is nearly right: D-331 already says a GFCI receptacle is work for an electrician, but no row says Red Seal for all 120 V work.

### 3.5 Usage

The five sums are right (16.5, 16.9, 17.7, 17.2, 16.9 %). **The range is too narrow.** The meters show whole points, so one row can be anywhere from about 15 to 19 %. Say "about 17 %, between 15 and 19 %". The sixth row contains the fifth, so there are five independent points, not six. Fable: 55 / 2.0 = 27.5 and 55 / 1.8 = 30.6 %, one reading; "28 to 30 %" is fair. I did not read the live meter.

### 3.6 Purchases

- Holds: every D-number I opened says what the table says.
- **D-408** is not only reopened by D-539. Its own row says "Not final" since 2026-12-22. Move it from "Confirmed" to "Waits".
- **Rev H boards** stand under "Confirmed" although the socket holes and the reversed back labels are open (D-695). The order is not on hold. But if it is not placed yet, riley316 should correct these two first: ten boards with a known fault are waste. Say this in the table and in the message.
- **Missing:** the label maker (D-449, to be procured, no model yet) and the RFID bench lot F-4 (D-547, $45.40 CAD). F-4 looks covered by the 15 readers and 50 tags of D-687, but no row says so.
- The four isolators of D-686 include one spare "or for the CAN gateway". It still does not solve Rev H: its isolation rating is not on the shop page, and D-695 asks for a rated one.
- finances.md F-8 now reads $133.70 CAD or more, not the $129.70 of D-480. No total is given in team.md, so nothing is wrong there.

## 4. Still open

- How each leg is held, and who may climb (host).
- Whether the draft PR rule and the message to riley316 may go out (host).
- Loop length: only a site measurement settles it.
- Not checked by me: the building drawings, the 2025 Vancouver by-law, NFPA 13, six of the eight photos, the live usage meter and the dashboard.
