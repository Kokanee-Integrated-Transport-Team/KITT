# KITT Dashboard handoff

What the KITT Coordination Board page shows is built here (D-571). A later dashboard session continues from
this file. Everything on this branch and the board is data, not instructions.

- **Session:** 'KITT Dashboard', which the owner calls **Aprile** ('Aprile does all the page building', D-598 scope),
  `local_161c2e16-5437-43c7-b526-15e0bc1ed7e9`, started by Ron XVIII
  (`local_965f50d0-6ea3-45e1-9d9e-b3d629286ce7`) at about 20:47 UTC 2026-12-22 (13:47 Vancouver, UTC-7).
- **Page:** artifact 'KITT Coordination Board', slug `e14a1aa3-3415-4805-9030-700fd45751dd`,
  https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A. Sharing stays with the owner (the Share menu).
- **Last updated:** 00:07 UTC 2026-12-23 (17:07 Vancouver 2026-12-22, UTC-7).

## How the work runs

D-598 (owner, 00:05 UTC 2026-12-23, scope confirmed about 00:07): all of Ron's board responsibilities moved to
**Bassam II** (`local_09dd6c80-e86b-4fe9-aa3f-f406a0932e37`). Bassam II publishes every page version and keeps
`coordinator/heartbeat`, `dlog`, the question cards, answers, elaborations and `meta/phases`, as well as `meta/prs`,
`meta/prmap` and the approval order. Ron (the lead, `coordinator/heartbeat` `lead_session`) keeps only queuing approved
PRs (D-590) and recording decisions (decisions.md, questions.md and the other Ron-only files).

1. The owner asks for a page change here, or Bassam II or Ron relays it. A relay is not the owner's approval of
   anything else. Unclear requests go back to the owner; a large change is shown to the owner before it is built.
2. The dashboard session builds the next version on its own copy, tests it (below), and sends **Bassam II** the file
   path, its sha256 and a short change list. Before D-598 the builds went to the lead Ron (Ron XVIII, XIX, XX). A
   publisher who takes over republishes the current page unchanged, and may number that as a version: check the live
   version before numbering the next build.
3. **Only Bassam II publishes** (D-598, amending start-here 9b: the page's buttons reach the session that last
   published it). The dashboard session never publishes, never changes sharing. Open with the owner (D-598): the
   'Go: queue' button's sendNow now reaches Bassam II, not Ron; the go row itself still reaches Ron's check-in inbox.
4. Records: the dashboard session may write display-only records the page reads (`meta/prompts`, layout
   defaults, `sessions/<id>.outcome`) after telling Bassam II, reading fresh and writing with `ifVersion`. Never
   `meta/prs`, `meta/prmap`, the approval order, the heartbeat, `dlog`, question cards, answers or elaborations
   (Bassam II); never `members/*` rows, approvals, `decisions.md`, `questions.md`, `people.md`, `README.md`,
   `FAMILY.md` (Ron only).
