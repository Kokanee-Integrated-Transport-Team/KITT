# G-tag-rules-fold: fold the decided tag rules into docs/equipment-tags.md

| Field | Value |
|---|---|
| Task id | `G-tag-rules-fold` |
| Title | Equipment tags: fold D-444 and D-448 into `docs/equipment-tags.md` |
| State | assigned to `joe-braun-FLOW` by the owner, 2026-12-21 19:39 UTC (Ron XII) |
| Kind | docs only; one PR; no hardware, no code, no buying |
| Model (D-359) | Sonnet, effort medium |
| Estimate | about 40k tokens (read `docs/equipment-tags.md` and `docs/equipment-tags-proposals.md`, about 35 KB; one docs diff) |
| Branch | `member/joe-braun-FLOW/tag-rules-fold` from `origin/main` |
| Last checkpoint | 2026-12-21 (Ron XII) |

## 1. Goal and done means

`docs/equipment-tags.md` on `main` (after #214 and #215, `368de66`) still marks rules as open that the owner
has decided. Make it the single standard again, with `docs/equipment-tags-proposals.md` (your #215) as the
record of how each was decided.

Done means one docs PR that:

1. Applies D-448 (owner 2026-12-21, confirmed on Q-139): colour letters `R Y G U W M` (`U` = blue); a light with
   no turnout leaves the field out in the fixed order (`L-B5-W-01`); off-track job codes `PWR`, `TEMP`, `EPI`,
   `LIVE`, and a new code needs the owner's yes; swap and retire (the unit retires, the tag retires only when its
   position goes, with a `replaces` field); a PCA9685 drives lights or servos, never both; `MAE-` for Maestro
   boards. Replace the matching *Open:* notes (`docs/equipment-tags.md` about :86 to :91 on `main`).
2. Keeps D-444 as it is (`MEGA-NODE-TC-` for the test-track turnout Megas).
3. Leaves these still **open**, marked as open, and says who decides: the RFID reader tag form (D-445 says by
   block; the exact form, for example `RFID-B<n>-A-01`, is not decided) and the `DRV-` class for lamp drivers and
   frog relays (D-444 leaves it open). Ron puts both to the owner on one card; do not decide them.
4. Points to `docs/equipment-tags-proposals.md` for the reasoning, and changes nothing else in that file.

## 2. Rules

Follow `FAMILY.md` (worker prompt) and the may / may not list on the board. Docs only. Cite decisions by id; do not
reword the owner's decisions beyond what `decisions.md` records. Report on the task card (start report first).
