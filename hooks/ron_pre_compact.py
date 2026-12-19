"""PreCompact hook for Ron sessions: save the coordination branch before the context is compacted.

Commits any uncommitted changes in this worktree and pushes them, so a compaction never loses
half-written records. Never force-pushes; never blocks the compaction (always exits 0).
Decision D-220.
"""
import pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent

def git(*args):
    r = subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, encoding="utf-8", errors="replace")
    return r.returncode, (r.stdout + r.stderr).strip()

try:
    _, status = git("status", "--porcelain")
    if status:
        git("add", "-A")
        git("commit", "-q", "-m", "Ron: automatic checkpoint before context compaction",
            "-m", "Saved by hooks/ron_pre_compact.py; review on the next check-in.", "-m", "Coordinator: Ron")
    rc, out = git("push", "-q", "origin", "coordination")
    if rc != 0:
        git("pull", "-q", "--rebase", "origin", "coordination")
        rc, out = git("push", "-q", "origin", "coordination")
    print("Ron pre-compaction checkpoint: %s; push %s." % ("changes committed" if status else "nothing to commit", "ok" if rc == 0 else "FAILED: " + out[:300]))
except Exception as e:  # never block compaction
    print("Ron pre-compaction checkpoint failed: %s" % e)