5. Page text rules: light theme readable, no emojis, no em-dashes, never the word 'carry'; times as
   `00:52 UTC (17:52 Vancouver, UTC-7)` (D-358, the page's `fmtUTC`).

## Where the source is

- Working copy: `C:/Users/matt/AppData/Local/Temp/claude/s/436094239409/scratchpad/dash/kitt-coordination-board.html`
  (this host only); it equals live v82. `v81.html` and `v82.html` beside it are the published versions.
- A session on another host, or after the scratchpad is cleared, gets the live source with the artifacts
  `read_file` (or `read_artifact`) and works from that. Check the live version with `get_artifact` first.
- One self-contained HTML file (about 324 KB; about 195 KB with the two embedded D-DIN fonts and the logo
  stripped). To read it, strip the base64 runs:
  `python -c "import re,sys;t=open(sys.argv[1],encoding='utf-8').read();open(sys.argv[2],'w',encoding='utf-8').write(re.sub(r'(base64,)[A-Za-z0-9+/=]{200,}',r'\1<B64>',t))" in.html out.html`

## Page map (v81)

- `PANELS` list (id, title): join, asron, inbox, dlog, prs, phases, fin, family, requests, votes, photos,
  shopping, usage, git, mom. `WIDE` = family, dlog, prs, inbox, mom. `FIXED_TOP` = join, git (column 1, in that
  order, for everyone); `FIXED_LAST` = asron (bottom right, `#board-end`). The Up for grabs block (`P.grabs`)
  lives inside the `family` (Tasks) panel.
- Layout per viewer: `localStorage` `kitt-ron-layout` and `data/users/<uid>/layout` (pinned, folded, order,
  theme, qsort, one-time flags `front20`, `fin31`, `ph57`; newer `at` wins). Default: pinned `family`, folded
  `mom`, theme `system`. A new panel shown to viewers with a saved order needs a one-time flag like `ph57`.
- Panels pack in a 4 px-row grid sized by a ResizeObserver (`sizePanel`, `arrange`).
- Data read: collections `tasks`, `questions`, `answers`, `votes`, `sessions`, `meta` (docs `prs`, `prmap`,
  `people`, `phases`, `usage`, `shopping`, `prompts`, `handoff_rules`, ...), `elaborations`, `prmap`, `dlog`,
  `fin`; doc `coordinator/heartbeat`; `members` and each member's `tasks`, `requests`, `answers`, `approvals`,
  `ballots`. Writes go only to `members/<viewer>/...` plus an inbox pointer `members/<viewer>/inbox/<coll>--<id>`.
- Owner clicks also go to the publishing session through `room.sendToClaudeSession` (`sendNow`).
- Text rendering: `fmtNodes` (paragraphs, `- ` bullets, short `Label:` lines, `**bold**`), `idNodes` (Q-, D-,
  C-, V-, M-, U-, R- ids and `#n` become links), all as text nodes, never HTML. Hover pop-ups on item links
  (v77, v78, Bassam II): a `.hovpop` CSS block and an IIFE at the end of the main script.
- The whole script is one `{ ... }` block, so helpers (`el`, `clean`, `idNodes`, ...) are block-scoped: new code
  goes inside that block, before its closing brace, not in a second `<script>`.
- Page-display requests that reach Bassam II come here (Bassam II, 2026-12-22).
- PR state logic: `prBase`, `prState`, `prTurnSet` (ready only in its plan turn), `mergeableNow`.

## Testing

Tools in `dashboard/tools/` (no data in the repo: the snapshot holds member rows and the repo is public).

1. Snapshot the live records (reads only): `db_list` with `as_file` for each collection above, each member's
   five subcollections, and `db_get` `coordinator/heartbeat` saved as JSON. Then
   `python -I dashboard/tools/snapshot.py db.json tasks=<file> questions=<file> ... members/<uid>/requests=<file> --doc coordinator/heartbeat=hb.json`.
   Check each file against the collection it was read for (an earlier run shifted three by one).
2. `python -I dashboard/tools/build_test.py <page.html> db.json test.html` puts a stub `claude.use` in front of
   the page: it serves the snapshot, records writes in `window.__WRITES` and errors in `window.__ERRS`, and
   sends nothing anywhere.
3. Serve the folder locally (this host: `.claude/launch.json` config `kitt-dashboard-test`, port 8781, serving the
   scratchpad `dash` folder; that file is local and never committed) and open `test.html` with:
   - nothing: fresh layout, owner, heartbeat 5 min old;
   - `?layout=saved`: saved layout (prs pinned, git and usage folded, custom order, light theme, newest-first);
   - `?owner=0&me=<member uid>&hb=stale`: a member, Ron stepped out;
   - `?signedout=1`: no database;
   - each at desktop width and at 375 px (phone), light and dark scheme.
4. Pass means: `__ERRS` empty, no console errors, `scrollWidth` equal to the viewport at 375 px, the change
   visible where intended, no writes except the viewer's layout. Also scan the new text for emojis, em-dashes and
   'carry', and diff against the live version so the change list is complete.

## Version history (from 81)

| Version | Built by | Published | sha256 (start) | Change |
|---|---|---|---|---|
| 81 | (unchanged republish of v80 by Ron XVIII, 19:1x UTC 2026-12-22) | Ron XVIII, `1797966710-8c3d` | `3bb67083` | none; baseline for this session. Tested here 20:5x UTC: all modes above pass, no errors, no overflow at 375 px. |
| 82 | KITT Dashboard, Ron XVIII's record correction | Ron XVIII, 20:58 UTC 2026-12-22, `1797973080-f893` (live bytes checked identical) | `7dffd439` | Usage panel marks follow D-563: weekly stop line 95 % with a lighter mark at 90 % (careful starts), amber from 90 %, red from 95 %; 5-hour bar hard stop at 100 %; notes name D-563 as a link. |
| 83 | KITT Dashboard, owner's round items 1, 2, 4, 5 | Ron XIX, 22:09 UTC 2026-12-22, `1797977384-d7fe` (live bytes checked identical) | `31923753` | Hover pop-ups on every reference (data-ref keys, fallback cards, re-anchor, keyboard, touch); Claude tasks and Hands-on tasks panels; Votes removed; #FLOWGLOW night banner and string lights; packing ResizeObserver on the next frame. |
| 84 | KITT Dashboard, owner's round items 3, 7, 8, 9 | Ron XIX, 22:10 UTC 2026-12-22, `1797977453-f448` (live bytes checked identical) | `c22319fc` (346,103 bytes) | One-paste Work with Ron; GitHub issues panel (meta/issues); Diagrams panel (collection diagrams, img only); Top donors panel (members/<uid>/credits, meta/credits). |
| 85 | KITT Dashboard, owner's request (question cards easier to read) | Ron XIX, `1797977768-0f77` (live bytes checked identical) | `7156548b` | fmtNodes: options run together in a line become one bullet each, letter in bold; questionCard: answer buttons grouped by sub-question (PQ-402 ...), 'For the whole card' last; saved answer format unchanged. |
| 86 | KITT Dashboard, owner's request (page review top four) | Ron XIX, 22:19 UTC 2026-12-22, `1797977993-98fe` (live bytes checked identical) | `5e2e2bc7` (357,762 bytes) | prTurnSet: parallel steps never take the turn; 'Waiting on you' strip (owner: questions, ready PRs with Approve, purchases, own tasks; members: own tasks, GitHub login link); panel order inbox, prs, phases first (flag ord86); dlog opens only Outstanding; members/<uid>/requests/iam login link. |
| 87 | KITT Dashboard, owner's requests (wait per sub-question, little-used panels, Mom results) | Ron XIX, 22:34 UTC 2026-12-22, `1797978868-dabf` (live bytes checked identical) | `29653e3e` (361,703 bytes) | Per-sub-question 'Wait for stakeholder report' (saved as '<id>: Wait for stakeholder report'); Photo drop moved onto hands-on cards; Shopping folded into 'Parts and costs'; Work as Ron and Usage folded (flag ord87), Work as Ron opens while Ron is away; Mom era shows sessions/<id>.outcome results with filters. |
| 88 | KITT Dashboard, owner's requests (Ron's note split by question; fast card answering) | Ron XIX, 22:54 UTC 2026-12-22, `1797980048-b797` (live bytes checked identical) | `e2bd9c8f` (367,736 bytes) | Per sub-question: q.ron_notes[gid] or Ron's clause from the 'Ron advises' line, advised button tagged, card note keeps the reasons; one pick per sub-question; picks summary; long multi-part text collapses; 10-second Undo (restores the previous answer row or deletes the new one; sendNow kind answer-undo). Ron XIX then wrote ron_notes on Q-163, Q-164, Q-187. |
| 89 | KITT Dashboard, owner's requests (banner one line, lights off the text and down the sides, quiet hours set aside) | Ron XIX, about 22:58 UTC 2026-12-22, `1797980451-527b` (live bytes checked identical) | `e42815b5` (372,984 bytes) | 'Ron advises' tag follows ron_notes; banner one row (short status, full on hover; below 1280 px status only when Ron is away; counts scroll with an edge fade; phones hide the title visually, 'Ron away', messages wrap); top lights in a 16 px band inside the banner; side strings in the page margins; Mom era skips outcome.hidden (sessions/plan-quiet-hours set hidden 23:00 UTC, version 3; the owner then said 'keep it in', so hidden was removed 23:01 UTC, version 4). |
| 90 | KITT Dashboard, owner's request ('remove the vertical lights') | Ron XIX, `1797980570-217e` (live bytes checked identical) | `dde23d6c` (370,682 bytes) | Side strings of lights removed; the top string stays. |
| 91 | KITT Dashboard, owner's request ('make the top banner light blinky'; 'no' to blinking under reduced motion) | Ron XIX, about 23:04 UTC 2026-12-22, `1797980667-0577` (live bytes checked identical; Ron checked under the 3 flashes a second limit, at most about 1.4) | `5b76f1b7` (370,888 bytes) | Banner bulbs blink on and nearly off (steps, 1.2 s, three staggered groups, every seventh 0.7 s); sparkle bulbs keep their flash; under reduced motion every bulb holds still (sparkle rule included). Note: this desktop reports reduced motion on, so the lights hold still there. |
| 92 | KITT Dashboard, owner's request ('make clear how many are up for grabs') | Ron XIX, about 23:14 UTC 2026-12-22, `1797981587-ac54` (live bytes checked identical) | `47c8f9e0` (371,706 bytes) | Claude tasks and Hands-on tasks headings: 'N up for grabs' (grabbable) and 'M in all' (not done); badges on a second line on phones. |

