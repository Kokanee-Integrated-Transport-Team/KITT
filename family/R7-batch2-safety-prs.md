# Round 7: Phase 2 batch 2 SAFETY fix PRs, blocked on nothing (Bassam, under Ron VIII)

- Started 2026-12-20 21:17 UTC on Ron VIII's brief (local_5fd2920d). Source: review/phase2-batch2-fix-prs.md at c50d58d.
- Base main b380b22. Budget about 2.5 million tokens; stop at weekly 85 % or 5-hour 70 %.
- Area counts are taken from `gh pr list` by the files each PR touches; the motion sub-areas are counted separately (Ron VIII, 21:19).

## Opened (CI tests passed on each; nothing merged or approved by Bassam)

| Entry | PR | Head | Stacked on | Area count after |
|---|---|---|---|---|
| S19 | #177 | c49a416 | none | lap/drive 3 |
| S20 | #180 | f00b56f | none | lap/drive 4 |
| S21 | #183 | ed9bff6 | none | lap/drive 5 |
| S31 | #176 | 7106e43 | none | Throttle 1 |
| S32 | #179 | ad99bc0 | #176 | Throttle 2 |
| S33 | #181 | 729c545 | #179 | Throttle 3 |
| S36 | #185 | 08ffd55 (amended per Ron VIII) | none | Throttle 4 |
| S29 | #178 | dedc03a | none | right of way 1 |
| S30 | #182 | 59f5798 | #178 | right of way 2, Throttle 5 |
| S26 | #184 | e299738 | none | dispatch 3 |
| S37 | #186 | 26ab0a7 | none | occupancy 3 |
| S38 | #187 | eb4e6c6 | #186 | occupancy 4 |
| S40 | #188 | 2eb9d38 | none | occupancy 5 |

Closed 2026-12-20 21:34 UTC. Open-PR counts then (gh, 53 open): lap/drive 5, Throttle 5, occupancy 5, dispatch 3,
right of way 2, KITT LINK 16, Cirkitt 10, CLAUDE.md 1. Right of way and dispatch have room but no unblocked entries.
Tokens: about 830k of 2.5M (workers about 775k, Bassam about 60k). Usage at close: 5-hour 39 %, weekly 59 %.
Worktrees left in place: KITT-bassam-lap, -throttle, -row, -dispatch, -occupancy.

## Held

- Area full: lap/drive (S23, S24, S25, S42, S43, S62), Throttle (S34, S35), KITT LINK at 16 open (S39, S46 to S56, S49), Cirkitt at 10 (S58 to S61).
- Waiting on another PR: S22 (batch 1 S16), S27 (C11), S28 (C1, S27), S41 (#174, CLAUDE.md), S42 (also D11).

## Follow-ups from Ron VIII

- (Superseded in 7b: done in #179.) S34: take S32's stop-latch wording. The text "Track power stays off ..." is wrong for the S32 stop, which sends only `<!>` and leaves power on (docs/throttle-design.md:109-110).
- S35: add S30's lost-train warning to set_speed's returned text.
- (Superseded in 7b: #178 now refuses on the rules-off path; D-321 covers by-eye block clearance, not turnouts.) D-321 occupancy fix: the Throttle's rules-off debug path does not run S29's IR plan check.
- S33: the idle timeout with no mode marks the speed unknown. Accepted by Ron VIII.
- (Withdrawn by Ron VIII in 7b, fit point 6: only a stop goes out on a failed audit.) S36: amend so that in debug a lower non-zero speed in the same direction goes out with a warning when its audit record fails.

## Round 7b (fixes from Ron VIII's review, review/round7-review-2026-12-20.md)

Closed 2026-12-20 22:14 UTC. New heads, CI tests passed on each:

| Entry | PR | New head | Stacked on |
|---|---|---|---|
| S31 | #176 | 034b0d0 | none |
| S32 | #179 | d9c946d | #176 |
| S33 | #181 | 2218420 | #179 |
| S36 | #185 | 19edfa3 | #181 (slowing exception 08ffd55 removed) |
| S29 | #178 | 5804958 | #185 |
| S30 | #182 | e611767 | #178 |
| S21 | #183 | 867a728 | none |
| S38 | #187 | 9d0617b | #186 |
| S40 | #188 | d2a2895 | none |

Unchanged and ready: #177 (S19), #180 (S20), #184 (S26), #186 (S37).
Follow-ups: S32 wording is done in #179 (no longer for S34); throttle_gui.py:19 docstring ("slowing down and STOP always
work") needs the debug audit-failure exception: Ron VIII puts it in the S34/S35 Throttle docs PR, not a commit on #185 (it
would rebuild the chain); #188 finding 2 (diagram.toml [rfid] label not gated on reader
commissioning) is a follow-up entry. Tokens about 565k of 1.6M; usage 5-hour 58 %, weekly 63 %.
