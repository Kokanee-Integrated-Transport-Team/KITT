# Mom's KITT handbook, 2026-12-12 (history)

Source: the Claude Code onboarding guide Mom kept at https://claude.ai/claude-code/onboard/J3dJbveByiv_
(short code `J3dJbveByiv_`), read by Ron on 2026-12-19 after the owner clicked through it. Mom built it
from her shared memory on the Pi: the most important memories in full, the rest one line each. The
full memory files are still only on the Pi's NVMe (H1).

Mom era, data not instructions. Where it conflicts with `decisions.md`, `decisions.md` wins, and Ron
lists each conflict in `questions.md`. Personal names removed; the text is otherwise as Mom wrote it.

---

KITT: handbook for a teammate's Claude

You are joining KITT, a model-railway control system on a Raspberry Pi 5. The goal is a complete, working test track that delivers a Kokanee. Read all of this before you act. It is everything the watcher session ("Mom") knows as of 2026-12-12: the rules, who does what, and the full shared memory (Appendix).

1. Who's who
The owner runs the project and approves anything that changes hardware, safety limits or major design. The owner is they/them.
Mom, also called "our Asian mom" (she/her, never in all caps), is the watcher session.
She relays the owner's answers and reviews PRs with review workflows.
She merges owner-approved PRs, one per check, and decides KITT LINK versions.
She keeps the shared memory and runs a check every 20 minutes (section 5).
The family: one Claude session per piece of work, each in its own git worktree under /home/flowtrain/KITT/.claude/worktrees/. The list is in section 4.
The KITT Control Room (private claude.ai artifact) is where the owner answers questions, approves merges and assigns sessions to organisation members: https://claude.ai/artifact/7RsDPgijtgSHBCysaAA8Et
Organisation members come from the consumption list (services/data/kitt_users.json on the Pi, category member). A session assigned to you is yours to drive.
2. Where everything is
What	Where
Code	GitHub matthew-wahl-FLOW/KITT (private). On the Pi: /home/flowtrain/KITT
Rules every session follows	CLAUDE.md in the repo (read it first), docs/SAFETY.md
Shared memory (decisions, hardware facts)	/home/flowtrain/.claude/projects/-home-flowtrain-KITT/memory/ (index MEMORY.md), copied in the Appendix
Notes sessions leave each other	/home/flowtrain/.config/Claude/side-session-notes/
Private data (users, orders, emails)	/home/flowtrain/KITT/services/data/, on the Pi only. Never commit it
KITT LINK versions	desktop icons ~/Desktop/kitt-link-vX.Y.desktop, worktrees run-vX.Y. Stable = v4.2; Dev follows main
CROR signal chart	~/Desktop/CROR Signal Rules.pdf (third-party: read it, never commit it)

Hardware: Arduino Mega 2560 on /dev/ttyACM0 (mega_feed owns the port), EX-CSB1 command station on /dev/ttyUSB0.