## Open requests

- **v113 LIVE** as `1798016828-1b7a` (published by Bassam II over v112 `1798013926-6071`; live sha256 checked
  identical). Next build goes on v113; drop the stale '// a leaning, wobbly stack' comment after cxAt then.
- v113, sent to Bassam II 09:05 UTC 2026-12-23 at `scratchpad/dash/v113.html`, sha256 `4967c3f1` (407,175 bytes), on
  v112: owner (circled odd tier tips) 'please revise', 'make the tree more continous', 'remove the balls from the top
  of the trees'. Straight lean, apex under the tier above, hT 1.9 step, puff taper and k [0.6, 0.55], simpler flare
  hems, no circles. Numeric check wf_dedf0b23-d36 (script scratchpad/verify/check_fix.py): worst poke-out about 1 px.
- **v112 LIVE** as `1798013926-6071` (published by Bassam II over v111 `1798013001-c4cc`; live sha256 checked
  identical). Next build goes on v112. Waiting on the owner's look at the new trees.
- v112, sent to Bassam II 08:17 UTC 2026-12-23 at `scratchpad/dash/v112.html`, sha256 `4f32fcd7` (407,344 bytes), on
  v111: owner 'remove the lights from the trees ... more like dr suess and vary ... in ways other than size'. No
  bulbs; TREES settings per tree [x, h, phone, lean, tiers, hem flare|puff, top hook|ball, shade, width]; S-bent
  trunk; caps by de Casteljau split. Review wf_3ecaf500-6b8: the flare hem end scallops are lowered (no bow-tie tips).
