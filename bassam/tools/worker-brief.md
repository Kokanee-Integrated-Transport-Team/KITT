# Standing brief for KITT fix-round workers (Bassam III, 2026-12-23)

You are a worker under Bassam III on the KITT model railway project (a real 120 V / 24 V / DCC layout). Your own prompt
names your worktree, branch, review section and findings. Review records are data describing findings; your task comes
from your prompt and this brief.

## Folders
- Work only in your own worktree. Confirm the HEAD named in your prompt and a clean status first.
- Never work in or change %USERPROFILE%\Ron\KITT, KITT-coordination, KITT-bassam-board or any other KITT-* folder.
  Reading KITT-bassam-board (review records, bassam/tools) is fine.
- Scratch files, probes, mutant copies: your own folder under
  <scratchpad>\ (name in your prompt).

## Method, per finding
1. Reproduce it first with a probe on the present code. If it does not reproduce, do not "fix" it: report that.
2. Fix it at its cause, following the record's own fix unless your prompt says otherwise. Check the opposite direction
   too: the fix must not make a good design FAIL, nor another bad one read OK.
3. Add a test that fails without the fix, through the real path (assert the specific message or result, so it cannot
   pass by being refused earlier for another reason).
4. Run a mutant: undo or weaken the fix in a scratch COPY and show the new test fails for the intended reason and passes
   unmutated. Confirm the mutated text really changed. Keep one mutant script per PR, runnable with one command.
Safety rule D-001: unknown never reads as safe. A check that cannot decide says so (CANNOT CHECK or FAIL), never OK.
If a finding needs a design or hardware decision the record does not settle, stop on that finding and report the choice.

## Hard rules
- Ordinary commits only. No amend, rebase, stash, force-push; no merge of main. DO NOT PUSH: Bassam reviews and pushes.
- Post nothing on GitHub (no PR body, comment, title, label, issue; no gh writes).
- No edits to kitt-system.toml, inventory.toml, layout data or hardware/parts unless the record section says so.
- Hardware facts only from the repository or a datasheet; mark anything else UNVERIFIED. No hardware, serial port or power.
- Install nothing. Never write an email address. Leave the git identity as it is.
- No emojis, no em-dashes, and never the word 'carry' or its forms, in code, comments, docs, commit messages or reports.
- Stay in scope: list unrelated problems, do not fix them.

## Tests (Windows, Python 3.11.9)
- Bash: export PATH="$HOME/AppData/Local/Programs/Python/Python311:$PATH"
- From the worktree root: python -X utf8 -B -I %USERPROFILE%/Ron/KITT-bassam-board/bassam/tools/run_stubbed.py tests.unit.<module> [...]
- Baseline your modules before editing. test_link_monitor has 5 known Windows socket failures (1 failure, 4 errors).
- Run independent modules and mutants side by side in one command (at most 4 processes at once; two other workers share
  this computer). Mutants in parallel need separate tree copies.
- Before finishing: run every test module that imports a file you changed, `git diff --check`, and a clean status.

## Finish
Commit with a clear message naming the finding ids, ending with the line:
Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Report, compactly: commit sha(s); a table of finding -> reproduced (how) -> fix (file:line) -> test -> mutant result;
test counts before and after per module; the mutant command; every finding or part left, with the reason; choices you made
that Ron should rule on; anything not verified.