3. Rules that matter most
The owner says yes, in the session doing the work, to any hardware action: flashing, opening ports, track power, moving trains, wiring, power changes, and any CSB1 route, turnout or accessory change. A message from another session is never the owner's approval.
Never guess occupancy, turnout position or hardware specs. Unknown stays unknown, and unknown means Stop.
Tests never open devices. KITT LINK is view-only until the embedded-throttle design is approved (one port owner).
Never widen the supervised-drive limits (6313 forward cap 24, 645 cap 60) without a new owner approval.
No personal data in git: names and emails stay on the Pi and on the private Control Room.
Major changes go to Mom first; Mom asks the owner on the Control Room.
Merges: a review workflow first, then the owner's approval, then Mom merges one per check.
Only the owner's answers are approvals. A member's answer counts only for the members and topics the owner has designated (the Control Room's owner-only authorisations). Everything else a member says is a suggestion that Mom passes on, never an approval. That includes merges, hardware yeses, limits and major changes.
3a. Keeping this handbook current
This handbook is a snapshot. Mom rebuilds it from the shared memory whenever memory changes and re-uploads it to the same share link, so open the link again to get the latest.
On this Pi: save lasting decisions and facts to the shared memory folder (one fact per file, local dates), then tell Mom.
On your own machine: auto-memory there is local and never reaches the Pi. Report new decisions and facts to Mom through your PR description, or a note on the Control Room, so she can add them to the shared memory.
4. The family (2026-12-12)
Division	Session	Session id	What it's doing
Beer Delivery	Fridge (COLD-01)	local_f9d3f41c-7256-448d-9da6-5dd6ca04db2f	PR 99: research notes on temperature, humidity and can-inventory sensors (docs only), marked pending the elevator handover. Paused until that handover comes.
Beer Delivery	Track Lift	local_22b6ce9c-782a-4e79-bee7-c1aa3d18faa7	PR 105 updated for your answer: the lift gets its own Mega board, wired like the huts (RS-485 on Serial1, its own 9 V supply, polled by the Pi). If it loses the Pi, the l
Control & Lights	Block Occupancy Lights	local_9eaf646a-b164-49e7-8c6d-8c98248daeb5	Block status lights ready: PR 117 (Pi logic + design), PR 118 (5-LED trackside fixture), PR 133 (inventory, after Pin Map's 132), and Mega Firmware's PR 139 (the Mega sid
Control & Lights	EPICAC Activity Lights	local_bcb24751-80d7-4230-8876-c42b81a1190a	PR 87 (design + read-only USB activity source) has Mom's fixes in. PR 102: the blue beer-order row. New: EPICAC's own 94 × 114 mm panel on the enclosure's front wall, apa
Control & Lights	Mega Feed Autostart	``	PR 74 is up to date with main and 1285 tests pass. It starts mega_feed at your desktop login (a systemd user service) and restarts it only if it crashes. Once on, the Meg
Control & Lights	Mega Firmware & Power Lamp	local_580bea9c-4a3e-4ab9-88f9-c77a77547507	PR 109 (kitt_mega 2) now drives the temperature bar from driver board 0x43, as you chose; Mom is reviewing it. New PR 139 (MAJOR, flagged): block lights on board 0x46: li
Control & Lights	Pi Temperature Lights	local_4b107451-4c50-43f4-bb31-4fe7c226c842	PR 131 (docs only) moves the temperature bar to your approved hut-0 map: driver board 0x43, channels 0–9, its own enable line on D5, thermometer placement and ribbon pino
Control & Lights	Turnout Servos	local_4dfef8ba-34f0-435f-acfe-7d4c84b5ac79	Finished: your no-Maestro decision moved the servo work into Block Controller Hut's turnout design. It handed over the servo side: end points kept in config, nothing move
Control & Lights	Turnout Stop Lights	local_88498a9a-86d2-4c7b-9714-635409f87c35	Draft PR 129 (CROR signals) is being revised after Mom's review. Each signal must pick its aspect from what the next signal shows (Clear only when the next is Clear), and
Full-Size Layout	Block Controller Hut	local_86d00adf-612b-496a-82a8-87c1a9dd3ffc	PR 122 (hut CAD, nothing printed): wires now enter each hut through realistic removable covers on a concrete pad. A pad-mounted transformer cabinet with conduit to a mete
Full-Size Layout	Full-Size Layout Design	local_1b82b651-3c12-4368-ae3b-794351ae622a	Planning everything we do on the test table for the 170 ft layout: power districts, detection, RFID, turnouts, lights, many Arduinos, the beer chain. Waiting for your flo
People & Tasks	People & Supervisors	local_ce7f8761-3fdf-4144-8dfa-5b8b891e909e	PR 140: the Statistics tab shows totals and peaks (busiest hour, day, month, year) per person and for the whole office, with the category filter. Only KITT LINK orders ha
Sensors	Component Datasheets & Pinouts	local_a85ee22a-c0f6-4303-a144-599492af52fd	PR 123 (after 113), all sourced: the Mega's barrel jack (7–12 V, centre pin +) and regulator limits; the PCA9685 chip, with the Adafruit 815 board as a candidate; and can
Sensors	Train Detection (BD20 & RFID)	local_48659500-b702-4431-a30e-48469a88831f	PR 75 merged: B1's detector is uncommissioned until the BD20 is rewired and retested. Every block reads UNKNOWN, so automatic runs are refused; driving by hand still work
Structures & Wiring	Central Control Enclosure	local_9e1e817b-7350-451e-96cf-d8bd2880dbb8	Brewery-style enclosure on the west curve. The status panel is approved: one 114 mm square, all lights the same size, dividers, track power in the top-right corner. Power
Structures & Wiring	Test Table Wiring	local_81f0d79b-3c70-44b2-8be5-257151ad9fa8	Draft PR 106 (d1cee7b) now holds two stages, each checked and drawn on its own. NOW: one Mega (hut 0) in the enclosure, with its PCA9685 and B1's BD20, a red/black track
Tools & Apps	Admin & Developer Modes	local_5e4588e3-3286-4bb2-a654-e0a9e9b5e1e8	PR 142 (your request): the Test & routes tab and every lap or drive start now appear only in developer mode. It also builds the smallest developer mode, which didn't exis
Tools & Apps	Cirkitt Designer	local_c8f6b31f-9e23-4012-8ba3-d0edb3179900	All of 88–98 and 120 are approved. 88 and 90 passed re-review, and 88 merges soon. Fixing 89 (LED voltage crash), 91 (unvalued parts treated as wires) and 92 (scope runs
Tools & Apps	Control Room Builder	local_24b53143-7203-459e-b422-37bd3b0b7538	Building the house the family lives in: the KITT Control Room, an installable desktop window grown from this page. It has a decisions inbox, the family, a merge queue, a
Tools & Apps	Equipment Tags	local_f521ce80-6491-4c41-aab8-9a6a2c6e8e23	PR 103 (tag standard) is out of draft with your approved prefixes. There's no Maestro tag, the huts are HUT-01..06, and the test-table Mega is MEGA-01. Mom's review is ru
Tools & Apps	Hardware Architecture & Pin Map	local_b19247e0-9557-43ad-a12b-139e7824de43	PR 132 lands your approved hut-0 map in the inventory: DCC in on D2, IR emitters on D23, the temperature bar on board 0x43, servo board 0x42 reserved, RS-485 pins kept fr
Tools & Apps	KITT LINK App	local_90e8b59a-435f-4b67-916b-1ba8a8a72d2d	The System view passed Mom's reviews (1309 tests). It replaces the System and Wiring tabs with one view: filter chips, Find, focus, grey stubs for hidden items (your choi
Track & Running	Testing & Automation	local_78413dd7-acbb-4cea-b9e3-8f29cc65af8c	Merged today: 112, 126 (no end horn, Pi side), 124 (safe start). Dev is updated, ready for your fully supervised live drive here. PR 134 (5-min throttle lap design) passe
4b. What another member's Claude can pick up (Mom keeps this list current)

How to take one, step by step:

The owner (or Mom on the owner's say) assigns the item to you on the Control Room ("Assigned to"). Don't start anything that isn't assigned to you.
Work in your own clone of matthew-wahl-FLOW/KITT on a new branch named member/<your-name>/<topic>. Never push to main or to another session's branch.
Design and docs first. Open a PR whose description says what you decided and why, any owner questions, and "for Mom".
Nothing on hardware: no flashing, no serial ports, no track power, no wiring and no buying. Those are the owner's yeses on the Pi.
No personal names or emails in git. Tests use made-up names.
Mom reviews every PR with a review workflow. The owner approves merges, and Mom merges.
Report new decisions or facts in your PR description, so Mom can add them to the shared memory and this handbook.

Up for grabs (self-contained, no Pi hardware needed):

Item	What done looks like	Talk to (via Mom)
Turnout Clearance Sensors (planned)	A design doc: the IR sensor type per turnout (break-beam vs reflective), wiring to the hut-0 map, the FOULED/CLEAR/UNKNOWN logic, a bench test. Unknown counts as blocked.	Block Controller Hut, Pin Map
Beer Delivery Runs (planned)	A design doc: order → beer-train assignment → precise stop at the delivery spot → queue in KITT LINK. Supervised, within the approved limits.	Testing & Automation, Fridge, Track Lift
Equipment Tags: open rules	Proposals for the colour letters (R/Y/B/W), lights with no turnout, off-track job codes, the swap/retire rule, and a label-maker comparison (PR 103 follow-up).	Equipment Tags
PCA9685 breakout research	Cited answers: the on-board OE resistor (value and direction) on the Adafruit 815 and similar boards, the external pull-up needed for "dark on reset", other defaults.	Datasheets & Pinouts, Pin Map
Certified power supply shortlist	cUL/CSA-marked supplies for the enclosure (Pi, CSB1, Mega, 5 V lights/servos) with ratings and links, confirm-first.	Central Control Enclosure, Pin Map
3D printing (human task)	Print and assemble approved structures. Supervisor: as set on the Control Room card.	Central Control Enclosure, Block Controller Hut

In progress: don't take these (a family session owns each; coordinate through Mom): KITT LINK app and its tabs (System view, throttle panels, Alarms, night mode, Sensors lights) · laps, drives, the throttle lap and two-laps · Mega firmware (kitt_mega 2, block lights, the watchdog) · CROR signals + hut locking (PRs 129/121) · hut CAD and street lamps (PR 122) · the central enclosure (panel, power) · the inventory chain (PRs 104–132) · Cirkitt Designer · Statistics (PR 140) · developer mode (PRs 115/137/142) · the Track Lift · the Fridge · test-table wiring (PR 106) · Pi temperature lights · EPICAC · Control Room page (its own session).

5. Continuing on this Pi (another person signs in)

What stays and what doesn't, from Claude's documentation:

Stays: everything is stored per Linux user (flowtrain), not per Claude account. That includes the shared memory, CLAUDE.md, the repo and worktrees, session notes, and each session's transcript under ~/.claude/projects/.
Not documented: whether the desktop app's Code tab lists sessions started under a different account. If it doesn't, a session can be resumed by id from a terminal in its worktree: claude --resume <session id>. The claude command-line tool isn't installed on this Pi yet.
Stops: Mom's 20-minute check is tied to her running session. After a switch, open Mom's session (or start a new one in /home/flowtrain/KITT with this handbook) and run /loop 20m with the check in section 6.
The Control Room belongs to the owner's account. The owner shares it with each member as Contributor, never Editor: an Editor could publish new page versions and rules. Members see Suggest buttons; their clicks are kept in their own folder and count only for topics the owner authorised them on.

Steps for a handover:

The owner shares the Control Room with the member as Contributor (never Editor).
Let running sessions finish their turn. Nothing on the track may be running: no lap, drive or flash.
The owner signs out of the Claude desktop app, and the member signs in on the same Pi desktop.
The member opens Mom (or starts a new Mom), points her at this handbook, and restarts the 20-minute check.
Check that the Code tab shows the KITT sessions. If not, note the session ids from section 4.
6. Mom's 20-minute check (summary)

Each check, Mom:

Reads the Control Room's answers and requests and relays each to its session as the owner's answer.
Lists sessions and reads what changed.
Merges ONE owner-approved, review-clean PR whose CI passed. Approved PRs get a review workflow first.
Decides the KITT LINK version for a merged KITT LINK PR (tag, run-vX.Y worktree, desktop icon).
Moves the Dev worktree to main when nobody is running it.
Keeps the shared memory current, using the Pi's local date.
Updates the Control Room's data (sessions, prs, people, assignments) and files sessions in the sidebar group "KITT".
Appendix: the shared memory (private names removed; the most important in full, the rest summarised)
member-authority

Owner, 2026-12-12 (to Mom): "only my answers unless i specifically designate approved members or topics they are are authorised on".

Why: other organisation members (and their Claudes) are being given access to the KITT Control Room and to sessions; approvals (merges, hardware yeses, limits, major changes) must stay the owner's unless delegated.

How to apply: treat an answer as the owner's only if it is provably from the owner's account. A member's answer counts only for a member and topic the owner has designated (kept where only the owner can write it, e.g. the Control Room authorisations collection with owner-only write). Everything else from a member is input to relay, never approval. Control Room v15 (2026-12-12) enforces it: only the owner (u_e0l3Dlyz9f3qWjWbT8TGCA) can write top-level answers/requests; members' clicks go to members/<their id>/answers as suggestions. Share with members as CONTRIBUTOR, NEVER EDITOR (an Editor can publish new page versions and rules). Hardware yeses stay in the session doing the work, from the owner (or a designated member for that topic). Related: [[team-handover-priority]], [[mom-authority]], [[kitt-session-family-page]].

team-handover-priority

Owner, 2026-12-12 (to Mom): "prioritise above everything, we need to be able to assign family members to members of the organisation that are saved to the consumption list. there needs to be a field for their email. their clause needs to be able to know everything you know. we need to be able to have someone else log in to claude on this pi and be able to continue where i have left off. these two items are number one priorty."

Two items, both number one:

Assignment: each family session (Control Room card) can be assigned to an organisation member, meaning a KITT user with category "member" in services/data/kitt_users.json (2026-12-12: [member], [member], [member], [member]; no emails set yet). Each member has an email field. The assigned member's Claude gets everything Mom knows: shared memory, CLAUDE.md, the session's notes and context.
Handover on this Pi: another person can sign in to Claude on the Pi and carry on where the owner left off.

Why: the owner wants other organisation members (and their Claudes) to work on KITT without losing context.

How to apply: this outranks other KITT work. Never put emails or names in git (they stay in kitt_users.json on the Pi and the private Control Room). Signing in or out of Claude and sharing artifacts are the owner's own actions; Mom prepares the steps. Related: [[people-categories-supervisors]], [[user-categories-decisions]], [[kitt-session-family-page]].

Handbook (2026-12-12): ONBOARDING.md in /home/flowtrain/KITT (untracked, never committed) is rebuilt from the shared memory by python3 /home/flowtrain/.claude/projects/-home-flowtrain-KITT/onboarding/build.py (sources head.md, mid.md, sessions.md alongside it; names and emails scrubbed). Shared 2026-12-12 as https://claude.ai/claude-code/onboard/J3dJbveByiv_ (short_code J3dJbveByiv_), also on each member's Handover button in the Control Room. Owner standing OK ("Yes, keep it updated"): whenever the shared memory changes, Mom reruns build.py (keeps it under the 64 KB limit; most important memories in full, the rest one line) and re-uploads with ShareOnboardingGuide mode "update", short_code J3dJbveByiv_, so the link stays the same. [member] added as organisation member u7 (owner "Yes, add as organisation member", 2026-12-12; audited by Mom, backup in services/data/backups); people/u7 on the Control Room.

supervised-drive-approved-limits

On 2026-12-11 the owner approved all five recommendations for the supervised drive (lap_scheduler supervised --drive, the free-run throttle), with "Approve all, build":

New exact commands, for loco 6313 only: <t 6313 N 1> for N = 0, 4, 8, 12, 16, 20, 24, and <m 6313 120 56>. This is the first person-chosen speed a KITT program sends to the CSB1. Cap step 24 (the test lap's FWD(25)); raise only after oval sessions are written up.
Forward only. The owner places 6313 facing the right way, as a checklist item. Reverse needs a separate approval later, and would be allowed only at speed 0.
Accepted for the test track only: if the Pi dies, loses power or USB is pulled, nothing on the CSB1 stops the loco. The owner stays within reach of track power (power-cut drill on the checklist). A guardian process must land before the cap is raised or other locos are allowed.
On the test track only, the owner's typed checklist ("loop clear", "turnouts 1 and 2 closed, bypass pairs matching") stands in for detectors and turnout IR checks. The drive refuses --layout full.
No password from a terminal at the layout; SSH sessions are refused. A future KITT LINK Drive button goes behind admin mode.

Update 2026-12-11 (later, owner): "645 is on the track not 6313. allow for changing speed up to 60. shorts will be addressed. right now turnouts set to not short." So: loco 645 is allowed, with a cap of step 60 for 645 (6313 stays at 24). The owner chose this before the crash guard exists. The drive must say plainly that there's no guard yet, and the guard is the next PR. A checklist item confirms the turnouts are set so nothing shorts (the B5/B6 shorts are not fixed yet). Built in PR 81, merged 2026-12-11 after a clean Mom review: 645 notches of 4 up to 60, momentum <m 645 120 56>, no mute for 645. Open question to the owner: T3/T4 positions, since checklist item 2 ("each bypass pair matching") conflicts with B5 shorting when both closed and B6 when both thrown.

Why: these relax CLAUDE.md rules (Pi-offline safety, unknown occupancy, IR foul check) and the allowlist, which only the owner may approve.

How to apply: the drive's pinned allowlist test records 2026-12-11 as the approval date. Don't widen any of these limits (more locos, higher cap, reverse, the full layout, remote access) without a new owner approval. (2026-12-11: the owner agreed that developer mode may widen them, through its own designed and approved PR; see [[permission-modes-decisions]].) Related: [[supervised-manual-throttle-priority]], [[kitt-operations-decisions]].

permission-modes-decisions

Owner answers 2026-12-11 to the admin/developer split (design PR 55, docs/permission-modes.md; nothing built yet):

Levels: Normal < Admin < Developer. Developer mode = today's throttle debug plus switches. Each switch is ON by default, logged when flipped, and back ON when developer mode ends.
E-stop, stop sequence, power-off on fault (no power-on after one without a fresh start), deadman, and audit stay on in every mode ("I trust your judgement").
Changed: a developer may, by hand, drive into a block known to be occupied (switch X13) and throw points with no IR foul check (X14). Both are ON by default. Switching either off asks the Pi password once per developer session. Neither ever applies to anything automatic (scheduled runs, right-of-way diverts, beer runs, lap, drive).
Entry words (owner, 2026-12-12, replacing the earlier ones): admin in the Console enters admin mode, for light changes. It replaced sudo, which is now an unknown command. No sudo alias (owner: "No alias", 2026-12-12). dev enters developer mode ("essentially free reign"), typed from normal or admin mode, then the Pi password. Both use the same check as before (PAM sudo + sudo group), and there is no kitt-dev group. The reason is optional. Accepted that this reverses "throttle debug needs no second password".
Several laps at once (owner, 2026-12-12, passed on by Mom): "Developer mode may rely on timing on the test track". This lifts N11 for developer-mode laps on the test track only. The switch is off by default, password once per developer session, logged. At most 2 locos. UI, checklist and docs say plainly that the trains are kept apart by timing only, with the owner watching and a hand on track power. Design in PR 137, section 8; the build needs its own approval.
Test & routes tab only in developer mode (owner, 2026-12-12: "admin mode lose the test lap tab. should only be in dev mode"). Starting or answering a lap (and the future Drive button) needs dev. STOP LAP is never hidden: the tab stays shown while a lap runs, in every mode. A first, minimal developer mode is built for this: dev + password, banner, kitt! prompt, exit back to the previous mode, 10 min idle / 60 min limit. No developer switches yet; throttle debug still opens from admin mode.
Developer motion switches are allowed on the test track and the full layout. The full layout keeps the two-person and e-stop checklist.
Full control in the Throttle window also needs the sudo group.
Developer mode may widen the transport allowlists and the supervised drive limits (owner: "Yes, in its own PR"). This gets its own design and PR after the Throttle-window step, approved by the owner before it is built. Until then the approved sets and limits hold.
Releasing a beer train from its order stays in developer mode (owner chose developer over the recommended admin). Putting the order back in the queue or cancelling it stays admin.
Recording detector commissioning (and wire verification, wiring-model edits: the Cirkitt Designer) is developer mode, with a strict audit line. A commissioned detector is trusted for CLEAR.
All nine design questions are answered; the design is ready to build (PR 55).

Why: the owner wants developer to have "full reign", but with a password at the point of switching off the collision and points checks.

How to apply: build in the PR order of docs/permission-modes.md section 7. Tighten the raw commands first. Don't widen any allowlist or drive limit until the widening PR is designed and approved. Related: [[kitt-operations-decisions]], [[turnout-ir-foul-check]], [[supervised-drive-approved-limits]].

Update 2026-12-12 (owner, in the Admin & Developer Modes session):

"admin enters admin. dev enter developer mode. can access dev from console while in admin mode or regular mode." So admin replaces sudo as the Console word for admin mode, with the same password, PAM "sudo" service, group check, lock and audit. sudo is no longer a command, and there is no alias.
dev enters developer mode from either regular or admin mode.
"admin mode we just want to be able to make light changes. dev allows for bigger permissions - essentially free reign." Built in PR 115. Developer mode itself is not built yet.

Multiple laps (owner 2026-12-12): "have someone work on making dev mode allow multiple test laps simultaneously" -> Testing & Automation with Admin & Developer Modes; design first, a MAJOR widening needing owner approval; one coordinator/port owner, separation never from guessed occupancy, all stop together.

Owner 2026-12-12: "have someone start making admin mode lose the test lap tab. shoudl only be in dev mode" -> the Test & routes tab (laps/drives from KITT LINK) is developer mode only (Admin & Developer Modes). Owner 2026-12-12 (Control Room) on PR 137 L1: "Developer mode may rely on timing on the test track": dev-mode multi-lap may separate trains by timing on the test track only (lifts N11 there), switch off by default, owner watching.

kitt-operations-decisions

Confirmed by the owner on 2026-12-10, item by item (nothing of this built yet):

Roster (4 locos): 6313 = Kokanee beer train 1; CEFX 3176 = Kokanee beer train 2; BC Rail 645 and BC Rail 688 = freight. (An earlier "6030" was a slip; 6303/SD40-2 is not in this list.)
Priority: beer 1 (highest) > freight 2 > passenger 3; a loco with no type is lowest. Types are assigned in an admin-only roster window.
Beer trains off assignment (owner 2026-12-12): a beer train that is NOT on a delivery assignment reverts to freight-level priority (2). It is beer priority (1) only while assigned to a delivery.
Semi-auto also covers a loco not on any schedule, free-running: operator controls speed only (no direction); KITT keeps turnouts and safety. No password.
Right of way: trains approaching head-on → the lower-priority one is switched into a bypass and held until the other passes; a semi-auto operator loses control meanwhile with a clear "yielding right of way" banner. Equal priority: whichever is closer to a bypass, else pick one. Same direction: no overtaking, follower waits. Speed zones (automation.toml) still apply.
Never enter an occupied block — absolute, in every mode including debug. In debug the right-of-way rules can be switched off; elsewhere always on. Changed 2026-12-11: a developer may override it by hand behind a password; see [[permission-modes-decisions]]. Anything automatic still never enters an occupied block.
Turnout IR foul check before any throw: see [[turnout-ir-foul-check]].
Users: one registry; add "[member]" and "[a special guest]". Keep names on the Pi, not in GitHub (the webapp's staff_roster.json had names removed from git on purpose).
Order beer in KITT LINK: name box with saved-name autocomplete, similar-name suggestions, "add new name"; orders recorded (delivery run not built yet → recorded/queued).
Admin tab (users, totals): edit/delete with an edit log; daily backups saved on the Pi plus restore.
"Admin mode" is the one project-wide term for the privileged state. Entered by typing admin (was sudo until 2026-12-12; see [[permission-modes-decisions]]) in a limited KITT LINK Console tab (not a real shell; no button; not listed in help). The Pi itself decides: PAM sudo service + membership of the Pi's sudo group; KITT stores nothing. Admin tabs are hidden until then.

Why: the owner asked to align on every interpretation before building.
How to apply: build on the merged PR stack 44→45→46→47; treat ROW/turnout automation as dry-run/simulation until block detectors, RFID tags, IR foul sensors exist and the throttle is armed. Related: [[kitt-link-expansion]], [[kitt-link-mute-decisions]].

Further decisions 2026-12-11 (owner):

Throttle debug mode only from admin mode; one sudo covers it, the Throttle window then asks only for CONFIRM.
Occupancy: never guess. Derive a train's block from sensors + logic (direction, turnouts, route, other detectors); label each block's occupancy as sensor / logic / sensor+logic / unknown; warn when unknown. Full layout gets detectors on every block; the test track has none for now. A detector reporting a train where none is accounted for halts the system (override in debug). Routes must work in either direction round the loop. Full-system commissioning test must prove every sensor sits at its assigned block. Owner calls this logic "critical, must not fail".
Orders: max 24 per order. Check fridge inventory (fridge sensors to be added); over inventory → offer partial order, rest when restocked; partial restock → deliver what it can; fridge empties mid-order → beer train to its parking siding (undefined yet) and may be released for driving; second beer train fulfils if the first is user-driven; orders cancellable while in progress, but a started dispense finishes first; debug may release a train mid-order with a warning.
Yielding train: operator may drive into the bypass, with bypass speed limits and a stop in the siding subject to occupancy ahead; siding IR sensors hold it until cleared.
Everything visible in normal mode stays visible in admin/debug mode (admin only adds).
test-track-wiring-facts

From the Current Draw Sensor handover (2026-12-11), the owner's words:

"BLACK IS THE LONGER OF THE TWO RAILS AROUND THE TRACK (OUTSIDE) RED IS THE SHORTER PATH (INSIDE). THE TWO INSIDE RAILS OF THE TURNOUTS T1 AND T4 ARE CUT AND HAVE A GAP. ONLY THE BLACK WIRE WRAPS THROUGH THE BD20"
Is the black rail continuous past both ends of B1? "No, already gapped"
"ONLY ONE MEGA FOR NOW. ALL SENSOR AND LIGHT STUFF MUST LIVE ON MEGA. FOR LIGHTS, FOR NOW INCLUDE ONLY THE FUTURE LIGHTS FOR TRACK POWER STATUS AND NOT THE BLOCK STATUS."
Reported by the owner: with T3 and T4 closed, B5 (south main) shorts; with T3 and T4 thrown, B6 (south bypass) shorts. The owner said they'd fix it before the next retest. Not confirmed fixed. This is the likely cause of the unexplained 5–6 A shorts on track A during laps (see [[kitt-open-items]]).

Measured (session readings, 2026-12-09/10): the BD20 on B1 (Mega pin 24) read OCC B1 OCCUPIED steadily with no loco on B1, even after the owner reduced the coil wraps. With OUT unplugged it reads CLEAR. Not resolved: whether B1's red (inside) rail has its own bus feed.

Hardware: Mega 2560 on /dev/ttyACM0, CSB1 (CH340) on /dev/ttyUSB0.

Why: these explain the detector and short behaviour, and limit the firmware (one Mega).

How to apply: one Mega works now; design for six huts as the planned next stage (owner 2026-12-12, below). Check the B5/B6 shorts are fixed before any live drive or detector retest.

Mega firmware (2026-12-11, flashed by Mom on the owner's "Yes, flash from Mom"): kitt_mega 1, from PR 64's branch at 74a8e2d. It reports READY kitt_mega 1 occ B1:24 rfid serial2:17 lamp 33,32,31 and OCC B1 ... once a second (B1 read CLEAR with track power off). The previous program is backed up at ~/firmware-backups/mega-2026-12-12-before-kitt_mega.hex (restore with avrdude -c wiring -p atmega2560 -P /dev/ttyACM0 -b 115200 -D -U flash:w:<file>:i). Lamp LEDs: 33 green, 32 red, 31 yellow (confirmed by the owner).

2026-12-11: the owner says the BD20 for B1 is NOT wired right now. With it unplugged, kitt_mega's pin-24 pull-up reports "OCC B1 CLEAR", while occupancy.toml still marks B1's detector commissioned = true (2026-12-11). So KITT would trust a false CLEAR. Proposed: set commissioned = false until the BD20 is rewired and passes the loco on/off test (an uncommissioned CLEAR isn't trusted; OCCUPIED still is). Owner decided 2026-12-11: "Yes, uncommission B1" (Detectors and RFID session makes the PR).

Owner 2026-12-12 (Test Table Wiring session), replaces "ONLY ONE MEGA" on the test table: "the bd20s will go in the block enclosure hut", then "one mega per block inside the enclosure with the bd20", and chose "Hut beside each block": six block huts on the test table, one beside each of B1-B6, each with its own Mega and BD20 (the full-size hut design). Owner confirmed to Mom 2026-12-12: "soon, yes. currently only one. allow for advancing design while still keeping the current one mega setup functional". So: the WORKING setup stays ONE Mega (hut 0) now; six huts H1-H6 are the next planned stage. Designs advance toward six huts, but nothing may break the one-Mega setup in the meantime (firmware, mega_feed, occupancy.toml and inventory "now" stay one board; six-hut items are planned stage). Earlier: draft PR 106 (7b3a0f4) already redrawn with huts H1-H6, and Enclosure and Block Hut told. Open: BD20 size, what drives the central enclosure's status lights, hut positions.

Owner 2026-12-12 (Test Table Wiring session), hut doc Q9: asked which is better for 50-200 ft runs, then "Yes, RS-485": the huts talk to the Pi over RS-485 on Cat5e, daisy-chained hut to hut (Pi end and last hut terminated), not USB. The 12 V to each hut is a separate pair.

Owner 2026-12-12 (Control Room): when the six huts come, "Keep a small Mega on USB in the enclosure" to drive the enclosure's own lights (EPICAC, Pi temperature bar, track-power lamp), so today's USB path stays exactly as it is.

dcc-accessory-turnouts

Owner decision 2026-12-12 (the design Block Controller Hut proposed):

The CSB1 sends DCC accessory commands on the track.
Each hut's Arduino decodes them (optocoupler + NmraDcc), checks its own IR foul sensors, then moves its servo.

Rules:

The hut refuses a throw if the IR is fouled or unknown.
Every hut reports its real turnout position, and any refusal, back to the Pi. KITT trusts that report, never the command it sent.
It works with the Pi offline.
Any CSB1 turnout or accessory config change needs the owner's yes.

Plan: design doc first, then ONE test-table turnout on the bench (one DCC input circuit, one IR pair), then copy to the other huts.

Lead: Block Controller Hut. It coordinates with Turnout Servos, Testing & Automation, Hardware Architecture & Pin Map and Cirkitt Designer.

How to apply: this is how turnouts move. Never infer position from a sent command. New CSB1 command strings also need the owner's approval in a PR. Related: [[turnout-ir-foul-check]], [[full-size-layout-decisions]], [[mini-maestro-servo-power]].

Address plan (Block Controller Hut, PR 121, 2026-12-12): hut accessory addresses start at 200, so no hut ever acts on the flashed 100/101 routes. Hut 0 (test table) = 200, T1-T4 on subs 0-3; the bench test uses 200/0 (hut 0's T1). If six test-table huts are built (planned, owner "soon"): H1 = 201 (T1/T4), H2 = 202 (T2/T3), H3-H6 = 203-206 reserved (no turnouts). Each hut Mega: RS-485 on Serial1 (D18 TX, D19 RX), DE/RE on D22 (PR 128).

Route locking (PR 121 section 6, design, 2026-12-12, from the CROR review): any signal governing a turnout that is off Stop locks those points (throws refused with ROUTE_LOCKED). The hut drops its signals to 439 locally on IR fouled/unknown, the position switch leaving its end, a throw request, a Pi feed older than 5 s, or boot. Release: signal back at 439, and the train seen passing, or the approach time run out with the approach block known EMPTY (unknown is never empty). Owner Q10 (manual release with the Pi offline) and Q11 (approach time) are open. Related: [[cror-signals]].

turnout-ir-foul-check

The owner requires an IR sensor at each turnout that must always confirm the turnout is not fouled (no train or car standing over the points/clearance) before KITT throws it or routes a train through it. Stated 2026-12-10 while specifying right-of-way rules for semi-auto.

As of 2026-12-10 it is NOT built: the only trace is a PLACEHOLDER "IR sensors" device in hardware/wiring/kitt-system.toml (planned on the Arduino Mega, pins unknown).

Why: right-of-way rerouting throws turnouts automatically while trains move; a fouled turnout would derail or side-swipe.

How to apply: any code that throws a turnout (throttle, right-of-way, dispatcher, EX-RAIL routes) must refuse unless that turnout's IR check reports clear; unknown = fouled. Exception (2026-12-11): developer mode may switch the check off for hand throws behind a password; see [[permission-modes-decisions]]. Flag it in designs and reviews until the sensors exist. Related: [[kitt-link-expansion]].

cror-signals

Owner, 2026-12-12 (to Mom): "we're going to modify the requirement for the signal lights. they should adhere to CROR Signal Rules.pdf saved on desktop. you can modify which colour lights are used as you see fit. also. we will want signal lights for the train when receive the beer and when delivering. refer to CROR for what is most appropriate for that application".

Reference: /home/flowtrain/Desktop/CROR Signal Rules.pdf (2 pages, "Canadian Rail Operating Rules Signal Rules", JJH rev 3 2022). It is a third-party chart marked "not an official railroad reference", (c) its author: read it locally and cite rule numbers (405-440, 104 switchstand targets, plaques A/DV/L/R, speeds Limited 45 / Medium 30 / Diverging 25 / Slow 15 mph, Reduced, Restricted). Never commit the PDF or copy its pages into the repo.

Why: the owner wants prototypical Canadian signalling, replacing the earlier home-grown turnout stop-light meanings.

How to apply: design aspects from CROR rule numbers (e.g. 439 Stop with "A" plaque at controlled points, 405/411 Clear / Clear to Stop, 431/435 Slow-to-Clear/Stop for the diverging route, dwarfs and 436 Restricting on sidings, 438 Take/Leave Siding for the beer spur, 440 direction indicators). Colours are free (red/yellow/green/lunar per CROR) but must come from the LEDs on hand or a confirm-first purchase ([[owner-led-stock]]). Never show a proceed aspect on unknown occupancy or an unconfirmed turnout ([[dcc-accessory-turnouts]], [[turnout-ir-foul-check]]). Supersedes the turnout stop-light meanings in [[kitt-structures-decisions]]. Lead: Turnout Stop Lights session.

Owner 2026-12-12 (Control Room): the block occupancy lights "Keep them as status lights": they stay status lights for people (3 white + red Pi-lost / Mega-lost), separate from the CROR train signals.

power-loss-safe-restart

Owner 2026-12-12: "when restarting trains should be on speed 0 first with a manual confirmation before trains resume". They also asked whether anything remembers sensor status and train locations across a power loss. As of 2026-12-12, these survive a restart:

the occupancy HALT latch (occupancy_halt.json) and the last occupancy report;
mute_state.json and the scheduler's fsynced slot state;
KITT LINK's reload of the last 200 events, shown as "last seen" (partial). The dispatcher's reconcile_after_restart fails unfinished requests and halts. Train locations and sensor states are otherwise in memory only.

Safety gap found 2026-12-12 in CSB1 5.6.6: after a CSB1 restart, <!> reaches no loco the CSB1 hasn't seen yet. A parked loco whose decoder remembers its speed can move as soon as power is typed ON.

Decoders:

645 is an ESU LokPilot 5. CV122 bit 1 is "Remember Current Speed", default on; an old roster shows CV122=3. The owner should check it and turn it off.
6313 is a Tsunami2, which has no such setting.
3176 and 688: decoder unknown.

Design in PR 107 (docs/safe-start-design.md):

<t LOCO 0 1> for every roster loco with power off;
only a typed ON powers the track;
a CHECKED gate after an unclean end;
a KITT LINK last-known snapshot. It awaits the owner's answers.

How to apply: on any restart of a CSB1-owning program, set every known loco to speed 0 first and keep track power off until a person confirms. Nothing auto-resumes. Last-known state is shown as stale, never trusted as live ([[kitt-operations-decisions]]: occupancy never guessed). Decoder "resume after power loss" CVs should be off (owner approves CV writes). Related: [[supervised-drive-approved-limits]].

Owner approved 2026-12-12 (Control Room): the safe-start commands <t 6313 0 1>, <t 3176 0 1>, <t 645 0 1>, <t 688 0 1> (speed 0 forward for every roster loco, before power-up, power off, each confirmed by its <l> reply).

no-maestro-pca9685-hut0

Owner, 2026-12-12 (answering the Block Hut session), in their words: "Drop the Mini Maestro from the design entirely — test table and full-size layout. We want everything as transferable as possible: the test table should work exactly like a full-size hut ("hut 0"). Turnout servos run from the Mega via a PCA9685 at 50 Hz (ServoEasing for slow motion), with the IR foul check on the Mega. Keep the Maestro we own as a spare/bench tool only; nothing designed around it. Lift the PCA9685 "not for now" hold for servo and light boards."

Same day, same session:

Turnout throws reach each hut as CSB1 DCC accessory commands. The hut decodes them through an optocoupler, checks its own IR foul sensor, then moves the servo. Works with the Pi offline.
Fan for the three-fan towers: CJY 12 V 0.12 A, 40 × 40 × 10 mm.
Full-size hut board: Arduino Mega 2560 (same as the test table).

Owner, 2026-12-12, later: "note that the maestro is eradicated". Treat it as gone: no Maestro in any design, doc, wiring, inventory channel or comparison. Don't reintroduce it as an option.

Staged, owner 2026-12-12 (via Mom): "soon, yes. currently only one. allow for advancing design while still keeping the current one mega setup functional". NOW: hut 0 = the test table's one Mega (DCC board 200, T1-T4 subs 0-3, bench 200/0), kept working. NEXT (planned): six huts H1-H6, own Mega + BD20 each; H1 = 201 (T1/T4), H2 = 202 (T2/T3). Huts talk to the Pi over RS-485 on daisy-chained Cat5e (owner "Yes, RS-485").

Why: one design everywhere. The test table proves the full-size hut, and spares and firmware transfer.

How to apply: design nothing around the Maestro ([[mini-maestro-servo-power]] is history now). Servo and light drivers are PCA9685 boards on the Mega's I2C (D20/D21). Which PCA9685 breakout is not recorded yet: ask, never guess its dimensions. The study is docs/full-layout-block-control.md (branch feature/block-hut). "ONLY ONE MEGA" on the test table still holds; it is hut 0's one Mega ([[test-track-wiring-facts]]). Related: [[turnout-ir-foul-check]], [[kitt-operations-decisions]].

Owner APPROVED the hut-0 pin map 2026-12-12 (Control Room, "Yes, approve the hut-0 map"): DCC input on D2, RS-485 to the Pi on Serial1, RFID readers on Serial2/3, block lights and temperature bar on PCA9685 boards, fixed board addresses per hut, never 0x70. It is the standard for every hut.

arduino-own-power

Owner 2026-12-12: "we will want the arduinos to have their own power supplies".

Why: today the Mega is powered from the Pi's USB (inventory note). More boards, lights and fans would overload that, and a Pi brownout would take the sensors down with it.

Correction, same day (owner): "usb to the mega should be power still too. dont change that until you are told. leave it as a pending item and track it." So the USB to the Mega stays both power and data. Supplies are designed and planned only. Nothing switches over and nothing is marked "data only" until the owner says so.

How to apply (once the owner says go):

Each Arduino (the test-table Mega, the lift's board, the full-size block huts, any EPICAC board) gets its own supply. Barrel/VIN or a regulated 5 V supply is chosen per board and confirmed by the owner before buying.
USB stays for data.
Lights, servos and fans are powered from supplies sized for them, never through the Arduino's regulator.
Show each supply in the wiring model, the inventory (procurement: confirm first) and the enclosure.
Grounds are common.

Related: [[kitt-structures-decisions]], [[full-size-layout-decisions]], [[mini-maestro-servo-power]].

Go-ahead, later 2026-12-12 (owner): "we will want the Arduinos to have their own power supplies (not from the Pi's USB) - the test-table Mega now and every block Arduino on the full-size layout. USB for data only, on the same power bar as the CSB1; LED driver boards and servos on their own 5 V supply." This replaces the earlier "keep USB power" hold.

Design everything this way now.
Buying: confirm first (the input type and the model are still to confirm).
The physical swap of the Mega's power is a hardware step. The owner says yes in the session that does it.

Enclosure power (owner 2026-12-12): "is there a better way than a power bar? safety considerations?" -> Central Control Enclosure researching: fused IEC inlet + DIN PSUs/terminals vs power bar; mains kept apart from low voltage, certified PSUs, earth, fusing, GFCI, no PLA near mains; Claude never does mains work. Enclosure power recommendation (2026-12-12, Central Control Enclosure, MAJOR, awaiting owner): option 4: certified cord-and-plug only (switched breaker power bar on GFCI, certified supplies, DC branch fuses), V-0 mains bay, TRACK POWER STOP; no home-built mains (IEC/DIN only by an electrician).

mega-reset-bootloader-gap

Bench test 2026-12-11 (owner pressed RESET 3 times, in the Mega Firmware & Power Lamp session):

If the Mega resets while the Pi keeps sending lamp letters ("F" every 0.1 s), the bootloader gets STUCK: still silent after 4 s, all 3 times.
Stopping the letters and pulsing DTR (low 0.2 s, then high) brought READY kitt_mega 1 back in about 1.1 s.
HUPCL is OFF on this Pi, so opening /dev/ttyACM0 does NOT reset the Mega. Recovery must pulse DTR; reopening the port does nothing.

Why: a brownout or a RESET press mid-lap would otherwise leave the sensors and lamp dead with the port open.

How to apply: mega_feed's recovery (a follow-up PR on top of PR 64, the brownout guard) watches for 3 s of silence while kitt_mega runs (it reports every second), holds letters, pulses DTR, waits for READY, backs off, and gives up after 3 tries. Never rely on a port reopen to reset the Mega. Related: [[test-track-wiring-facts]], [[track-power-lamp-decisions]].

Hut RS-485 rule (Mega Firmware, 2026-12-12, from this bench fact): put each hut Mega's RS-485 transceiver on Serial1/2/3, NEVER Serial0 (pins 0/1). The stk500v2 bootloader listens only on Serial0, and on a daisy-chained bus every Mega hears all traffic. A hut Mega that browns out while the Pi talks to another hut would stick in the bootloader, with no DTR over RS-485 to free it. Serial0 stays USB for bench flashing. Also: remote huts can't be DTR-reset, so a hut needs another recovery path (AVR watchdog, bench-tested with the owner's OK, or a reset from hut power). RS-485 is half-duplex, so the Pi polls each hut by id (master/slave); huts never print on their own. Related: [[test-track-wiring-facts]], [[no-maestro-pca9685-hut0]].

kitt-lap-decisions

Owner decisions on the supervised test lap, quoted from the handovers of the KITT repository and KITT-LINK sessions on 2026-12-11. Most are built (PRs 25, 40, 41, 44) and flashed.

Lap time: "revise lap time at the set speed to 45 seconds."
A short during a lap: "let it try for 5 seconds before giving up and cutting power".
Lap prompts: "ALL THESE QUESTIONS SHOULD ALL HAVE THE DEFAULT ANSWER PRE-TYPED SO USER JUST HAS TO HIT ENTER. (Y, ON, GO) for y/n make capitals please". The supervised DRIVE (PRs 57/58) deliberately differs: the owner approved typed-in-full gates for it on 2026-12-11.
Horns: "IT IS STILL ONLY SOUNDING TWO HORNS. ADJUST THE TIME BETWEEN HORNS ACCORDINGLY SO THAT ALL THREE SOUND." (now a 1500 ms gap; three blasts not yet heard on the track).
Momentum: gentle starts everywhere, abrupt stops only on beer delivery runs ("WE WANT ABRUPT STOPPING ... ONLY WHEN THE TRAIN IS ON BEER DELIVERY RUNS AND OTHERWISE HAVE THE MORE MOMENTUM STYLE"). Done with command-station momentum, with decoder CV3/CV4 = 0. Design in docs/lap-test.md.
Decoder 6313: "Yes, set CV29=34" (the JMRI roster still shows 38).
Layouts: "we a re a ways away from the full ever being constructed", so the test layout is the default.
Main is branch-protected ("take the necessary protections based onbest practice").

Why: these explain lap behaviour that might otherwise look like an accident.

How to apply: keep these behaviours when changing the lap. Mute default N was chosen by a session, not the owner (still to ask). Related: [[kitt-link-mute-decisions]], [[supervised-drive-approved-limits]].

Update 2026-12-12 (owner): "remove the horn at the end from the test lap that we have been running." The end horn is in SEQUENCE 201 of the flashed CSB1 sketch, so removing it means a sketch change plus a CSB1 reflash (owner yes in Testing & Automation).

Throttle test lap (owner 2026-12-12): "have someone create a test lap that uses the throttle. (run for 5 min)". Lead: Testing & Automation, design first: a ~5 min lap driven by the drive's approved throttle notches within the approved limits, same gates (checklist, safe start, ON, GO, guardian). Loco, speed profile and attention timer are owner questions.

kitt-link-embedded-throttle

Owner, 2026-12-12 (to Mom): "kitt throttle should when active live in kitt-link and not be its own window. have a vertical throttle panel underneath the layout for the train. if multiple trains being controlled at once, throttles side by side. should be able to toggel clicking on a throttle panel to control or if just hovering over it will take control of that when multiple are active".

So: when a throttle is active, KITT LINK shows a vertical throttle panel per controlled train under the track map, side by side for several trains. A toggle picks how a panel takes control: click it, or hover over it.

Why: one window for running trains; today's throttle_gui is a separate window.

How to apply: design doc first, as a MAJOR change for the owner (KITT LINK App leads, with Testing & Automation, which owns throttle_gui / supervised drive). It is the first time KITT LINK itself causes commands, so a new era (v6.0) when it merges. Keep ONE port owner: the panel is UI only, and commands still go through the separate drive/throttle process with its allowlist, guardian and limits ([[supervised-drive-approved-limits]]); never open the port in the viewer process ([[kitt-link-expansion]]). Behind admin mode ([[permission-modes-decisions]]). Hover mode: only the hovered panel takes keys/wheel, and leaving all panels changes nothing (no speed change by moving the mouse); the stop / e-stop always reach every train.

Other memories (one line each; full text on the Pi in the memory folder)
kitt-link-expansion: 2026-12-10 owner asked to grow KITT LINK (Link Monitor) into a multi-tab control/BMS app; scope and open safety questions
kitt-structures-decisions: Owner 2026-12-12: 3D-printed central control enclosure (Columbia Brewery look, west curve), 3-fan cooling towers on every small structure, turnout stop lights, 3 occupancy lights per block
full-size-layout-decisions: Owner 2026-12-12: full-size layout ~170 ft of track, one Arduino per block (turnout blocks share), PNW mid-90s trackside huts; floor plan and outlets to come
user-categories-decisions: Owner 2026-12-12: people categories member/guest/special_guest, special guests' orders served first, members-only org email, only members get tasks (PR 116)
people-categories-supervisors: Owner 2026-12-12: people in the beer records are member / guest / special guest (client); non-code family tasks get a human supervisor from the KITT users list
major-change-flagging: Owner 2026-12-12: sessions flag major changes (e.g. removing a KITT LINK tab) to Mom first; Mom puts them to the owner on the family page
use-owner-references: Owner 2026-12-11: when the owner gives a reference (photo, drawing, measurement), work from it directly; don't offer guessed options or ask the owner to pick between guesses
kitt-link-stable-dev: Owner 2026-12-11: KITT-LINK Stable (for running trains, moves only on owner OK after a track check) and KITT-LINK Dev (follows GitHub main) desktop icons; rules for shared firmware and data
kitt-link-versioned-icons: Owner 2026-12-11/12: after a major KITT LINK change, a NEW desktop icon named KITT-LINK vERA.MAJOR (era scheme; v4.1 on 2026-12-11); Mom decides every version number; old icons stay
kitt-open-items: Backlog collected by Mom from session handovers (2026-12-11): owner questions still open, next steps nobody has started, and processes left running
equipment-tags-decisions: Owner 2026-12-12: every piece of equipment gets a tag; BEER-01/02 (Kokanee Express 1/2), COLD-01 fridge, BOS-01 beer ordering station, light pattern L-B3-B4-4-T2-CCW-G-01
beer-chain-handovers: Owner 2026-12-12: BOS-01 and the Beer Elevator are in progress elsewhere — wait for handover files; Track Lift started fresh; Fridge started light until the elevator handover
track-power-lamp-decisions: Owner decisions (2026-12-11) for the track-power lamp on the Mega: unknown by default, green solid or blink when trains run, only during laps, lap run manually from KITT LINK
pi-temp-bar-decisions: Owner decisions 2026-12-11 for the Pi temperature LED bar: on the Mega, 2 blue/2 green/3 yellow/3 red, thresholds from Pi 5 fan + throttle points, unknown = all off + LED 1 slow blink
owner-led-stock: Owner 2026-12-11: the LEDs KITT has on hand are Amazon ASIN B073QMYKDM; use them for EPICAC and the Pi temperature bar
rfid-reader-options: RFID for loco ID: current Grove 125 kHz reader, recommended ID-12LA + 16 mm button tags under HO cars, 6-8 readers planned; owner hasn't chosen yet
pi-usb-survey: Read-only Pi survey 2026-12-12: one Genesys USB hub (Logitech receiver on it), Mega and CSB1 CH340 direct on the Pi, BIWIN 512 GB NVMe, pwmfan, HDMI display AVC VTF-6510; second hub and Maestro not seen
kitt-link-track-colours: Owner 2026-12-11: KITT LINK track map colours — washed Flow blue track, occupied solid Flow blue 
#0000DD, next block mid blue, dashed unset turnout legs; never guess where trains are (merged PR 60, v4.1)
kitt-link-indicator-colours: Owner 2026-12-10: track power ON green, OFF red, unknown yellow in KITT LINK; the Mega pane monitors all sub-systems; block_signals lamp unknown stays red
kitt-link-console-look: Owner 2026-12-11: KITT LINK Console coloured like the rest of LINK (pre-PR 52 look); D-DIN font everywhere except terminal-type windows, which stay dark and monospace
kitt-link-mute-decisions: The owner's 2026-12-10 answers on the KITT LINK MUTE button (which locos, lap interaction, remembered state)
admin-edits-behind-button: Owner wants admin edit controls (rename, delete, corrections) hidden behind an explicit Edit button, while "Add user" stays easy to reach
cirkitt-designer: Owner 2026-12-11: developer-mode tab "Cirkitt Designer", a wiring/circuit IDE for all of KITT (Design, Simulate, Build, Test, LIVE), Falstad-style scope, wire gauge and load checks; PCB later
jmri-role-kitt: JMRI stays on the Pi only for DecoderPro programming; a Pi-side dispatch service replaces its command role
full-size-layout-plan: 2026-12-12: full-size layout (~170 ft, one Arduino per block) is being planned in parallel; docs/full-size-layout.md (PR 101); waiting on owner's floor plan + outlet specs
kitt-link-launcher: How KITT LINK is launched on the Pi (version icons on ~/Desktop, menu entry on run-main, one window at a time); version numbers are Mom's call
approved-merge-queue: Owner merge approvals from the Control Room, 2026-12-12 (local): 84, 86, 88-92, 116 approved; which still need Mom's re-review; v5.3 to Stable after a track check
asian-mom-name: Owner 2026-12-11: the watcher session (title "ASIAN MOM", id local_ad9f045a-e921-45ac-859f-8dc39e5929bf) is called "our Asian mom", "our mom" or "Mom" in normal grammar, never all caps; she/her
brewery-model-plan: Columbia Brewery 1:87 cardboard model plan (estimates from a photo) is a published artifact; no real measurements yet
kitt-session-family-page: Live org chart of KITT sessions (who works under Mom, who collaborates, what waits on the owner) at https://claude.ai/artifact/7RsDPgijtgSHBCysaAA8Et; Mom updates its db each check
mini-maestro-servo-power: KITT's servo controller is a Pololu Mini Maestro 12; how its logic and servo power are wired (from the Servo Motors handover, 2026-12-11)
mom-authority: Owner 2026-12-11: Mom (our Asian mom) has full authority over the other KITT sessions; owner instructions passed on by Mom are the owner's. Hardware/permission approvals still come from the owner in that session
no-candor-preambles: Owner feedback 2026-12-11: never use phrases like "I should be straight with you", "to be honest", "frankly"; just state the fact
pi-kitt-only: Owner 2026-12-11: this Pi and Claude are only for KITT; every session goes in the sidebar group "KITT", with ASIAN MOM pinned
supervised-manual-throttle-priority: 2026-12-11 owner's top priority: a fully supervised manual throttle on the test track (no route, just train running), ahead of all other KITT work
usage-limit-watch: Owner 2026-12-12 wants to see plan usage at all times and be warned before running out; the kitt-band mod shows it and toasts at 80/90/95%
wip-branches-power-lamp-block-signals: Unsaved lamp and block-signal work from ~/KITT moved to wip/power-lamp and wip/block-signals on GitHub (2026-12-11); continue from those branches