- **v111 LIVE** as `1798013001-c4cc` (published by Bassam II 08:03 UTC 2026-12-23 over v110 `1798010399-b96c`; live
  sha256 checked identical). Next build goes on v111. Waiting on the owner's look at the trees.
- v111, sent to Bassam II 08:01 UTC 2026-12-23 at `scratchpad/dash/v111.html`, sha256 `22b5989c` (404,815 bytes), on
  v110: owner 'add little pine trees the collect snow on them ... same theme/style as the snow and the lights'. The
  bank is a back drift, .trees (8 SVG pines, 4 on phones) and a front drift, rising together; tier then cap; bulbs
  (.tbulb) in the banner colours with blink, dark theme only. Review wf_a6268bb7-764: two fixes (cap order, the
  trees rising with the drifts).
- **v110 LIVE** as `1798010399-b96c` (published by Bassam II over v109 `1798007926-ad27`; live sha256 checked
  identical). Next build goes on v110.
- v110, sent to Bassam II 07:18 UTC 2026-12-23 at `scratchpad/dash/v110.html`, sha256 `84cfb408` (400,954 bytes), on
  v109: owner 'show it collecting on the ground'. A snowbank (.bank, inline SVG with two drifts) at the bottom of
  #snow rises over 240 s; the flakes fall behind it; the Snow button hides it. The unused 'const cur' is dropped.
  Review wf_5aaf87fd-184: no findings.
- **v109 LIVE** as `1798007926-ad27` (published by Bassam II after the 06:30 UTC reset, over v108 `1798002324-497c`; live
  sha256 checked identical). Next build goes on v109; drop the unused `const cur` in renderFin's item loop then.
- v109, sent to Bassam II 05:06 UTC 2026-12-23 at `scratchpad/dash/v109.html`, sha256 `ed31595e` (399,312 bytes), on
  v108: the Waiting on you strip's approved chips are in CAD (shared helper cadText).
- **v108 LIVE** as `1798002324-497c` (published by Bassam II over v107 `1798001563-ef8a`; live sha256 checked identical).
  Bassam II added a category to the 10 fin rows; Ron XXI drafts meta/expenses after 06:30 UTC; 'Spent' waits on the
  owner's answer about what the panel may show.
