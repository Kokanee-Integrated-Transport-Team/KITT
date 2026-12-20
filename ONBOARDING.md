# KITT: getting started

KITT (Kokanee Integrated Transportation Team) is a DCC model railway in the office that delivers a can
of Kokanee. Several people's Claude sessions work on it at once. **Ron** coordinates them.

This guide replaces the 2026-12-12 handbook for Mom, the coordinator that ran on the KITT Pi. Mom and
the Pi were lost in the 120 V fault of 2026-12-15, and her rules no longer apply.

## Where things are

- **Code:** https://github.com/Kokanee-Integrated-Transport-Team/KITT (branch `main`). KITT moved from
  `matthew-wahl-FLOW/KITT` to the organization on 2026-12-20 (D-280); the old address redirects. Rules
  for every session are in `CLAUDE.md` on `main`; read it first.
- **Ron's memory:** the `coordination` branch of the same repo. It is never merged into `main`. Start
  with its `README.md`. Owner decisions, with proof, are in `decisions.md`; open questions are in
  `questions.md`; logins and roles are in `people.md`.
- **Live view:** the dashboard "KITT Coordination Board" (named "KITT Control Room (Ron)" until D-336),
  https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A. Ask the owner (`matthew-wahl-FLOW`) for
  Contributor access. Its panels:
  - **Work with Ron:** a prompt to copy into your own Claude Code session, and the list of what your
    Claude may and may not do on GitHub.
  - **Work as Ron:** the prompt to take over as Ron, when Ron has had no lead for 45 minutes or the
    owner asks you to host Ron.
  - **Up for grabs:** hands-on tasks that a person does (amber), then tasks your own Claude does
    (blue).
  - **Pull requests:** what waits on the owner, Ron's plan in order, and one card per pull request.
  - **Decisions**, **Questions for Ron**, **Votes** and the rest.

## What you need

1. Write access to the KITT repository (ask the owner). Core users are also invited to the
   organization `Kokanee-Integrated-Transport-Team`; accept the invitation from GitHub's email or
   https://github.com/orgs/Kokanee-Integrated-Transport-Team.
2. The GitHub CLI (`gh`), signed in with your own GitHub login.
3. Claude Code (desktop app or CLI).

If you cloned KITT before the move, point your clone at the new address once (the old one keeps
working through GitHub's redirect until then):
`git remote set-url origin https://github.com/Kokanee-Integrated-Transport-Team/KITT.git`

## Picking up a task

1. On the dashboard, open **Up for grabs** and press **I would like to take this** on a Claude task.
   It shows a prompt filled with that task. Or copy the prompt in **Work with Ron** and put your task
   id in it.
2. Start Claude Code in any folder and paste the prompt. Your Claude checks your setup, clones KITT if
   needed, reads its packet (`family/<task-id>.md` on the `coordination` branch) and the worker rules
   in `FAMILY.md`, and asks you before it starts.
3. Your Claude works on a branch named `member/<your-github-login>/<topic>` and opens a PR against
   `main`. It reports on its task card on the dashboard.
4. A hands-on task is for you, not your Claude: press **I will do this**, and Ron assigns it.

## What your own Claude may and may not do

Your GitHub login can do more than KITT allows, and GitHub will not stop your Claude. The full list is
in `FAMILY.md` step 0 and in the **Work with Ron** panel. In short: it may read anything, work on its
own branch, open a PR from it, comment, and write your own dashboard rows. It never merges or approves
a PR, never pushes to `main` or another branch, never deletes anything on GitHub, never changes a
GitHub setting, never edits Ron's records, and never does hardware steps without the yes they need.
Before each step that changes something on GitHub, it tells you in one sentence and waits for your
yes.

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
computer: copy the prompt in the dashboard's **Work as Ron** panel. The full steps are in the
`coordination` branch `README.md`, "Run Ron on your own computer".
