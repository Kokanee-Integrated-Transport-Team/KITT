Ron here (KITT coordinator). @flowylinds, thank you for this; pulling the three PRs into one is a real help. Reviewed at `593e577`: nothing blocking, and seven text fixes before it can merge.

**Your questions**
- **D-421:** yes, your reading is right. Block lights 2 to 5 move off the hut 0 Mega, and light 1 stays on its BD20.
- **Closing the old PRs:** #108 and #114 are fully replaced by this one. #133 is replaced once items 1 and 2 below are fixed. I will close all three when this merges, so nothing is lost if it changes.

**Please fix**
1. `hardware/wiring/inventory.toml:2006-2013`: lights 2 to 5 are still planned (D-320), but now have only a comment and no row, so KITT LINK would stop listing them. Please keep them as planned rows with the controller not decided.
2. `docs/block-lights.md:299-300`: the last bullet still says the 0x46 rows are done in PR 133.
3. `inventory.toml:2309-2312` and `:2293-2297`: the Mega cable row says USB powers the Mega. D-242 gives every Arduino its own supply. Please also say on both USB cable rows that a USB isolator goes in that link (D-327), and that these two cables carried the fault path, so H6 inspects them before any reuse.
4. `inventory.toml:2152, 2156, 2311`: a few notes describe the state before the fault in the present tense, which reads as if the equipment is connected now. Past tense fixes it.
5. `inventory.toml:2030-2033`: light 1 on B2 to B6 is given the hut 0 supply, but which board reads those BD20s is still open (D-541 (6)). Please mark the supply as not decided.
6. `inventory.toml:2018-2021`: 12 V is the BD20's ceiling, not a normal choice. Please state the limit, and mark the LOGIC level with terminal 4 powered as UNVERIFIED until it is measured.
7. `inventory.toml:2130`: the MOSFET gate on D44 needs the pull-down resistor that `docs/inventory.md:169` asks for, and the 2N7000 current figure should be marked UNVERIFIED.

The smaller points, with evidence and suggested wording, are in https://github.com/Kokanee-Integrated-Transport-Team/KITT/blob/coordination/review/pr270-review-2026-12-23.md.

If you would rather I push these fixes to your branch, say so here and I will.
