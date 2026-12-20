"""Sync the dashboard's meta/people.core from GitHub (D-356).

Owner rule (2026-12-20): anyone in the GitHub organization or a collaborator on
the KITT repository is added to the dashboard automatically.

Usage (at each Ron check-in, beside refresh_prs.py):
    python -I tools/sync_people.py --current <saved meta/people.json> --out <new.json>
Then, only if it prints ADDED or PENDING lines, write <new.json> to meta/people
with set and if_version.

Rules:
- Adds every org member, outside collaborator and pending invitee not yet in
  core, with role "member" ("pending" for an open invitation) and uid "".
  people.md decides core and owner roles; Ron changes those by hand.
- Turns "pending" into "member" once the login is a member or collaborator.
- Never removes a row. A login in core that is no longer on GitHub is printed
  as GONE for Ron to look at.
"""
import argparse
import json
import subprocess
from datetime import datetime, timezone

GH = r"C:/Program Files/GitHub CLI/gh.exe"
ORG = "Kokanee-Integrated-Transport-Team"
REPO = ORG + "/KITT"


def logins(path):
    out = subprocess.run([GH, "api", path, "--paginate", "--jq", ".[].login"],
                         capture_output=True, text=True, check=True).stdout
    return {l.strip() for l in out.splitlines() if l.strip()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--current", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    doc = json.load(open(a.current, encoding="utf-8"))
    doc = doc.get("data", doc)
    core = doc.setdefault("core", [])
    known = {p.get("login"): p for p in core if isinstance(p, dict)}

    active = logins(f"orgs/{ORG}/members") | logins(f"repos/{REPO}/collaborators?affiliation=outside")
    pending = logins(f"orgs/{ORG}/invitations") - active

    changed = False
    for login in sorted(active | pending):
        role = "member" if login in active else "pending"
        p = known.get(login)
        if p is None:
            core.append({"login": login, "role": role, "uid": ""})
            print(f"ADDED {login} ({role})")
            changed = True
        elif p.get("role") == "pending" and role == "member":
            p["role"] = "member"
            print(f"JOINED {login}")
            changed = True
    for login in known:
        if login not in active and login not in pending:
            print(f"GONE {login} (not removed; check)")
    if changed:
        doc["updated"] = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    json.dump(doc, open(a.out, "w", encoding="utf-8"), ensure_ascii=False)
    print("changed" if changed else "no change")


if __name__ == "__main__":
    main()
