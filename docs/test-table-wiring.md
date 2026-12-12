# Test table wiring: as-is picture and routing proposal

Status 2026-12-12: **proposal for the owner's review. Do not wire from it.** Every route is drawn on the
4' x 8' plan (`kitt/layouts/oval-4x8`), not on the real table. Nothing has been measured.

- Drawings and wire lists, one per stage:
  - **now**, one Mega: [`test-table-routing-now.svg`](../hardware/wiring/test-table-routing-now.svg)
  - **planned**, a hut per block: [`test-table-routing-huts.svg`](../hardware/wiring/test-table-routing-huts.svg)
- Data: [`hardware/wiring/test-table-routing.toml`](../hardware/wiring/test-table-routing.toml)
- Check and redraw: `python3 -m services.pi_services.table_routing [--stage now|huts] [--write]`

The owner's brief (2026-12-12): manage the real test table wiring with the other sessions. The wiring
lies on the table top for easy review and change. Suggest routing. The central control enclosure sits
inside the test table on the west curve.

## 1. What is known now

| Fact | Source | Status |
|---|---|---|
| Black = outside (longer) rail, red = inside rail | owner, 2026-12-10 | known |
| Only the black wire passes through the BD20 | owner, 2026-12-10 | known |
| Inside rails of T1 and T4 are cut (gapped) | owner, 2026-12-10 | known |
| B1 black rail already gapped at both ends | owner, 2026-12-10 | known |
| B1's BD20 is not wired right now | owner, 2026-12-11 | known |
| B5 shorts with T3/T4 closed, B6 with T3/T4 thrown | owner, reported 2026-12-10/11 | not confirmed fixed |
| Now: one Mega ("hut 0") for every sensor and light | owner rule | known |
| Planned ("soon"): one Mega and one BD20 per block, in a block hut beside each block; keep the one-Mega table working meanwhile | owner, 2026-12-12 | known; hut positions not known |
| The huts talk to the Pi over RS-485 on Cat5e, daisy-chained | owner, 2026-12-12 | known |
| Turnout servos run from a PCA9685 on their hut's Mega (Mini Maestro dropped) | owner, 2026-12-12 | known; breakout model, servo model and supply not known |
| Control enclosure inside the west curve | owner, 2026-12-12 | known; size and position are the enclosure session's draft |
| Every Arduino has its own supply | owner, 2026-12-12 | known |
| HO, 22" radius curves | owner, 2026-12-09 | known |
| Table size 4' x 8', 16 gaps, prog track at table centre | the plan only | **not known** |
| Feeder positions, gauges, colours, lengths | - | **not known** |
| Whether B1's red rail has its own feed | - | **not known** |

Cirkitt's pin-level model (`hardware/wiring/test-track.toml`) has six wires (W001-W006), all
placeholders. Cirkitt PRs 96 and 98 (open) place one Mega with the BD20, temperature bar and lamp; the
one-Mega-per-block decision changes that, and this proposal leaves those files alone.

## 2. Two stages

Owner, 2026-12-12, on six huts: "soon, yes. currently only one. allow for advancing design while still
keeping the current one mega setup functional". So the routing file holds two stages, each checked and drawn
on its own. The move from one to the other is additive and happens only when the owner says so.

- **Now (one Mega, "hut 0")**: runs `0-...`. The Mega, its PCA9685 servo board and B1's BD20 sit in the control
  enclosure. Out of its downspouts come: a plain red/black track bus (north and south trunks, east-curve spur,
  B1's feed through its BD20, programming track) on the east and rear-40 mm downspouts; a logic spine on the
  rear-230 mm downspout with a right-angle branch to each turnout (IR foul, stop lights, signals); and a servo
  spine on the rear-360 mm downspout with one lead per turnout. Only B1 has a BD20 today.
- **Planned (huts)**: described below.

## 3. Planned routing (huts)

Each block gets its own Mega and BD20 in a block hut beside the block, as on the full-size layout. H1 (B1,
with T1/T4) and H2 (B2, with T2/T3) are turnout huts. Hut size is the Block Hut session's draft
(171 x 93 mm); the positions are placeholders.

Groups, each in its own labelled clip or channel: **DCC** (red), **hut link** (blue: 12 V and the bus to
the Pi), **hut local** (orange: servo, IR, lights), **power entry** (green), and inside the enclosure
**low-voltage DC** and **USB**. The drawing colours are for the drawing only.

1. **The enclosure feeds the huts, one downspout per group.** The Central Control Enclosure's draft (494 x
   287 mm, long side east-west, east edge where T1/T4 start, front facing south; not confirmed by the owner)
   has U-channel downspouts to table level. The east downspout carries DCC. The rear one 360 mm from the
   west end carries the hut links. The rear ones at 40 mm and 230 mm are spare now. The power bar cord leaves
   at the rear-west corner. EPICAC, the Pi temp bar and the track-power lamp are on the enclosure's front.
   What drives them now that the Megas are in the huts is an open question.