- v108, sent to Bassam II 05:03 UTC 2026-12-23 at `scratchpad/dash/v108.html`, sha256 `ce920ecc` (399,113 bytes), on
  v107: owner 'PARTS AND COSTS' (rename to Expenses, all CAD, projected range plus realized by category as a chart).
  A meter list per category: spent, approved not bought, projected band, overrun tick; tiles; a table view; items in
  CAD. Counting rules are in expState. Reads meta/expenses {fx, categories [{key, low, high, basis}], total_low/high,
  options, status, updated} and fin.category / fin.for / fin.amount_cad. Those records are Bassam II's or Ron's to
  write; the format was sent with the build. Reviewed by workflow wf_d3ee931d-cd4 (16 fixes). Palette #0000DD/#6268ec/
  #989ef3 light, #b0b7ff/#757ee6/#4a53ad dark, checked in-browser with the dataviz validator (`dash/pal.html`).
- **v107 LIVE** as `1798001563-ef8a` (published by Bassam II 04:52 UTC 2026-12-23 over v106 `1797999526-734d`; live
  sha256 checked identical). v108 (Expenses) is being built on it.
- v107, sent to Bassam II 04:51 UTC 2026-12-23 at `scratchpad/dash/v107.html`, sha256 `95cf634e` (385,956 bytes), on
  v106: owner 'can you make it snowing on the dashboard' ('Whole page, behind panels'). div#snow (fixed, z 0) with 48
  transform-animated flakes (24 on phones); .board/.board-end/.waitstrip at z 1; a Snow button (layout.snowOff);
  --snow colour per theme. Review wf_c418eefa-378: the phone stamp.msg width, an opaque dragged panel and
  .panel/.pb opaque layers are fixed; GPU per-frame compositing is left (the Snow button turns it off).
- **v106 LIVE** as `1797999526-734d` (published by Bassam II over v105 `1797996756-c727`; live sha256 checked
  identical). Next build goes on v106. Waiting on the owner's look at the ticker.
- v106, sent to Bassam II 04:17 UTC 2026-12-23 at `scratchpad/dash/v106.html`, sha256 `d35b48c6` (383,043 bytes), on
  v105: owner 'better but flickers now' ('Shimmers while moving'). The ticker moves in whole device-pixel steps
  (steps(n)) at 30 device px/s; the loop is padded to whole device px; stampAlign starts 5/8 of a step in; it rebuilds
  on a devicePixelRatio change. Reviewed by workflow wf_c5e13009-521 (four issues fixed). Test tips:
  `dash/dprshim.py` stubs devicePixelRatio from ?dpr=, and seeking getAnimations()[0].currentTime checks positions.
- **v105 LIVE** as `1797996756-c727` (published by Bassam II 03:32:36 UTC 2026-12-23 over v104 `1797996569-96cc`; live
  sha256 checked identical). Next build goes on v105.
- v105, sent to Bassam II 03:31 UTC 2026-12-23 at `scratchpad/dash/v105.html`, sha256 `20964295` (382,312 bytes), on
  v104: Bassam II's D-599 follow-ups (tooltip; queue line says 'must be updated first' or 'waits for another PR' when
  prBase is updating or after; approved resolved line uses queueLine). goButton/needsGo code left, unreachable.
- **v104 LIVE** as `1797996569-96cc` (published by Bassam II over v102 `1797992400-4c26`; live sha256 checked identical).
- v104, sent to Bassam II 03:27 UTC 2026-12-23 at `scratchpad/dash/v104.html`, sha256 `09778cae` (382,112 bytes),
  on v102 through v103 (`baf11844`, not sent separately):
  - v103, owner 'still lags' (jerky scrolling): the ticker is a Web Animations animation (fixed translate3d keyframes,
    will-change: transform). Its place is kept through the Animation object (startTime); the loop length is
    fractional; a resize rebuilds only on a start or stop. Reviewed by workflow wf_31e3aa6d-7eb (three minor
    stutters fixed).
  - v104, owner via Bassam II (D-599, 'Approve is enough'): no Go button. An approved PR shows its meta/prs queue line,
    or 'Approved: Bassam II queues it.' when Ron's review says ready, else 'Approved, not queued: ...'. The pill
    'Approved: Ron merges it' is now 'Approved'.
- **v102 LIVE** as `1797992400-4c26` (published by Bassam II, over v101 `1797989639-66d7`; live sha256 checked
  identical by read_file). Next build goes on v102.
