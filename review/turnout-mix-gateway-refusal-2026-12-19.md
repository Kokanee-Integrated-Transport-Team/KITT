# Turnouts: mixing controller types, the feedback gateway, refused throws (2026-12-19)

Ron, on the owner's questions in Ron's session (2026-12-19 22:2x UTC, written by 22:24): "can it be both" (Q-033), "explore" the
gateway (Q-044) and how a refused throw reaches the CSB1. Basis: `review/q033-turnout-controller-2026-12-19.md`,
`review/q033-open-facts-2026-12-19.md`, D-001, D-203, D-204, D-207, D-228, `CLAUDE.md`. Nothing here is
verified on hardware; no decision is made here.

## Big picture

All three questions meet at one design choice: what the turnout controllers say back, and to whom.
If every controller, whatever board it runs on, sends the same messages on the same bus, then mixing
board types costs little, the gateway is one small box, and the CSB1 can be told about a refusal by a
positive "lined" message rather than by silence. The safe default throughout is the `CLAUDE.md` rule:
ambiguous state means Stop.

## 1. Can it be both (node per turnout and hut Mega)?

Yes. D-204 already requires the turnout interface to accept any controller type, and both types
receive the throw the same way (a DCC accessory packet from the CSB1 on the rails) and refuse locally
on a fouled or unknown IR check. Q-033 only picks the default.

What mixing costs, unless it is designed for:

- two firmware builds to write, test and keep in step (no turnout firmware exists yet for either);
- two spare sets and two install procedures; Cirkitt models both;
- two feedback paths if the hut Mega reports over USB or RS-485 and the nodes over CAN (Q-044).

How to make "both" cheap: one turnout-controller firmware that runs on a Nano-class board (1 or 2
turnouts) or a Mega (up to 4 per DCC board address, more with more addresses), with the turnout count
set in configuration, the same rules (#121 sections 3 to 6) and the same CAN messages. Then a "hut" is
simply a controller with more turnouts, placed where turnouts cluster (a crossover, a yard ladder),
and a node is the same controller where a turnout stands alone. This also covers the owner's earlier
question of one node for a siding's two turnouts.

## 2. The gateway that brings feedback to the Pi (Q-044)

What it carries: point positions, refusals, IR state, node heartbeats (and block detectors and RFID if
nodes read them). Never commands: those come from the CSB1 on the rails (D-207, D-228).

| Option | How | For | Against |
|---|---|---|---|
| A. Pi with an isolated CAN board | e.g. Waveshare 2-channel isolated CAN HAT+ (PiShop, $29.95 CAD, open facts note 6); Linux SocketCAN, which Python's standard `socket` module supports (fits the stdlib-only rule) | Fewest parts; the Pi is already where state lives | Puts the Pi on the layout bus wiring; after the 120 V fault, the Pi's protection relies on that board's isolation; HAT occupies the Pi's header |
| B. The original Mega as gateway | MCP2515 on the Mega, USB to the Pi (#147's plan) | No new board type | Conflicts with D-203(2): the original Mega goes to EPICAC |
| C. A small dedicated gateway board | Nano-class or similar with an isolated CAN transceiver, USB to the Pi (through a USB isolator if Q-011 chooses one) | Keeps the Pi off the bus; replaceable; fits D-203 (separate microcontrollers) | One more board and firmware; the CAN transceiver supply risk applies (open facts) |
| D. The CSB1 listens itself | LCC or CBUS adapter on a CSB1 serial port (EX-RAIL `ONLCC`, `ONACON`) | Feedback reaches EX-RAIL directly and works with the Pi offline (also answers section 3) | Adapter hardware and firmware not verified; nodes would speak LCC or CBUS |
| E. RS-485 instead of CAN | M-04's hut link, Pi polls each hut | Known from #121, #128 | Q-044 is exactly this choice; D-207 approved CAN for nodes |

Ron's leaning, not advice yet: C for the Pi side (it keeps the Pi electrically apart from the layout,
which matters after the fault), with D studied as the way EX-RAIL hears the same messages. A is the
cheapest fallback. Gateway lost: nodes still decode and refuse; the Pi shows every sensor UNKNOWN.

## 3. How a refused throw reaches the CSB1

Why it matters: a node refuses a throw locally (D-204), but DCC-EX 5.6.6 gives EX-RAIL no feedback on
the DCC path (open facts, fact 4). An EX-RAIL sequence that threw a turnout and then moves a train
would not know the points stayed put.

Design rule to keep it safe whatever the route: EX-RAIL waits for a positive "lined" confirmation per
turnout before it moves a train through it. No confirmation (refused, lost, Pi down, gateway down)
means the train waits. A missing message then can never look like success.

| Route | How | Works with the Pi offline | State |
|---|---|---|---|
| a. Pi relay | Feedback reaches the Pi (section 2); the CSB1's port owner sends `</ LATCH id>` (lined) or `</ UNLATCH id>`; EX-RAIL checks `IF(id)` before moving | No: with the Pi down nothing confirms, so trains wait (safe) | Software only; fits the one-port-owner rule; matches #121 option A |
| b. CSB1 local inputs | Position switches wired to the CSB1's own I/O | Yes | Only for turnouts close to the CSB1; does not reach 100 ft |
| c. LCC or CBUS adapter on the CSB1 | Nodes send events on the bus; EX-RAIL `ONLCC` or `ONACON` handlers set the "lined" state | Yes | DCC-EX code supports it (`EXRAIL2Parser.cpp:61-130` at v5.6.6); adapter hardware, its firmware and the CSB1's spare serial port not verified |

Ron's leaning: build the positive-confirmation rule first with route a (no new hardware), keep route c
as the upgrade so EX-RAIL keeps working with the Pi offline. The replacement CSB1's firmware version
is unknown (H3) and must be checked before any of this.

## What would settle these

1. Q-033 and Q-044 answers (owner).
2. A short research task, about 100k to 150k tokens: whether a DCC-EX LCC or CBUS adapter exists in a
   form that fits the CSB1, Arduino libraries for LCC or CBUS nodes, isolated CAN boards for a gateway,
   and the CSB1's spare serial port. Not started; needs the owner's go.
