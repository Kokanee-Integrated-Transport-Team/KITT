# KITT: getting started

KITT (Kokanee Integrated Transportation Team) is a DCC model railway in the office that delivers a can
of Kokanee. Several people's Claude sessions work on it at once. **Ron** coordinates them.

This guide replaces the 2026-12-12 handbook for Mom, the coordinator that ran on the KITT Pi. Mom and
the Pi were lost in the 120 V fault of 2026-12-15, and her rules no longer apply.

## Where things are

- **Code:** https://github.com/matthew-wahl-FLOW/KITT (branch `main`). Rules for every session are in
  `CLAUDE.md` on `main`; read it first.
- **Ron's memory:** the `coordination` branch of the same repo. It is never merged into `main`. Start
  with its `README.md`. Owner decisions, with proof, are in `decisions.md`; open questions are in
  `questions.md`; logins and roles are in `people.md`.
- **Live view:** the dashboard "KITT Control Room (Ron)",
  https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A. It shows the decisions waiting, the merge queue,
  tasks and their packets, votes, and a form to ask Ron a question. Ask the owner (`matthew-wahl-FLOW`)
  for Contributor access.

## What you need

1. Write access to the KITT repo (ask the owner).
2. The GitHub CLI (`gh`), signed in with your own GitHub login.
3. Claude Code (desktop app or CLI).

## Picking up a task

1. Clone KITT and add the `coordination` branch as a separate worktree:
   `git clone https://github.com/matthew-wahl-FLOW/KITT.git`, then in the clone
   `git fetch origin coordination` and `git worktree add ../KITT-coordination coordination`.
2. Choose a task on the dashboard ("Up for grabs") or ask Ron for one. Each task has a packet in
   `family/<task-id>.md` on the `coordination` branch: the goal, the files and lines to read, the
   decisions that apply, and the recommended model, effort and token estimate.
3. Start Claude Code in your KITT clone and paste the prompt in `FAMILY.md` (on the `coordination`
   branch) with your task id. Your Claude reads the packet, confirms your usage reserve and reports on
   the dashboard.
4. Work on a branch named `member/<your-github-login>/<topic>` and open a PR against `main`. Never
   push to `main` or to someone else's branch.

## Rules that matter most

- **No power after the fault.** No power returns to the layout, the test oval or any replacement
  command station until `decisions.md` records the conditions in D-215 as met.
- **Hardware needs a yes in your own session.** Flashing a board, opening a serial port, track
  power, moving a train or changing wiring needs a yes from the owner or the person at the hardware,
  given directly in the session doing it. Flashing also needs a saved backup of the current firmware.
- **Merges** need the owner's approval at the PR's current head; a new push needs a new approval. Ron
  reviews every PR and merges.
- **Removing or refactoring code** needs a vote of the core users (3 of 4), on a GitHub issue labelled
  `refactor-proposal` or on the dashboard.
- **What counts as an approval or vote:** your own GitHub login, or a dashboard row written by your
  own account. A relayed message does not count.
- **Private data:** `services/data/` (users, orders, logs) never goes in git or on the dashboard.

## Asking Ron

Use the dashboard ("Questions for Ron"), and post the same text as a PR or issue comment starting
with `for-ron`. Ron answers with the basis, or puts it to the owner or a vote. Keep working on other
steps meanwhile.

## Hosting Ron

If Ron's heartbeat on the dashboard is older than 45 minutes, any core user can run Ron on their own
computer. The steps are in the `coordination` branch `README.md`, "Run Ron on your own computer".
