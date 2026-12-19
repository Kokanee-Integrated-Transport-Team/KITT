# Merge queue plan (D-234)

Written 2026-12-19 by Ron for the owner. Nothing in this plan has been changed on GitHub. Every
setting below waits for the owner's yes, and the owner may make the change.

## Big picture

The merge queue would end the refresh-and-reapprove loop. A PR's head no longer changes to catch up
with `main`, so one approval per PR is enough, and GitHub still tests each PR combined with the
latest `main` before it merges. Two facts found while writing this plan change the route:

1. **KITT is owned by a personal account** (`matthew-wahl-FLOW`, type User, public repository). The
   GitHub merge queue page (read 2026-12-19) does not state which accounts can use it. Several public
   reports from personal-account owners say the "Require merge queue" option is not offered on
   user-owned repositories, and that it is offered for public repositories owned by an
   organization. One report says the opposite. Not verified for KITT.
2. **The owner cannot approve most PRs with a GitHub review.** 44 of the 47 open PRs, including all
   eight in tonight's batch, were opened under `matthew-wahl-FLOW` (Mom-era and Ron-era sessions run
   with the owner's login). GitHub does not let a PR's author submit an "Approve" review, only a
   "Comment" review. Ron also works with the owner's login, so a GitHub comment or review cannot be
   told apart from one Ron could write. The dashboard approval row has the same limit in principle;
   it works because only Ron and the owner write there and Ron never writes the owner's rows.

## Step 0 result (2026-12-19 20:54 UTC): not offered

Checked by Ron in the browser pane, signed in as the owner, nothing saved: the "New branch ruleset"
page lists no "Require merge queue" rule (its rules are creations, updates, deletions, linear history,
force pushes, pull request, Copilot review, deployments, status checks, code scanning, code quality,
coverage, signed commits), and the classic protection rule for `main` has no "Require merge queue"
checkbox. The GitHub API shows the repository owner type User, `isInOrganization: false`. Route A is
not possible while KITT is user-owned: the choice is Route B (move to an organization, then A) or
Route C.

## Step 0: check whether the option exists (owner, no change)

On GitHub, open KITT, Settings, Rules, Rulesets, New ruleset, New branch ruleset, and look (without
saving) for **Require merge queue** in the rule list. Or open Settings, Branches, edit the `main`
rule, and look for **Require merge queue**. Tell Ron whether it is there.

- **If it is there:** use Route A below.
- **If it is not:** choose Route B (move KITT to a free organization, then Route A) or Route C (stay
  as is, with the closest substitute).

## Route A: merge queue on the current repository

### A1. CI change (a PR, owner approves it first)

`.github/workflows/ci.yml` on `main` runs on `push` and `pull_request` only. GitHub's docs say a
required check must also run on `merge_group`, or the queue waits for it forever. Change:

```yaml
on:
  push:
  pull_request:
  merge_group:
```

The job name stays `tests`, so the required check name does not change. This PR merges first, under
tonight's rule, before the queue is turned on.

### A2. Settings on `main` (owner, after the CI PR is on `main`)

Current protection on `main` (read 2026-12-19 20:47 UTC): required check `tests`, strict (up to
date) on, admins included, stale reviews dismissed, 0 required approving reviews, conversation
resolution required, no force-push, no deletion. Merge commit, squash and rebase are all allowed.