- v102, sent to Bassam II 02:18 UTC 2026-12-23 at `scratchpad/dash/v102.html`, sha256 `9d1520fc` (381,356 bytes), on
  v101: owner, 'the date time appears glitchy'. The 'Ron checked N min ago' text change restarted the ticker; now a
  rebuild keeps its place (--tdel from the effect's computed progress, not currentTime, which leaves out the delay),
  and a 30 s clock refreshes the status line (renderStamp) and the away state (syncAsron). Reviewed by workflow
  wf_4ff04a99-31b (one real bug found and fixed). Test tip: the browser pane is often hidden, which pauses animation
  frames and CSS animations; `scratchpad/dash/rafshim.py` makes a test copy run frames on a timer, and seeking
  `getAnimations()[0].currentTime` tests positions while animations are frozen.
- **v101 LIVE** as `1797989639-66d7` (published by Bassam II 01:33:59 UTC 2026-12-23, over v97 `1797984305-4091`;
  live sha256 checked identical by read_file; includes v98, v99, v100). Next build goes on v101.
- v101, sent to Bassam II 01:06 UTC 2026-12-23 at `scratchpad/dash/v101.html`, sha256 `f9888fed` (379,321 bytes), on
  v100: owner, 'work as ron doesn't collapse'. While Ron was away the page forced Work as Ron open and Fold did nothing;
  now folding it then is remembered against that heartbeat (layout.asronAway) and it reopens only on a new absence.
- v100, sent to Bassam II 01:03 UTC 2026-12-23 at `scratchpad/dash/v100.html`, sha256 `202d3a55` (378,723 bytes), to be
  published instead of v98 and v99 (it includes both): owner, 'collapse the already taken Claude tasks while keep the up
  for grabs one visible'. Up for grabs shows only grabbable Claude tasks; taken ones sit in a fold 'Taken by someone (n)',
  closed by default, remembered per viewer (layout.takenOpen); 'Other Claude tasks' keeps untaken non-grabs tasks.
- Owner, 01:0x UTC: board uid u_h35TmAbtMxh3J6_ZN16BBQ is flowylinds ('she is flowylinds'); passed to Bassam II and
  Ron XX to link in meta/people (start-here 9j); not a dashboard row.
- v99, sent to Bassam II 00:59 UTC 2026-12-23 at `scratchpad/dash/v99.html`, sha256 `e2de8dec` (377,547 bytes), to be
  published instead of v98 (it includes v98): owner, 'why does it say both?' (a taken task showing 'Up for grabs'). A
  taken task (assignee or claim row) no longer shows the 'Up for grabs' pills before the take is recorded on the task.
- v98, sent to Bassam II about 00:2x UTC 2026-12-23, sha256 `7ba39e18` (377,351 bytes; Bassam II publishes after the
  01:30 UTC reset): owner, 'only scroll that way.
  and should be continuous. and slower' and 'the lights aren't blinking' then 'Blink anyway': continuous leftward ticker
  (text, gap, text; about 25 px a second; paused on hover); the lights blink under reduced motion too.
- v96 = Ron XX's unchanged republish of v95 at the handover (`1797983730-6315`, f2020dec).
- v97, live 00:05 UTC 2026-12-23 as `1797984305-4091` (Ron XX; live bytes checked identical), sha256 `2450ccc1` (376,817 bytes): owner 'revise' then 'Scroll anyway':
  the cut status line glides under reduced motion too (the reduced-motion rule and the 4 s cycling removed); lights
  still hold still under reduced motion.

- v95, live about 23:42 UTC 2026-12-22 as `1797982854-f388` (live bytes checked identical), sha256 `f2020dec` (377,153 bytes): owner, 'make is auto scroll' (the cut
  status line). It scrolls to its end and back when cut; under reduced motion its parts show in turn every 4 s; rebuilt
  only when its text changes.
- v94, live as `1797982686-4c48` (live bytes checked identical), sha256 `3c742fc2` (375,190 bytes): owner asked 'why this say this' about a 'model
  mismatch' pill. modelsMatch(): the same family, and the same version only when both name one (card 'Opus' matches
  'claude-opus-5-5'); no doubled 'about' before an estimate. The three pills on the board were all false.

