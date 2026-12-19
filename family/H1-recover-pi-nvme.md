# H1: Recover the Pi's NVMe drive (human task, top priority)

- State: open, nobody assigned (supervisor: `questions.md` Q-016)
- Owner of the outcome: `matthew-wahl-FLOW`
- Last checkpoint: 2026-12-18 (Ron, task created)

## Why

The Pi 5 shows a red LED only and is judged dead. Its 512 GB NVMe is untested and may have the only
copies of `services/data/` (users, orders, logs), Mom's memory folder and Mom's session transcripts.
Nothing else in this project is as hard to replace.

## What to copy (read-only)

1. Mom's memory: `/home/flowtrain/.claude/projects/-home-flowtrain-KITT/memory/` (all files).
2. Mom's and the workers' transcripts: every `*.jsonl` under `/home/flowtrain/.claude/projects/` (Mom's are in `-home-flowtrain-KITT/`; worker sessions may be in other project folders, for example worktree paths).
3. `/home/flowtrain/KITT/services/data/`: **private**. Copy it to the owner's private storage only. It never goes in git or on the dashboard.
4. Unpushed work in `/home/flowtrain/KITT` and its worktrees (`.claude/worktrees/*`): note any branch with commits not on GitHub (`git log --branches --not --remotes --oneline`) and any untracked files, and tell Ron before copying them anywhere.

## Known from Mom's handbook (2026-12-19)

Mom's handbook (`history/mom-handbook-2026-12-12.md`) has the most important memories in full and the rest one line each. The full memory files, the onboarding build script (`/home/flowtrain/.claude/projects/-home-flowtrain-KITT/onboarding/build.py`), the session notes (`/home/flowtrain/.config/Claude/side-session-notes/`) and the Mega firmware backup (`~/firmware-backups/`) are still only on the NVMe.

## How

1. Take the NVMe out of the Pi's adapter. Put it in a USB NVMe enclosure with an RTL9210 or JMS583 chip.
2. The Pi's root partition is Linux ext4, which Windows cannot read by itself. Use a Linux PC or a Linux live USB, mounting read-only (`mount -o ro`). On Windows, WSL2 `wsl --mount <disk> --partition 2 -o ro` works with administrator rights.
3. **Never** click "Initialize disk", "Format" or a repair prompt that Windows or any tool offers. Close it and unplug.
4. Copy items 1 and 2 to a folder and give Ron the path. Ron reads Mom's memory in full and merges it into this branch with personal names removed.

Not verified by Ron: the drive's condition and its partition layout.

## Optional, separate yes

Booting the Pi from a fresh SD card or trying bootloader recovery was never tried. It powers possibly
damaged hardware, so it needs a yes from the person at the hardware in the session doing it, and the
owner should say whether Q-010 (fault cause) must be settled first.

## Done means

Mom's memory and transcripts are in Ron's hands (or confirmed lost), `services/data/` is safe in
private storage (or confirmed lost), and unpushed branches are listed.
