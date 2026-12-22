"""Refresh the dashboard record meta/prs from GitHub (Ron's check-in step).

Reads the current meta/prs document (a JSON file saved with the ArtifactData tool, `out_dir`),
asks GitHub for every open PR, and writes a new document that keeps Ron's hand-written fields
(review, note, mom, note_sha) and replaces the fields GitHub can tell us:

  sha, title, author, base, head, draft, behind, ahead, ci, merge_state, gh_updated, checked

`queue` is also set from GitHub's merge queue on main: a PR in the queue gets 'queued HH:MM UTC, position N'
(the time it entered the queue). A value of that form is dropped once the PR leaves the queue; any other
value Ron wrote by hand is kept as before.

`note_sha` marks a note written for an older head: when a PR's head changes, the old head is kept
in `note_sha` until Ron rewrites the note (then Ron removes `note_sha` or sets it to the new head).
The page shows a flag on such notes.

Usage:
  python -I tools/refresh_prs.py --current <meta/prs.json> --out <new.json> [--repo owner/name]

Prints one line per change (new PR, closed PR, head changed) so the check-in can note them.
Needs the GitHub CLI (`gh`) signed in. Writes nothing to GitHub.
"""
import argparse
import json
import os
import shutil
import subprocess
import sys
import time
from datetime import datetime, timezone

HAND_FIELDS = ("review", "note", "mom", "note_sha", "queue")


def gh_exe():
    exe = shutil.which("gh")
    if exe:
        return exe
    win = r"C:\Program Files\GitHub CLI\gh.exe"
    if os.path.exists(win):
        return win
    sys.exit("refresh_prs: the GitHub CLI (gh) was not found")


def gh_json(args):
    out = subprocess.run([gh_exe()] + args, capture_output=True, text=True, encoding="utf-8")
    if out.returncode != 0:
        raise RuntimeError(out.stderr.strip()[:300])
    return json.loads(out.stdout)


def ci_summary(rollup):
    states = []
    for c in rollup or []:
        concl = (c.get("conclusion") or c.get("state") or "").upper()
        status = (c.get("status") or "").upper()
        if status and status != "COMPLETED" and not concl:
            states.append("running")
        elif concl in ("SUCCESS", "NEUTRAL", "SKIPPED"):
            states.append("passed")
        elif concl in ("PENDING", "EXPECTED", "QUEUED", "IN_PROGRESS", ""):
            states.append("running")
        else:
            states.append("failed")
    if not states:
        return "none"
    if "failed" in states:
        return "failed"
    if "running" in states:
        return "running"
    return "passed"


def merge_queue(repo):
    """{PR number: 'queued HH:MM UTC, position N'} for the merge queue on main; {} if GitHub cannot say."""
    owner, name = repo.split("/", 1)
    q = ('query{repository(owner:"%s",name:"%s"){mergeQueue(branch:"main"){entries(first:50)'
         '{nodes{position enqueuedAt pullRequest{number}}}}}}' % (owner, name))
    try:
        data = gh_json(["api", "graphql", "-f", "query=" + q])
        nodes = (((data.get("data") or {}).get("repository") or {}).get("mergeQueue") or {}).get("entries", {}).get("nodes") or []
    except Exception:
        return {}
    out = {}
    for e in nodes:
        t = str(e.get("enqueuedAt") or "")
        hhmm = t[11:16] if len(t) >= 16 else "?"
        out[int(e["pullRequest"]["number"])] = "queued %s UTC, position %s" % (hhmm, e.get("position"))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--current", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--repo", default="Kokanee-Integrated-Transport-Team/KITT")
    a = ap.parse_args()

    cur = json.load(open(a.current, encoding="utf-8"))
    cur = cur.get("data", cur)
    old = {int(x["n"]): x for x in cur.get("items", []) if str(x.get("n", "")).isdigit()}

    prs = gh_json(["pr", "list", "-R", a.repo, "--state", "open", "--limit", "300", "--json",
                   "number,title,author,baseRefName,headRefName,headRefOid,isDraft,mergeStateStatus,statusCheckRollup,updatedAt"])
    # GitHub computes mergeability lazily: the first read after a change can say UNKNOWN. Read those PRs once more after a
    # short wait, so the board does not take UNKNOWN as a real state (Ron IX, 2026-12-21).
    unknown = [p["number"] for p in prs if (p.get("mergeStateStatus") or "UNKNOWN") == "UNKNOWN"]
    if unknown:
        time.sleep(5)
        for p in prs:
            if p["number"] in unknown:
                try:
                    again = gh_json(["pr", "view", str(p["number"]), "-R", a.repo, "--json", "mergeStateStatus"])
                    p["mergeStateStatus"] = again.get("mergeStateStatus") or p.get("mergeStateStatus")
                except Exception:
                    pass
    queued = merge_queue(a.repo)
    now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    items, changes = [], []
    for p in sorted(prs, key=lambda x: x["number"]):
        n = p["number"]
        o = old.get(n, {})
        it = {k: o[k] for k in HAND_FIELDS if k in o}
        sha = p["headRefOid"]
        if not o:
            it["review"] = "not-reviewed"
            changes.append("new PR #%d %s by %s at %s" % (n, p["title"][:60], p["author"]["login"], sha[:7]))
        elif o.get("sha") and o.get("sha") != sha:
            changes.append("head changed #%d %s -> %s" % (n, str(o.get("sha"))[:7], sha[:7]))
            if "note_sha" not in it and o.get("note"):
                it["note_sha"] = o["sha"]
        behind = ahead = None
        try:
            cmp = gh_json(["api", "repos/%s/compare/%s...%s" % (a.repo, p["baseRefName"], sha), "--jq", "{a:.ahead_by,b:.behind_by}"])
            ahead, behind = cmp.get("a"), cmp.get("b")
        except Exception:
            pass
        it.update({
            "n": n, "title": p["title"], "author": p["author"]["login"], "base": p["baseRefName"],
            "head": p["headRefName"], "sha": sha, "draft": bool(p["isDraft"]), "behind": behind, "ahead": ahead,
            "ci": ci_summary(p.get("statusCheckRollup")), "merge_state": p.get("mergeStateStatus") or "",
            "gh_updated": p.get("updatedAt") or "", "checked": now,
        })
        if n in queued:
            if it.get("queue") != queued[n]:
                changes.append("queue #%d: %s" % (n, queued[n]))
            it["queue"] = queued[n]
        elif str(it.get("queue", "")).startswith("queued "):
            changes.append("queue #%d: left the merge queue" % n)
            it.pop("queue")
        it.setdefault("review", "not-reviewed")
        items.append(it)
    for n in sorted(set(old) - {p["number"] for p in prs}):
        changes.append("no longer open #%d %s" % (n, str(old[n].get("title", ""))[:60]))

    doc = {"items": items, "source": "GitHub API via tools/refresh_prs.py; review, note and mom are Ron's", "updated": now}
    with open(a.out, "w", encoding="utf-8") as f:
        json.dump(doc, f, ensure_ascii=False)
    size = os.path.getsize(a.out)
    print("open PRs: %d, record %d bytes%s" % (len(items), size, " (over 30 KB: shorten notes)" if size > 30000 else ""))
    for c in changes:
        print(c)


if __name__ == "__main__":
    main()
