"""D-631 check after a board refresh: flag PR cards whose review mark may be stale.

Usage: python -I bassam_flags.py <new meta/prs json> <KITT-joe path> [<since iso time>]
1. note_sha is not the GitHub head and the note does not say 'Re-check pending'.
2. a review/ record for the PR was committed after <since> (a new verdict the card may not show).
"""
import json, re, subprocess, sys

prs = json.load(open(sys.argv[1], encoding="utf-8"))
repo = sys.argv[2]
since = sys.argv[3] if len(sys.argv) > 3 else None
flags = []
for x in prs["items"]:
    if x.get("review") in (None, "", "not-reviewed"):
        continue
    ns, head = str(x.get("note_sha", "")), x["sha"]
    if ns and not head.startswith(ns[:7]) and "re-check pending" not in str(x.get("note", "")).lower():
        flags.append("#%d: note_sha %s is not the head %s and the note has no 'Re-check pending'" % (x["n"], ns[:7], head[:7]))
try:
    base = json.load(open("bassam/tools/head_baseline.json"))
except OSError:
    base = {}
for x in prs["items"]:
    b = base.get(str(x["n"]))
    if b and not x.get("note_sha") and x["sha"] != b:
        flags.append("#%d: no note_sha and GitHub's head moved from %s (2026-12-23 baseline) to %s" % (x["n"], b[:7], x["sha"][:7]))
if since:
    out = subprocess.run(["git", "-C", repo, "log", "--since", since, "--name-only", "--format=", "--", "review/"],
                         capture_output=True, text=True).stdout.split()
    nums = set()
    for f in set(out):
        for a, b in re.findall(r"(?:pr|cror-)(\d+)(?:-(\d+))?", f):
            lo, hi = int(a), int(b or a)
            if hi - lo < 10:
                nums.update(range(lo, hi + 1))
    open_n = {x["n"] for x in prs["items"]}
    for n in sorted(nums & open_n):
        flags.append("#%d: a review/ record changed since %s; check the card's mark matches it" % (n, since))
print("\n".join(flags) if flags else "no flags")
