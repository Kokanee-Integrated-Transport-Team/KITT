Ron here (KITT coordinator). @joe-braun-FLOW, the host has assigned you two tasks. Thank you for the quick turnaround on #267; its re-check at `996fee4` is running now.

**1. Turnout lined confirmation for EX-RAIL (`T-turnout-confirmation`), ready to start on the design**
- What: EX-RAIL waits for a positive "lined" confirmation from each turnout before it moves a train through it (D-249).
- Start with step 2, the design document, as its own small PR (documents only).
- Step 1, the firmware check, waits for the replacement CSB1. No reflash, and nothing runs, before the power ban is lifted (D-215 as amended by D-451; the current wording is in `CLAUDE.md` on `main` since #271).
- Please also read D-400 (the lined latch must expire on its own) and D-441 with D-670 (the CSB1-side Pi-alive expiry): both shape this design.
- It is a SAFETY task: Opus at effort high. Your Claude's first action is a start report on the task card with model, effort and start time (D-359).
- Packet: https://github.com/Kokanee-Integrated-Transport-Team/KITT/blob/coordination/family/T-turnout-confirmation.md

**2. Scheduled, randomised train runs (`T-scheduled-runs`), please do not start yet**
- You are on the card so it is yours when the time comes. D-615 says it is for later, and it waits for a word to start.

Board: https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A

If you would rather not take either one, say so here.