2. **DCC: a bus to each hut, a feeder from each hut.** The CSB1's track A goes to a strip in the enclosure.
   Red/black trunks run 3" inside the inner track (north at y 5.5", south at y 39"). Each hut taps the bus
   pair, and its block's feeder leaves the hut with the black wire through that hut's BD20. 16 AWG
   red/black, the heaviest the CSB1 terminals take. The worst path, CSB1 to H2 to B2, loses about 0.19 V per
   conductor at the CSB1's 5 A trip, under the 0.25 V warning. That's 0.14 V on DCC-H2 plus 0.05 V on F-B2:
   the checker checks each run on its own, so series runs through a hut are added up here by hand.
3. **Hut link spine** (y 14", with a south branch at y 31"). Two things run along it:
   - **12 V:** one 12 V pair (20 AWG) per hut, home-run from the 12 V supply, so no hut's current passes
     through another hut. Each hut makes 9 V for its Mega and 5 V for its PCA9685s from it (Block Hut draft).
   - **The Pi bus:** RS-485 on Cat5e (owner, 2026-12-12, hut doc Q9; picked because it carries 50-200 ft on
     the full-size layout, where USB stops at 5 m). It is daisy-chained Pi > H1 > H3 > H4 > H2 > H6 > H5
     through each hut's two RJ45 jacks, with a 120 ohm terminator at the Pi's USB-RS-485 adapter and at H5. Each hut's RS-485 module goes on
     Serial1, 2 or 3, never Serial0 (Mega Firmware rule: bootloader-stuck risk). The Pi polls each hut by id,
     and huts never send on their own.
   All six 12 V pairs run together at the enclosure (12 conductors). The longest, to H5, can carry 2.66 A before a
   1.5% drop on 12 V. The bundle factors are provisional: `cirkitt_wire.py` marks them unconfirmed
   (MIL-W-5088 via a secondary source).
4. **Hut local leads** go only from a hut to its own block: H1 to T1 and T4, H2 to T2 and T3 (servo, IR foul
   sensor, stop lights, signal heads), and H3-H6 to their block's trackside lights. 22 AWG.
5. **DCC and low voltage stay 3" apart** where they run alongside, and **cross only at right angles**.
   The checker enforces both on the drawing.
6. **4" service loop at each end** of every run. Label both ends (Equipment Tags session's labels).
7. **Board power** (owner, 2026-12-12): every Arduino has its own supply. Here that is the 12 V hut-link
   supply (`P-12V`, on the power bar with the CSB1's) and each hut's own bucks; lights, servos and fans
   never run through a Mega's regulator. The swap away from today's USB-powered Mega is a hardware step
   that needs the owner's yes.

## 4. B5/B6 shorts and the feeders (not confirmed)

The reported pattern is that **whichever south track is lined up shorts**. That fits power-routing
(live-frog) turnouts: the lined-up track takes polarity through the frog at each end, so a feeder with red
and black swapped, or a missing gap at T3 (only T1 and T4 are recorded as gapped), puts opposite polarity
on the same rail. This is a hypothesis from the description only. The photos of T3 and T4 below would
settle it. Until then, no feeder is proposed beyond what the plan shows, and B5/B6 feeders need gaps at
both ends (both rails) if they are to have their own BD20s.

## 5. What I need from the owner

References, not choices:

1. **Photos**: the whole table top from above; close-ups of T1-T4 showing the gaps and any feeders;
   how wires cross the track today; the underside if anything goes through the table.
2. **A sketch with dimensions**: table length and width, the enclosure's size and place on the west curve,
   and where the power outlet is (which side power enters).
3. **Turnout make and model** (live/power-routing frog or insulated frog).
4. **Wire on hand**: a photo of the spools or labels (gauge, colour).
5. **Servo model and which PCA9685 breakout**, if the Turnout Servos session doesn't have them.
6. Is the 1 ft programming track on this table?
7. **Where each hut goes**: mark H1-H6 on the sketch, or say if the drawn spots (beside each block, inside
   the oval) are fine.
8. **What drives the enclosure's lights** (EPICAC, the Pi temp bar, the track-power lamp) now that the
   Megas are in the huts.
9. **The BD20's size** (a photo with a ruler), so each hut has room for it.

Once the photos and sketch arrive, the paths are redrawn from them, each run the owner confirms becomes
`known`, and the confirmed runs go into Cirkitt's wiring model (`test-track.toml`) in a PR coordinated
with Cirkitt Designer. Printable labelled clips follow, matched to the enclosure's downspouts (U-channel about 16 mm wide with
snap-on covers), one colour per group.
