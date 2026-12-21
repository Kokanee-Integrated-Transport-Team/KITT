# How the DCC commands reach each turnout controller

Ron X, 03:5x UTC 2026-12-21 (20:5x Vancouver 2026-12-20, UTC-7). Owner asked to settle it ("Settle it now", in session). Research only; nothing built or powered (D-215). Workflow `wf_51375493-8b1`: a researcher (sources read 2026-12-20/21: DCC-EX docs and CommandStation-EX master `fbbcacf`, EX-CSB1 schematic, NMRA S-9.7.1.1 2024, TI DRV8874 SLVSF66A, TIA TSB-184-A via CommScope, TCS CS-105) and an adversarial checker. Owner question: Q-123, answered 03:54 UTC: **A, the district tap (D-412)**.

## The question

Throws and aspects reach each turnout controller only from the CSB1, as DCC accessory and signal packets (D-228, D-320), read by an optocoupler on the controller with the NmraDcc library. Where does that optocoupler take its DCC from?

## Facts (verified unless marked)

1. Every MAIN output carries every accessory and signal packet (one main waveform on all MAIN tracks). An output that is OFF or in overload carries nothing. Accessory packets are sent 3 times, not refreshed, so 'lined' and aspect freshness must come from EX-RAIL re-sending.
2. A booster CSB1 takes its signal from a command-station MAIN output into its RailSync input J110, which is opto-isolated (TLP2361, EX-CSB1 schematic). DCC-EX recommends a dedicated command-station output for the booster feed.
3. S-9.7.1.1 (2024) allows a DCC signal on Cat5e pins 4 and 5 (ALT); wiring rated at least 1 A; TCS ships products that do this for boosters.
4. Cat5e 24 AWG: 0.5 A per conductor (TIA TSB-184-A).
5. The per-output trip on a CSB1 can be lowered only by a custom firmware build; the DRV8874 hardware trip is 6 A minimum, 10 A typical, within microseconds.
6. Typical controller input: 6N137 optocoupler, 1 kohm 1 W series resistor, anti-parallel 1N4148, 1 kohm pull-up, 0.1 uF; about 11 to 15 mA at 12 to 16 V.

## Options

**A. District tap (Ron advises).** Each turnout controller's DCC optocoupler is wired to its own district's track bus, upstream of every BD20 sense loop, at the far end of the bus. Cat5e carries CAN only; pins 4 and 5 stay open.
- A dead or tripped district cannot deliver a throw or a proceed aspect to its controllers: the command and the proof that the district is live are the same signal. The controller treats no DCC edges for a short window as a dead district: signals red, lined confirmation lost (D-001, D-395).
- Stock DCC-EX firmware; no extra bus, no series resistors, no ALT wiring.
- The turnout, its frog and guard rails sit wholly inside one district (turnout research, part B item 1), so the controller's district is unambiguous.
- The booster feed is one short pair from the command station's dedicated output to the booster's J110.

**B. Accessory bus on Cat5e pins 4 and 5.** A command-station output with no track drives a DCC bus through every controller and into the booster's J110. Commands survive a district short, but:
- every controller then needs a separate district-live input, read dynamically, that also refuses throws, to keep the interlock A has by construction;
- a short or cut anywhere on the chain stops every turnout downstream and, through RailSync, switches off the booster districts;
- it needs series resistors in both legs (about 2 x 8.2 ohm, 5 W), a custom 500 mA firmware build, a node ceiling of about 20, and care with earth paths, since the bus is in the command station's supply domain.

## Rules for option A

1. Tap point: the district bus upstream of every BD20 sense loop. On a detected block feeder the 11 to 15 mA opto draw is 6 to 8 times the BD20's 1.9 mA trip, so the block would read occupied for good.
2. Dynamic read: the controller counts DCC edges; a steady level of either value means dead.
3. Same circuit for the D-395 district-presence detectors read by the CSB1.
4. The optocoupler side on the track is kept apart from the controller's ground, CAN ground and the 12 V return (D-327, D-397).
5. On the Mega (D-408): the MCP2515 interrupt uses D2 in the RFID pin plan, so the DCC input takes another external-interrupt pin (D3, D18 or D19); settled in the controller design.
6. Commissioning: measure AC volts across each command-station-to-booster gap (close to 0 V) to prove the booster is in phase.

## Basis

D-001, D-228, D-320, D-327, D-395, D-397, D-400, D-402, D-408; `review/turnout-interlock-2026-12-21.md` sections 4 and 5.3; `review/nano-node-lamps-i2c-can-2026-12-21.md` (row 21: pins 4 and 5 open, which stands under A).