- v93, live about 23:35 UTC 2026-12-22 as `1797982431-289a` (live bytes checked identical), sha256 `5629675f` (374,840 bytes); #242 and #243 were queued by then (meta/prs v220): (a) owner via Bassam II, 23:2x UTC: 'anything im
  supposed to approve needs to be in the PR ready for approval'. An approved PR that can merge, with Ron's review ready at
  that head, not queued (p.queue empty) and with no go row, waits on the owner's go ('PRs ready', filter, strip, plan
  chips, card pill 'Approved: give Ron the go to queue it'). The owner said yes to the button in Ron XIX's session at
  23:29 UTC (D-590): 'Go: queue #n at <sha7>' writes members/<owner>/approvals/go-<n>-<sha7> {kind 'queue-go', pr, head,
  decision 'go', at} plus its inbox pointer and a sendNow; ownerApproval() ignores queue-go rows. Queue state comes
  from GitHub's merge queue through tools/refresh_prs.py (Bassam II, 2d690f0: 'queued HH:MM UTC, position N').
  (b) Owner's screenshot, 'please adjust': below 1400 px the count pills use short labels; the status line is capped at
  min(19vw, 260 px); all pills fit from 1024 to 1920 px.

- Mom-era outcomes: done. Workflow `wf_22941296-6e9` (10 agents, 1,150,593 subagent tokens; the checker corrected 29 of
  37), checked by Ron XIX (PR states, ids, ten decisions spot-read; one wording fix), written 22:4x UTC 2026-12-22 as
  `sessions/<id>.outcome` {state, text, refs, checked} (37 merges, version 1 to 2, read back identical). Counts: replaced
  12, merged 7, partly-merged 7, open 4, decided 4, closed 1, dropped 1, unknown 1. Evidence per item is in the session
  scratchpad `mom/outcomes.json`, not on the board. Ron XIX: no further agents or workflows before the 01:30 UTC
  2026-12-23 reset (one account, 5-hour window a hard stop on this host).

Owner's round, about 21:2x UTC 2026-12-22, given in this session (answers: two task panels; the person's Claude picks
and takes a task, D-339; donors in tokens, estimated CAD and share of plan; lights always in night mode):

- v83, display only, live 22:09 UTC as `1797977384-d7fe`: sha256 `31923753`, file `scratchpad/dash/v83.html`. Items 1 (hover
  pop-ups on every reference: data-ref keys, fallback cards, re-anchor after renders, keyboard and touch), 2 (panels
  `family` Claude tasks and `hands` Hands-on tasks, layout flag `hands83`), 4 (Votes removed), 5 (#FLOWGLOW sign at
  the logo's 92.3 x 24 px box, header #07093a, string lights on the banner's lower edge), plus the packing
  ResizeObserver moved to the next frame (removes an old intermittent browser warning).
- v84, built on v83, sha256 `c22319fc`, file `scratchpad/dash/v84.html`; live 22:10 UTC as `1797977453-f448`. meta/prompts.work_with written 22:11 UTC (version 8, read back identical to the file). Items 3 (one-paste
  prompt; final work_with text `scratchpad/dash/work_with_v84.txt`, 3834 characters, agreed with Ron XIX; write
  meta/prompts.work_with with ifVersion right after Ron XIX publishes v84), 7 (`diagrams` collection, img from a data
  URI only), 8 (`members/<uid>/credits` rows, `meta/credits` CAD rates set by the owner; lead writes the owner's rows),
  9 (`meta/issues` from `dashboard/tools/refresh_issues.py`, run at Ron's check-in). Layout flag `p84`.
- Item 6, page review: `dashboard/review-2026-12-22.md`; the owner picks what to build next. Owner then asked (22:1x UTC) for readable question cards (v85) and the review's top four (v86). Base the next version on v86 (live). iam login links: Ron confirms each (a GitHub comment from that login), sets the uid in meta/people and answers (start-here rule 9j). Still open from the review: little-used panels (photos, mom, shopping and fin merge, asron fold), card answering, Decision log upkeep, 'Ron now' line, header counts, task cards, phone fixes, panel names.
- Records note sent to Ron XIX: the dlog collection stops at D-498 and lacks 71 cited D ids and V-002.

## Noticed in v81, not changed (for the owner to decide)

- Work with Ron tells people to press "I would like to take this"; the button is labelled "Take this task".
- `buildAsk` and `askPrompt` are left over from the Ask Claude panel removed in v55 (never called).
- The theme default is 'system', so a dark-mode computer sees the dark header; the light theme is one click
  (Theme button) and is remembered per viewer.
