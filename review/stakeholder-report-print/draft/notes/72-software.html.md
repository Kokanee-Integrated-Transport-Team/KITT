# Notes: 72-software.html
DEC = KITT-coordination/decisions.md; CODE = review/code-list-full-size-2026-12-24.md; D3 = kitt-stakeholder-report-draft3.md
| On the page | Source |
|---|---|
| KITT LINK = screen of RONALD; RONALD = Pi, hut 0, network | D-690, task facts |
| Orders, trains, blocks, turnouts on the screen; written | D3 B.1 item 3 and table B.4.1 (Monitor, Orders: Built) |
| Alarm page planned; must exist before the first live run | D3 B.4.1 row Alarms; D-574 PQ-503 (a) |
| Not a safety device; stop buttons by wire, not through the computer, none built | D3 B.1 items 2, 3; D-509 |
| Only the command station moves trains | D3 B.1 item 2 (D-001) |
| Beer first, oldest order first | D-724 (as D-312, right_of_way.py) |
| Missing report counts as taken | D-567 JQ-5 (a); fig turnout-hut.png row 8 |
| At most two trains on the wellness loop; 36 test runs clean | D-742; CODE item 9 |
| Map page: demonstration, phases, order, cancel, clock | CODE introduction; D-740; train-paths/index.html |
| 24 AWG passes at 1 m and 2 m, 28 AWG fails, 0.75 A fuse | D-742; 0.6 % per metre: fig rfid2.png and task text |
| Cirkitt is advice only | D3 B.1 item 4 (D-229) |
| Data signal still to test | fig rfid2.png |
| Not written: cancel, clock, train logic full size, Cirkitt files, hut program, lift steps | CODE items 3, 4, 8, 9, 12, 13, 14 ("Nothing here is started") |
| Priority rules only as a dry run | D3 B.2 table (occupancy and planning, all dry run) |
| Code check: tests, review, final review, a person's yes to one exact version, tests again | D-605, D-659, D-663; D3 B.1 item 5 |
| Reviews are done by AI assistants | D-659, D-690 |
| Example in rule 1 (2:00 and 2:03) | invented, marked as an example; BEER-02 from Phase 2: D-738 |
## Open
- I did not run Cirkitt again. The 0.6 % figure comes from the task text and the picture, not from a check output I read.
- What is "written" was read from D3 (frozen at D-624), not from the code itself.
- The sentence on AI reviewers is my addition for openness. Take it out if it is not wanted.
- The limit of two trains is a finding of the model, not yet in the code.

## Checked by the checker, 2026-12-24
- Added: track another train already has is not taken back (D-745: overtaking a booked train was tried and dropped). The 36 clean test runs also fit D-745.

## Draft 3
Language revised to STYLE.md. Changed or added in substance:
- RONALD written out: D-690. Alarm page required before the first live run: D-574 (PQ-503 (a)).
- Reserved track is not reassigned, reason: the worst delivery got slower in the model: D-745.
- Two-train limit "not yet in the control software": code list item 9.
- 36 runs: no collision, no signal passed at stop: D-745. Added: this tests the logic only; braking test of each locomotive: code list item 11.
- 24 AWG: 0.6 % per metre is calculated, 0.03 V of 5 V at 0.181 A: fable H17. Cirkitt was not run again.
- "Data signal quality untested": bench test still open, fable H17 and "Bench tests".

### Draft 3, checker, 2026-12-25
- Wording only; AWG explained in the table heading.
