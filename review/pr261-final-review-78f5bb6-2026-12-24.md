**Ron XXIII, 20:21 UTC 2026-12-24 (13:21 Vancouver 2026-12-24, UTC-7): accepted. PR #261 at 78f5bb69565e7038df1b677d0fe8802ae843594b waits for the host's approval.** CI passed at that head (runs 51659784430 and 51659793376), it is mergeable and not a draft.

- N1 and N2 do not hold the merge. They go to a small follow-up after it, with M1 to M4. N1 needs a rule: the search for loads stops at a relay module's mains side, or the README says that the row stays CANNOT CHECK; the supply load row follows the same rule.
- To check in the PR text: this review counts 5 ERC OK rows on the real files, Bassam III's message counts 10. Neither count has a FAIL, WARN or ERROR.

---

﻿**Verdict: pass. No BLOCKING, no SHOULD.** PR #261 at 78f5bb69565e7038df1b677d0fe8802ae843594b merges into origin/main (943dad71, with #278 in it) with no conflict, the Cirkitt tests of both PRs pass on that tree, and S1 and S2 of my review at 879b373 are fixed. I found no new OK, and no FAIL, WARN or ERROR that got milder or vanished. Two new MINOR points (N1, N2); the four MINOR points of the earlier review (M1 to M4) still stand.

Counts: BLOCKING 0, SHOULD 0, MINOR 2 new, 4 kept.

D-659 final SAFETY review, 2026-12-24, continuing `pr261-final-review-879b373.md`. Nothing was verified on hardware.

## The two earlier SHOULD findings

- **S1 (#261 against #278): fixed.** `sides` is keyword-only in the three wrappers (`check_supply`, `check_regulator`, `check_trip_vs_supply`), and `check_regulator` takes `bare` in #278's position and passes it by name to the inner check in both calls. On origin/main + head: 20 Cirkitt, link-system and routing modules, 955 tests run; the only error and the only failure are this machine's (`test_cirkitt_edit`: no right to make a symlink, no git tree in my copy). The 25 errors of the earlier three-way tree are gone. `_run_checks` reads the wrapper for `check_trip_vs_supply` at call time, so the per-link list gets the wrapper.
- **S2 (two links between the same devices, one in doubt): fixed.** `cirkitt_erc._domains` now keeps what every link of the pair states; beside a doubt a link stated as mains comes first.
  - Input A (`fuse -> rly` dc plus `fuse -> rly` dc with `volts = 120`, wire `fuse:B -> mega:D2` or `mega:VIN` naming the pair): ERC ERROR "U2 MEGA D2 on mains", as at 1ad687c; the wire check says mains too, so the two agree again.
  - Input B (`psu -> ld` dc plus an untagged `psu -> ld`, `ld` in doubt, wire onto `mega:D2`): ERC ERROR "D2 is rated up to 5.5 V ... on 12 V DC", as at 1ad687c.
  - My 5,000-system comparison against 1ad687c: the three nets that went from ERROR to CANNOT CHECK at 879b373 no longer do; nothing is milder.

## New findings

### N1 (MINOR): a booster's trip row can no longer read OK when its supply also feeds a relay module, and nothing clears it

- Where: `cirkitt_checks.check_trip_vs_supply` (the new wrapper) with `_links_on_supply`.
- Input: bench (mains -> psu 12 V 3 A -> csb1 -> track, trip 2 A); devices `rly` (controller), `fan` (output); links `psu -> rly` dc (drawn straight from the supply, the way the README asks), `rly -> fan` ac.
- What happens: `supply vs trip current` reads CANNOT CHECK "a power link on this supply is mains or may be mains", because the search follows the relay to its `ac` output. The fact it names is "this link is mains (net ac)", which no record can clear. The same drawing with a 12 V lamp in place of the relay reads OK.
- It errs on the safe side and is not a false pass. But it is a correct drawing whose row gets worse with no way back, and `supply load` for the same supply still reads OK (2.20 A of 3.00 A), so the two rows disagree. With a fuse between (`psu -> fuse -> rly`) it is the same: trip row CANNOT CHECK, `supply load` OK, though the README says the trip row is held "behind a fuse too" and `supply load` only for links straight out of the supply.
- What should happen: a decision. Either stop the search at a mains-side device (its mains output is not this supply's load), or say in the README that the row stays CANNOT CHECK on such a supply. And make `supply load` follow the same rule as the trip row.

### N2 (MINOR): the trip wrapper works the mains sets out again for every link

- `_run_checks` calls `check_trip_vs_supply(system, link)` with no `sides`, so `mains_sides` runs once per link whose trip row reads OK. On my large drawings the cost does not show (below). Passing the sets the run already has would settle it.

## Comparison and oracle on origin/main + head

- 5,000 random systems (my generator, seed 101) against origin/main(be6ce10) + 879b373: no row lost, no new OK, nothing milder; 7 nets went from CANNOT CHECK to ERROR (the S2 fix). Against 1ad687c: no FAIL or WARN lost; 9 links from NOT CHECKED to `mains side` CANNOT CHECK (ruling 3, as before); new OK rows are only rows of main's regulator check, which 1ad687c does not have; no net milder.
- Oracle from raw file facts, 8,000 systems, 24,810 mains links and 12,158 wires on them: no OK row, none left out of the grey set. The one hit is the same documented case as before (a DCC source on the net settles which of two links the wire means).
- Real files: link checks NOT CHECKED 4, CANNOT CHECK 51, OK 1; wire checks CANNOT CHECK 48; ERC ERROR 0, WARN 0, CANNOT CHECK 5, OK 5, INFO 1. No FAIL, WARN or ERROR.
- Speed: 455 devices and 600 wires: 0.4 s in all; 1,205 devices and 1,600 wires: about 4.3 s in all, as before.

## What I ran

- Fetched refs/pull/261/head and main into the shared clone (refs only). Read the change since 879b373 as the difference between the two merged trees (origin/main + 879b373 and origin/main + head), so that #278's own code, which the author put in by an ordinary commit, does not hide the PR's lines: 203 added and 106 removed lines in 7 files, all of `cirkitt_checks.py`, `cirkitt_erc.py` and the README read; the test and designer-doc changes were not read line by line.
- The merged tree from `git merge-tree` and `git archive` in the scratchpad; tests, fuzz, oracle and probes there. No worktree was needed this time; the shared clone is unchanged (HEAD ffda94cb, clean).

## What I did not check

- Hardware, the GUI by eye, CI status, GitHub comments, the PR description after this push.
- The full unit suite outside the 20 modules (the stubbed runner stops on this Windows machine at a module that needs `signal.SIGTSTP`).
- Mutants on the new lines. The author's own fuzz and mutant lists were not used.
- M1 (`passes_low` time with layered parallel fuses) was not timed again; its code is unchanged.