1. Turn on **Require merge queue** for `main`. Settings: merge method **Merge commit** (matches how
   PRs land today and keeps each PR's history), build concurrency 1 to 3, minimum group size 1,
   maximum group size 3, "Only merge non-failing pull requests" on, status check timeout 30 minutes.
2. Keep the required check `tests` and "Do not allow bypassing" (admins included).
3. Keep strict up to date on (owner's instruction). GitHub presents the queue as providing the same
   benefit as strict mode. If GitHub refuses the two together, or strict still blocks queued PRs,
   Ron reports it and the owner decides.
4. Keep "Require conversation resolution" on. Required approving reviews stays 0 (see A3).

### A3. How the owner's approval works

The charter rule becomes: **the owner approves each PR once, at a head; Ron adds it to the queue only
at that same head; a new push needs a new approval.** Proof of approval, in this order:

1. The owner's dashboard row `approvals/pr-<n>-<sha7>` (works for every PR, as today).
2. A GitHub "Approve" review from the owner's login, where GitHub allows it (only PRs opened under
   another login, such as `BD-FLOW`'s).

Ron adds an approved PR with `gh pr merge <n> --merge --match-head-commit <sha>` (which queues it
when the queue is required), never `--admin`, and records the queue entry and the merged SHA in
`decisions.md`. If the queue drops a PR (CI failure with `main`, conflict), Ron reports it; a fix is a
new head and needs a new approval.

Required approving reviews set to 1 would block every PR the owner opened under the owner's own
login, so it stays 0.

### A4. Wording changes (one PR the owner approves)

- `CLAUDE.md`, "What needs someone else": a merge needs the owner's approval of the PR at its current
  head; Ron adds approved PRs to the merge queue, which tests each one with `main` and merges them in
  order.
- Charter section 2 (Merges) on `coordination`: Ron replaces the D-233 bullet with the queue rule
  once the setting is on.

## Route B: move KITT to a free organization (owner only)

Creating a free GitHub organization and transferring KITT into it makes it an organization-owned
public repository, where the merge queue is reported available. Effects to weigh:

- GitHub redirects the old URLs (web, git and API), but every clone should update its `origin`.
  Ron's dashboard, branch README, `CLAUDE.md` and the hooks name `matthew-wahl-FLOW/KITT`.
- Collaborators (`BD-FLOW`, `riley316`, `flowylinds`) need adding to the organization or as outside
  collaborators with write access.
- The `coordination` ruleset (D-205), branch protection, Actions secrets, tags and open PRs move with
  the repository. Checked after the move.
- This is a change to how the project is hosted; owner's decision only.

### Route B checklist (2026-12-19 20:57 UTC, from GitHub Docs "Transferring a repository" and "About OAuth app access restrictions", read 2026-12-19)

What GitHub says moves or changes:

- Issues, pull requests, wiki, stars and watchers transfer; webhooks, secrets and deploy keys stay
  associated; commit history is preserved. Releases are named as administrable after the move;
  branches and tags are part of the git repository. The docs do not say whether branch protection
  rules and rulesets (D-205, ruleset 29967026) move: Ron checks both after the move.
- Collaborators "remain intact" (today `riley316`, `BD-FLOW`, `flowylinds` with write; no pending
  invitations). The organization's default repository permission then also applies.
- Web links and `git clone`, `fetch` and `push` redirect from the old address. API redirects are not
  stated. Creating a new repository or fork at the old address ends the redirects.
- Issue assignees who are not organization members are cleared. KITT has no GitHub Pages site and no
  webhooks.
- A new organization has OAuth app access restrictions on by default; OAuth apps lose access to its
  resources until approved. The docs do not say how this treats GitHub CLI, which Ron uses with the
  owner's login. Check right after the move: `gh repo view <org>/KITT` and a test `gh pr list`; if
  refused, the owner approves GitHub CLI in the organization's OAuth app policy.
- Merge queue availability on the organization's free plan is reported, not verified: look for
  "Require merge queue" again after the move before writing the CI PR.

Steps (owner does 1 to 3; Ron does 4 to 6):

1. Create a free organization (github.com, "+", New organization, Free plan), owned by the owner's
   account. The name is the owner's choice and becomes the new address `github.com/<org>/KITT`.
2. Optional: invite `BD-FLOW`, `riley316`, `flowylinds` as members, or leave them as collaborators.
3. Transfer: KITT, Settings, General, Danger Zone, Transfer ownership, pick the organization, type the
   name to confirm. Best done between merge batches, with no Joe round running.
4. Ron checks: GitHub CLI access, branch protection on `main`, the `coordination` ruleset, required
   check `tests`, collaborators, Actions, and the merge queue option.
5. Ron updates references: `git remote set-url origin https://github.com/<org>/KITT.git` in every Ron
   and Joe clone and worktree (`Ron\KITT` and its worktrees, `KITT-joe-*`, `KITT-inv`); the check-in
   loop prompt and the fallback scheduled task `ron-kitt-fallback-checkin` (both name
   `matthew-wahl-FLOW/KITT`); the `coordination` files that name the address (`README.md`,
   `ONBOARDING.md`, `handoff/reach-ron-message.md`, open text in `questions.md`; history and past
   decisions stay as written); the 5 documents on `main` (`docs/DEPLOYMENT_READINESS.md` and four
   `docs/cirkitt/` audit files) in one small PR.
6. Each core user updates their own clone's `origin` (one command, in the "how to reach Ron" message).
   Until then the redirect keeps their clones working.

Not affected: the dashboard (a claude.ai artifact, owned by the owner's account), Ron's dashboard
rows and approvals (tied to PR numbers and commit SHAs, which do not change), open PR heads, CI
history, and the layout hardware.

## Route C: stay user-owned, no queue

Closest substitutes, from Q-062:

1. **Approval carries over a clean merge of `main`** (Q-062 option 1): Ron merges `main` into an
   approved PR (no conflict, no other change), waits for CI, and merges. One approval per PR, PRs
   still tested with the latest `main`. Ron's advice if the queue is not available.
2. Keep tonight's rule (option 4): a new approval for every refreshed head.
3. Turn off strict: PRs are no longer tested with the latest `main` before merging. Not advised.

## What Ron does now

Nothing changes on GitHub. Tonight's batch continues under D-233. When the owner has done step 0,
Ron opens the CI PR (A1) if Route A or B is chosen.
