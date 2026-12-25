# Equipment tags: proposals for the open rules

**Status (2026-12-21, updated for D-444 to D-449): the owner answered the eight questions below. Approved rules are marked D-448; the RFID tag form (section 9) is decided in D-485 and the `DRV-` class (section 6) in D-489. This page still changes no standard.** The standard is
`docs/equipment-tags.md` (PR #103, merged as D-251). Ron folds the accepted answers into it (D-448 and later). Nothing here is
printed, labelled, bought, wired or coded, and `inventory.toml` is not touched. Task `G-equipment-tag-rules`.

Written 2026-12-21 against `main` `1b6f512`. The task packet was written before PR #103 merged, so some of its
items are already settled; section 1 says which. Line numbers below are those of `docs/equipment-tags.md` on
`main` today, not those of the PR #103 branch.

## 1. What is already settled (not reopened)

| Item | Decision | Where it shows on `main` |
|---|---|---|
| PCA9685 prefixes | D-210: `PWM-L-` (lights), `PWM-S-` (servos); replaces `LDRV-` | `equipment-tags.md:72-73` |
| Replacement Pi and EX-CSB1 keep `PI-01` and `CSB-01` | D-225 (Q-057a), for these two units | `equipment-tags.md:26-27`, `:68`, `:70`; `inventory.toml` notes on `pi` and `csb1` |
| Prefix for CAN turnout nodes and other non-Mega microcontrollers | D-225 (Q-057b): `NODE-`; D-304: the turnout controller is `NODE-TC-` (for example `NODE-TC-01`), "other small boards keep `NODE-`" | `equipment-tags.md:74` (D-304 not yet written there); **D-444 (2026-12-21) replaces `NODE-TC-` with `MEGA-NODE-TC-` for the Mega turnout controllers** |
| The prefixes, `HUT-01` to `HUT-06`, `MEGA-01`, only colour `G` | U-04, confirmed by D-251 | `equipment-tags.md:3-6` |
| The Maestro is allowed again as a turnout controller type | D-218 (supersedes M-03) | `equipment-tags.md:86-89` |
| **New 2026-12-21** (owner, via D-444 to D-449) | | |
| Colour letters, lights with no turnout, off-track job codes, swap and retire rule, a PCA9685 never mixed, `MAE-` | **D-448** (proposals 1, 2, 3, 4, 6, 7; owner: "ok" to each) | sections 2, 3, 4, 5, 7, 8 below |
| Turnout controller prefix | **D-444**: `MEGA-NODE-TC-` replaces `NODE-TC-` (D-304) for the one-Mega-per-turnout boards (D-408); **D-489**: a separate `DRV-` class for parts inside a controller | section 6 |
| RFID readers on the test track | **D-445**: numbered by block, replacing `RFID-01` to `RFID-08`; **D-485**: the form is `RFID-B<n>-01` and `-02`, number only (alternative (b) in section 9) | section 9 |
| Full-layout RFID reader | **D-446**: the PN532 V3 (13.56 MHz, as BOS-1 and the test track), not the Grove 125 kHz; the Grove removal still needs the D-209 vote | section 9 |
| Label maker | **D-449**: none is owned; one is to be procured. Model and price go to the owner as a purchase question | section 10 |

So packet items 5 (D-210 applied) and 6 (new controller classes) shrink to the board list in section 7 and the
small rules in sections 6 and 8. The owner has since decided the rest (D-444 to D-449, D-485, D-489); what is
still open is the numbering of the `RLY-` relays.

One change since the packet affects this page. **D-408 (2026-12-21 03:44 UTC)**: each of the test track's four
turnouts gets its own Arduino Mega 2560, linked on CAN, with lamps on plain pins through TBD62083APG drivers and
**no PCA9685** (the hut 0 Mega is not one of the four). D-409 puts the 12 RFID readers on those Megas. The tags
affected are in sections 6 and 9.

## 2. Colour letters (approved, D-448)

**Lights KITT plans, and their colours:**

| Light | Colours | Source |
|---|---|---|
| Owner's example | green `G` (the only letter the owner gave) | `equipment-tags.md:12-14` |
| CROR turnout signals: per turnout F (two heads, each R/Y/G), M (R/Y/G), S (R/Y/G), 12 lamps | red, yellow, green only, "no lunar" | PR #129 `docs/cror-signals.md` section 1 (open; Q-055) |
| Block occupancy fixture, 5 LEDs per block | 3 white, 2 red | `docs/block-lights.md:35-45` (merged; owner answers 2026-12-12) |
| Pi temperature bar, 10 lit + 2 spare | 2 blue, 2 green, 3 yellow, 3 red (spare 11 and 12 uncoloured) | `docs/pi-temp-bar.md:82-86` |
| EPICAC | a blue "beer being ordered" row; the rest undecided | `docs/epicac.md:189-192`, `:184` |
| LIVE TEST window | proposed magenta ("not white, which the block lights use, and not a CROR colour"); the Unknown LED's colour is not stated | PR #135 `docs/live-test-lights.md` (open, question 4) |
| Track-power lamp | the Mega's lamp letters `G B R F Y O ?` are **states**, not colours; not a tag field | `kitt_mega` README |

**Proposal.** One capital letter, from a fixed set:

| Letter | Colour | Used by |
|---|---|---|
| `R` | red | CROR, block lights 4 and 5, temperature bar |
| `Y` | yellow | CROR, temperature bar |
| `G` | green (owner's) | CROR, temperature bar |
| `U` | blue | temperature bar, EPICAC row |
| `W` | white | block lights 1 to 3 |
| `M` | magenta | LIVE TEST (if the owner confirms the colour) |

`U` for blue, not `B`, because `B` is the block field: `L-B3-B-01` reads as "block 3, block, 01". The regular
expression (below) would still parse `B` as a colour when it follows a block number, but a person with a
label in one hand should not have to parse. `U` is the usual electrical-drawing letter for blue ("BU" in wire
colours). A colour no light has yet gets a letter only when it is first used, added to this table with the
owner's yes.

*Alternatives.* (a) `B` for blue, relying on field order and the regex: rejected, above. (b) Two letters
(`RD`, `YE`, `GN`, `BU`, `WH`): no clash, but the owner's tags already use `G`, and a tag gets 3 characters
longer on every light.

**Examples:** `L-B3-B4-T2-CCW-R-01`; `L-B2-W-01`; `L-TEMP-U-01`.

**Light pattern, as a regular expression** (blocks are `B1` to `B99`, turnouts `T1` to `T99`):

```
^L-(?:B[1-9]\d?(?:-B[1-9]\d?)*(?:-T[1-9]\d?)?(?:-(?:CW|CCW))?
     |T[1-9]\d?(?:-(?:CW|CCW))?
     |(?!CCW-)[A-Z]{3,5})-[RYGUWM]-\d{2}$
```

(written on one line, with no spaces, in code). It reads: `L-`, then an on-track part (blocks, with or without a turnout and a
direction; or a turnout alone) **or** an off-track job code of 3 to 5 letters, then one colour letter, then the
two-digit number. A direction on its own is not allowed, which is why `CCW` cannot be read as a job code.
Tested against the examples in this page and against near misses (`L-B3-B-01`, `L-CCW-G-01`, `L-PWR-B-01`).

**Decided (D-448):** the six letters `R Y G U W M`, with `U` for blue instead of the `B` that
`equipment-tags.md:108` proposes.

## 3. Lights with no turnout (approved, D-448)

`equipment-tags.md:137-138` asks whether to leave the field out (`L-B5-CW-R-01`).

**Proposal.** Yes: **a field that does not apply is left out; the order of the rest never changes.** The order is
`L - blocks - turnout - direction - colour - number`. A light with no direction (it is for trains either way)
leaves the direction out. A light with no turnout, which stands on plain track, leaves the turnout out. A
direction stays when the light is only for one direction.

**Block occupancy lights, B1 to B6.** Each block has one fixture of five LEDs (`block-lights.md:35-45`). The
fixture shows the block, not a direction, so there is no turnout and no direction. Proposed tags for block `n`:

| LED | What it is | Tag, block 5 as the example |
|---|---|---|
| 1 | current draw (white) | `L-B5-W-01` |
| 2 | sensor (white) | `L-B5-W-02` |
| 3 | logic (white) | `L-B5-W-03` |
| 4 | Pi lost (red) | `L-B5-R-01` |
| 5 | Mega lost (red, self-flashing) | `L-B5-R-02` |

B1 to B6 give 30 tags: `L-B1-W-01` to `L-B6-R-02`. The tag does not say which LED means what (the white
numbers follow the engraved order 1 to 3); the registry's title does, as for every other tag.

*Alternative.* Put the LED's meaning in the tag (`L-B5-SNS-W-01`). Rejected: it breaks the field order and adds
a fourth kind of field for five lights.

**Decided (D-448):** a field that does not apply is left out, in the fixed order, so block lights are
`L-B1-W-01` to `L-B6-R-02`.

## 4. Off-track lights (job code) (approved, D-448)

`equipment-tags.md:139-140` proposes a short job code in place of blocks, turnout and direction:
`L-PWR-G-01`, `L-TEMP-B-01`, `L-EPI-...`.

**Proposal.** A job code is **3 to 5 capital letters**, listed in a small table in `equipment-tags.md`, and a new
code needs the owner's yes (the same rule as a new class prefix, `equipment-tags.md:91`). It must not be `CCW`
(and cannot be a block `B<n>` or turnout `T<n>`, which have digits). Proposed first codes:

| Code | Job | Lights and tags |
|---|---|---|
| `PWR` | track-power lamp | `L-PWR-G-01` (or whichever colour it shows; it is one lamp, with states not colours) |
| `TEMP` | Pi temperature bar | `L-TEMP-U-01`, `-02`; `L-TEMP-G-01`, `-02`; `L-TEMP-Y-01` to `-03`; `L-TEMP-R-01` to `-03`. The spare channels 11 and 12 get tags only when something is fitted. (With `U`, not the `L-TEMP-B-01` of the standard.) |
| `EPI` | EPICAC | its rows, for example the blue order row `L-EPI-U-01`, `-02`, ... Colours and counts are not decided (`epicac.md:184`); tags wait. |
| `LIVE` | LIVE TEST window (PR #135) | `L-LIVE-M-01`; the Unknown LED's colour is not decided there, so no tag yet. |

*Alternatives.* (a) Two letters (`PW`, `EP`): too easy to confuse with a block or turnout. (b) A separate class
`IND-` for panel indicators, `IND-PWR-01`: cleaner if colour should not appear, but the owner said "every
light" gets an `L-` tag. Not recommended.

**Decided (D-448):** `PWR`, `TEMP`, `EPI` and `LIVE` are the off-track job codes. The rule that a new code needs
the owner's yes is part of the proposal and stays as proposed.

## 5. Swap and retire rule (approved, D-448)

Today (`equipment-tags.md:24-30`): a tag names a position or a job; a like-for-like swap keeps the tag
(*open: owner to confirm the general rule*); **a tag is never reused**: a retired tag stays in the registry and
the check refuses any new item that takes it.

**The two sentences collide.** D-225 says the replacement Pi keeps `PI-01`, but the Pi it replaces is retired
on `main` (`retired = 2026-12-15`, `inventory.toml` item `pi`) and the retired record still has the tag, so
"never reused, retired ones included" (`equipment-tags.md:184`) refuses the replacement. The inventory notes
today say "Tag PI-01 passes to pi_2". The rule needs to say what *retires*: the unit or the tag.

**Proposal: the unit retires; the tag retires only when its position is removed.**

1. A tag names a position or a job. The **unit** in it can change. The inventory item of the old unit gets
   `retired` and `retired_reason` (the fields on `main`); the new unit is a new item with the same tag and a new
   field `replaces = "<old item id>"`. Both stay in the file.
2. **At most one active item holds a tag.** The uniqueness check (`equipment-tags.md:184`) counts a retired
   item's tag as free for an item that names it in `replaces`, and for no other item. The tag check also
   requires that exactly one item of the chain is not retired, unless the position itself was removed.
3. **When a swap keeps the tag** (all three needed): the new unit does the **same job in the same place**, with
   the same interface (same pins, bus, address, connector), and its model or revision may differ only if a
   drawing and the pin map still hold. Examples that keep the tag: a dead LED, a servo of another make, the
   replacement Pi 5 (`PI-01`), the replacement CSB1 (`CSB-01`), a turnout Mega that replaces a Nano node in
   `MEGA-NODE-TC-02` (same job).
4. **When it does not:** a different job (a servo board that becomes a lamp board), a different place, or a
   changed interface (another I2C address, another bus): **retire the tag and issue a new one.** Renaming stays
   "retire + new tag" (`equipment-tags.md:29-30`).
5. **A tag is never given to a different position.** A retired *tag* (position removed) is never reused.
6. A swap is recorded in the same PR that records the change, with `retired_reason` saying what and why, and
   the date; the label on the new unit is printed only after the registry says so (D-212: the owner supervises
   labelling).

*Alternatives.* (a) Every swap, even a dead LED, gets a new tag: the registry fills with churn and every label
changes; rejected. (b) Only an identical model keeps the tag: stricter, but the Pi 5 and CSB1 cases already
decided by D-225 would need exceptions; rejected. (c) Rule 3 as written, but a different **model** needs the
owner's yes each time: safer, one more question per swap; possible if the owner wants it.

**Decided (D-448):** the unit retires, the tag retires only when its position goes, with a `replaces` field.
Rules 1 to 6 are the proposed wording of that decision; alternative (c) was not chosen.

## 6. Controllers after D-408 (tag decided, D-444; `DRV-` decided, D-489)

D-304 named the small controller at each turnout `NODE-TC-`. D-408 says that controller is a **Mega 2560** with
a sensor shield, not a Nano. **D-444 (owner): these boards are tagged `MEGA-NODE-TC-`**, which replaces
`NODE-TC-` for them. The one-per-turnout tags are therefore `MEGA-NODE-TC-01` to `MEGA-NODE-TC-04`.

**Effect (D-444).** Under rule 3 of section 5 the tag names the job (turnout T1's controller), not the chip.
`MEGA-` stays for the hut Megas (`MEGA-01`, the hut 0 Mega, which stays on USB to the Pi, D-408). The
`NODE-TC-` entry in the standard becomes `MEGA-NODE-TC-`, and the `NODE-` row
(`equipment-tags.md:74`, "non-Mega microcontroller") keeps `NODE-` for other small boards that are not Megas.
The class pattern is `^MEGA-NODE-TC-\d{2}$`. Note that it starts with `MEGA-`, so a check keyed on the first
word must test `MEGA-NODE-TC-` before `MEGA-`.

Parts built into a controller use the parent form: `MEGA-NODE-TC-01-DRV-01` (a TBD62083APG lamp driver or a
frog relay, new class `DRV-`, **decided in D-489**). The RFID readers are tagged by block, not by the controller
that reads them (section 9).

**Decided (D-489, owner, 2026-12-22):** yes, a separate `DRV-` class, as a part inside the controller. Still open in
this area: the numbering of the `RLY-` relays.

## 7. PCA9685 boards (D-210 applied; "never both" approved, D-448)

Tags go by **job in address order**; an address is recorded in the inventory (`i2c`), not in the tag, so moving a
board to another address does not rename it (section 5, rule 3).

| I2C | Job | Proposed tag | Source | Status |
|---|---|---|---|---|
| 0x40 | signal LED driver led1 | `PWM-L-01` | `inventory.toml` (as `equipment-tags.md:72`) | planned |
| 0x41 | signal LED driver led2 | `PWM-L-02` | same | planned |
| 0x42 | turnout servo board (test table; later one per hut, each on its own bus) | `PWM-S-01` (the next hut board `PWM-S-02`, ...) | `inventory.toml` (hut H1, H2 entries); PR #121 | planned |
| 0x43 | Pi temperature bar | `PWM-L-03` | `pi-temp-bar.md:82-90` | planned |
| 0x46 | block occupancy lights | `PWM-L-04` | `block-lights.md`; PR #133 and #139 | **dropped for hut 0** (D-421): 0x46 is released |
| 0x48 to 0x4B | turnout stop and CROR signal lamps | `PWM-L-05` to `PWM-L-08` | PR #121, #129 (open) | **held**: D-408 puts the test-oval turnout lamps on plain pins through TBD62083APG, no PCA9685, so these four may not be built |
| 0x58 to 0x5B | EPICAC light boards | `PWM-L-09` to `PWM-L-12` | `epicac.md:106`; D-203 may give EPICAC its own Mega | not decided |

Addresses 0x40 and 0x41 on `main` are already `PWM-L-01` and `-02`. Tags for the held and undecided rows are
written down only as a reservation; the check would ignore a tag that has no inventory item.

**A board that drives both lights and servos.** None is planned: the servo board 0x42 and every light board are
separate (PR #121, PR #132). **Proposal: do not mix; one board, one job.** If a design ever needs both, it goes to
the owner as a new class (for example `PWM-M-`), added to `equipment-tags.md` first. A mixed board also fights
the OE rule (servo pulses at power-up versus lamps that fail dark), which is a second reason.

**Decided (D-448):** a PCA9685 drives lights or servos, never both. The wording "a mixed board needs the owner's
yes and a new prefix" stays as proposed.

## 8. Maestro prefix (approved, D-448)

D-218 allows the Pololu Maestro again; PR #103's "no Maestro tag" rested on M-03, which D-218 superseded
(`equipment-tags.md:86-89` leaves the class open). **Proposal: `MAE-`** (`MAE-01`), a servo and channel
controller, which is not a microcontroller (so not `NODE-`) and not a PCA9685 (so not `PWM-S-`). If one drives
turnouts under D-204 its servos use the existing `SRV-` (`SRV-T1-01`). **Decided (D-448): `MAE-` for Maestro boards.**

*Alternative.* `PWM-S-` with a note: reads wrongly (a Maestro is not a PCA9685, and `PWM-S-` is a prefix the
owner approved for that chip, D-210). Not recommended.


## 9. RFID reader tags, by block (D-445, exact form proposed)

D-445 (owner: "BY BLOCK"): the test track's 12 RFID readers (PN532 V3, two per block, D-409) are numbered by
block, which replaces `RFID-01` to `RFID-08` (`equipment-tags.md:58`). D-446: the full layout uses the same
reader kind, not the Grove. The readers sit on the turnout Megas (D-409), but the tag follows the **block**, the
same way `DET-B1-01` and `IR-B4-W-01` do.

**Proposal: `RFID-B<n>-<A|B>-01`.**

- `B<n>` is the block, `B1` to `B6`, exactly as in the light tags.
- The letter says which of the block's two readers: **`A` is the one a train meets first running clockwise (CW),
  `B` the second**, CW as defined in `equipment-tags.md:111-114`. So a train heading CW reads A then B, and CCW reads B
  then A, which is what the two readers are for (direction, D-341).
- The `-01` is the rule 1 number ("ends with a number"); it stays `01` because the block and the letter already
  make the tag unique. A spare or a third reader at the same spot would be `-02`.
- Pattern: `^RFID-B[1-9]\d?-[AB]-\d{2}$`. Twelve tags: `RFID-B1-A-01`, `RFID-B1-B-01`, ... `RFID-B6-B-01`.
- The tags on the locos still belong to their train (`BEER-01`), with no tag of their own
  (`equipment-tags.md:58`). `RFID-` stays a **reader** class; BOS-1's reader stays `BOS-01-RDR-01`.

*Alternatives.* (a) `RFID-B1A-01`: shorter, but `B1A` hides the block field and breaks the light-tag habit of
`B<n>` standing alone. (b) `RFID-B1-01` and `-02`: follows the numbering rule with no new field, but the number
carries no direction meaning, which is the point of the pair. (c) End letters like the siding sensors
(`IR-B4-W-01`, west and east): needs a compass end for every block, and the loop blocks have no fixed west or east.
Recommended: the A/B form above.

**Decided (D-485, owner, 2026-12-22), against the recommendation above:** alternative (b), `RFID-B<n>-01` and
`-02`. The number has no direction or order meaning ('no direction in tag'); which reader is which is recorded
with its position in the inventory. A spare at the same spot takes the next free number. The registry gets 12
tags, `RFID-B1-01` to `RFID-B6-02`.

## 9a. Noticed, not proposed (for Ron)

- RFID purchase and evaluation are not final (Q-120, evaluation in Phase 5, D-410); only the tag form is set here.
- The `equipment-tags.md` text still says `LDRV-` is replaced and CROR tags wait for PR #129 (Q-055); both are
  still true today.
- cirKITT's Build labels and the `KITT LINK` System view read tags; neither is affected by anything here until
  the owner answers.

## 10. Label makers

**D-449 (owner): no label maker is owned; one is to be procured.** The model and price go to the owner as a
purchase question, which this page does not make: **nothing is bought or recommended for purchase here**, and no
labelling happens before the owner buys and chooses (D-212). The comparison below is background for that
question, and its prices are search results, unconfirmed. Everything below comes from one round of search
results on 2026-12-21, from the retailers' and Brother's own pages as the search reported them. **No price
was confirmed on the page**, so each must be rechecked at the link before anyone relies on it.

**What a tag has to fit.** The longest light tag, `L-B3-B4-T2-CCW-G-01`, is 19 characters; most equipment tags
are 7 to 12 (`PWM-L-01` is 8). A 12 mm tape prints text roughly 5 to 6 mm high, so 19 characters run about
60 to 70 mm; 9 mm and 6 mm tape print smaller. These sizes are my estimate, not measured on a part. Where a tag
goes (to be measured by the owner before choosing): a PCA9685 board (small flat area; a 12 mm label fits flat);
a servo body (narrow: a 9 mm or 6 mm label); a cable (wrap-around label, written once and read from either side,
or heat-shrink sleeve over the wire).

| | A. Brother PT-H110 | B. A heat-shrink capable Brother (for example PT-E300, PT-E550W or PT-P750W) | C. DYMO LetraTag 200B |
|---|---|---|---|
| Tape | TZe laminated, 3.5, 6, 9, 12 mm (Brother US spec) | TZe laminated plus HSe heat-shrink tube (5.8, 8.8, 11.7 mm) | DYMO LetraTag 12 mm only; thermal, not laminated |
| Fits a cable? | wrap TZe label, or a flexible TZe tape (check) | heat-shrink sleeve over the wire (neat, for a wire, not a plate) | wrap label; the print can rub off |
| Price | about $51.99 CAD (Staples.ca listing, unconfirmed); refurbished $34.19 CAD at Brother Canada, out of stock | printer price not found; HSe-211E tube cassette $39.99 CAD at Brother Canada (out of stock when seen) | about $44.89 (a staples.com listing; currency and Canadian price unconfirmed). 12 mm tape $11.99 to $14.49 CAD at Staples.ca |
| Canada | Staples.ca, Canadian Tire, Brother Canada | Brother Canada; HSe stock was out when seen | Staples.ca (tape) |
| Notes | the US listing says "discontinued soon": check stock | the HSe-211E page lists only these three or similar models; not confirmed for the cheaper PT-E110 or PT-D210 | non-OEM tape exists at Best Buy.ca |

Links (check before use): [PT-H110 at Staples.ca](https://www.staples.ca/products/2494431-en-brother-pt-h110-lightweight-portable-label-maker),
[PT-H110 at Brother Canada](https://www.brother.ca/en/p/PTH110),
[HSe-211E heat-shrink tube, Brother Canada](https://www.brother.ca/en/p/HSE211E),
[LetraTag 12 mm tape at Staples.ca](https://www.staples.ca/products/391318-en-dymo-letratag-label-tape-12mm-black-on-white-paper),
[LetraTag 200B](https://www.staples.com/dymo-letratag-200-bluetooth-portable-non-thermal-label-maker-black-2172863/product_24629682).

**Reading it.** A is the cheap general choice and its laminated tape survives handling. B is for wires and a
neater cable look and costs more; its heat-shrink support must be checked on the printer's own spec page, not
assumed. C is the cheapest but 12 mm only, so a servo body and a small board are awkward, and an unlaminated
thermal print fades and rubs.

**Decided (D-449):** a label maker is to be procured. The purchase question (model, tape and price, with the
parts measured first) goes to the owner separately, as a confirm-first purchase.

## 11. The owner's answers, in one list

| # | Question | Answer | Record |
|---|---|---|---|
| 1 | Colour letters | `R Y G U W M`; `U` for blue (not `B`) | D-448 |
| 2 | Lights with no turnout | leave out the field, order fixed; B1 to B6 = `L-Bn-W-01` to `-03`, `L-Bn-R-01`, `-02` | D-448 |
| 3 | Off-track lights | job codes `PWR`, `TEMP`, `EPI`, `LIVE`; a new code needs the owner's yes (as proposed) | D-448 |
| 4 | Swap and retire rule | the unit retires, the tag only when its position goes; `replaces` field | D-448 |
| 5 | Turnout controllers under D-408 | tagged `MEGA-NODE-TC-01` to `-04`; `DRV-` class **still open** | D-444 |
| 6 | A mixed PCA9685 board | never | D-448 |
| 7 | Maestro prefix | `MAE-` | D-448 |
| 8 | Label maker | none owned; one to be procured, purchase question to the owner | D-449 |
| new | RFID reader tags | by block (D-445); exact form `RFID-B<n>-A-01` or `-B-01` **proposed**, section 9 | open |

## 12. What this page did not verify

- No part was measured; every size and tape fit is an estimate.
- Label-maker prices and models are from search results only and are unconfirmed.
- The inventory and PR #129, #133, #135, #121 were read at their current heads but their open design may still
  change; the 0x48 to 0x4B and 0x58 to 0x5B rows especially.
- No hardware, serial port, track power or flashing was involved; none was touched.
- The regular expression was tested only against the examples in this page; the RFID and `MEGA-NODE-TC-` patterns
  are untested beyond reading them.
