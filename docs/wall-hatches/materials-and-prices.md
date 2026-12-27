# Wall hatches: material list and prices (2026-12-25)

For the host's request on PR #290 (comment of 2026-12-25 21:54 UTC). It goes with `docs/wall-hatches.md`, revision 9.
Nothing here was bought, ordered or quoted: every price is from a public shop page read on 2026-12-25. Prices
exclude tax (no page says tax is included) and, unless a row says otherwise, shipping. "Not known yet" means no
price was found or the part is not chosen; no price below is an estimate (D-813).

**Candidate** means a type that meets the rating in the design but that nobody has chosen. Its price is that
type's shop price, not a decision to buy it. Parts that wait on riley316 (drive, clutch, spring, damper, magnet,
panel, frame, guides) carry their rating only, with no stand-in price.

> **Update, 2026-12-27:** riley316's answers on PR #290 change the drive rows of section 2.3 (belt drive both ways,
> no spring, magnet only if needed, one Rev H each). No new price was added: none of these parts has a model
> named. Hatch 2 is unchanged (D-819). The priced lines and sums below do not change.

## 1. Corrections to the parts list in the comment

| Comment's line | What the design (revision 9 and Ron's 4.2) says |
|---|---|
| Framed wall opening | Yes: steel track as head and sill, plus a backing band from 2100 to 2500 mm above the floor (note section 3). D-542 keeps backing out of the fit-out, so the owners decide it. |
| Frame, sliding panel, guide, spring, damper, seal, holding magnet | Add a hard stop at CLOSED and a pocket guard (brush) where the panel draws back. The damper acts on opening only. The seal is a brush strip each side of the panel. |
| Motor or drive with slip clutch | The motor only pulls the panel shut; the spring opens it. The clutch is 20 N at the closing edge (this note's proposal), not 25 N. The motor also needs a motor board (Rev H, J2 feed, J3 motor) and a hardware close timer. |
| Whatever stops the panel at a hand, on both faces | Two safety light curtains per hatch (one on each wall face), each with its controller, plus a contact edge on the fixed jamb. |
| Switches that prove the hatch open | OPEN-A (2 contacts), OPEN-B (2) and CLOSED (1): 5 switches per hatch (Ron's 3.5). |
| Cable sleeves | Three per hatch: T (track, 1 in), L (12 V, 24 V, stops and alarm, 1-1/4 in), D (data, 1 in). |
| Not on the list | Per hatch: hatch node (Arduino Mega with two G2R-2 relays), safety relay SR, stop button ES3 or ES4, RESET, OPEN button, lamp "you may close", 24 V supply, optos, zeners, two 38 kHz beams, wiring. Shared: K4a and K4b with sockets, one 12 V supply for both hatch nodes. |

## 2. Per hatch (the same for hatch 1 and hatch 2)

Every priced line below is the same at both hatches. The parts that differ in size between the hatches are the
panel, frame and guides (hatch 1 about 465 mm of wall, hatch 2 about 715 mm), and these are not priced.

### 2.1 Priced, in Canadian dollars

| Part | Qty | Type (state) | Unit price | Line | Source |
|---|---|---|---|---|---|
| Hatch node | 1 | Arduino Mega 2560 Rev3, A000067 (proposed, Ron's table) | 75.11 | 75.11 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/arduino/A000067/2639006) |
| K-KA, K-MAG | 2 | Omron G2R-2 DC5 (proposed, the hut's type) | 10.90 | 21.80 | [Digi-Key CA](https://www.digikey.ca/en/products/result?keywords=G2R-2-DC5); only 7 in stock, 26-week lead time |
| Safety relay SR | 1 | Omron G9SA-501 AC/DC24, 5 NO (candidate) | 659.20 | 659.20 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/omron-automation-and-safety/G9SA-501-AC-DC24/4215508) |
| Stop button ES3 or ES4, latching, 2 NC | 1 set | Schneider XB5AS8442 (1 NC) + ZBE102 (second NC) + XALK01H7 box (candidate) | 137.74 + 19.34 + 41.75 | 198.83 | Digi-Key CA: [XB5AS8442](https://www.digikey.ca/en/products/detail/schneider-electric/XB5AS8442/17179244), [ZBE102](https://www.digikey.ca/en/products/detail/schneider-electric/ZBE102/16614613), [XALK01H7](https://www.digikey.ca/en/products/result?keywords=XALK01) |
| RESET, 1 NO | 1 | Schneider XB5AA31 (candidate) | 42.60 | 42.60 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/schneider-electric/XB5AA31/16614531) |
| OPEN, 1 NC | 1 | Schneider XB5AA42 (candidate) | 42.60 | 42.60 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/schneider-electric/XB5AA42/16614163) |
| 24 V supply, floating, 3 A for the motor | 1 | Mean Well GST90A24-P1M, 24 V 90 W (candidate) | 46.36 | 46.36 | [Digi-Key CA](https://www.digikey.ca/en/products/result?keywords=GST90A24-P1M) |
| Switches OPEN-A, OPEN-B, CLOSED | 5 | Omron D2F-01L, gold contacts, 0.1 A (candidate, low-current type for board inputs) | 1.788 (price at 10) | 8.94 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/aratas-formerly-omron-components/D2F-01L/83264) |
| 38 kHz beams (Ron's "hut type") | 2 | Vishay TSOP38238 receiver + TSAL6200 LED (candidate; the hut's own parts not checked) | 1.35 + 0.80 | 4.30 | Digi-Key CA: [TSOP38238](https://www.digikey.ca/en/products/detail/vishay-semiconductor-opto-division/TSOP38238/1681362), [TSAL6200](https://www.digikey.ca/en/products/detail/vishay-semiconductor-opto-division/TSAL6200/1681339) |
| Optos: "magnet fed" 1, stop poles 3 | 4 | onsemi FOD817D300 (candidate) | 0.83 | 3.32 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/everlight-electronics-co-ltd/EL817/2693260) (shown on the EL817 page; EL817 out of stock) |
| Zener 15 V for the stop optos | 2 | onsemi 1N4744A (candidate) | 0.42 | 0.84 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/onsemi/1N4744A/977267) |
| **Sum of these lines, one hatch** | | | | **1,103.90** | Excludes every "not known yet" line below |

### 2.2 Priced, in US dollars (AutomationDirect shows US dollars only; not converted)

| Part | Qty | Type (state) | Unit price | Line | Source |
|---|---|---|---|---|---|
| Safety light curtain, Type 4, 14 mm (finger), emitter and receiver | 2 pairs | Contrinex YBB-14K4-0250-G012, 266 mm protective height (candidate) | 617.00 per pair | 1,234.00 | [AutomationDirect](https://www.automationdirect.com/pn/YBB-14K4-0150-G012) (the 0250 price is shown there as the next size) |
| Curtain cables, M12 5-pole, 3 m | 4 | Murrelektronik 7000-12241-2150300 | 14.50 | 58.00 | [AutomationDirect](https://www.automationdirect.com/pn/7000-12241-2150300); backordered to 2027-01-05 |
| Curtain controller | 2 | Dold LG5925-48-900-61 (the curtain maker's recommended relay) | 176.00 | 352.00 | [AutomationDirect](https://www.automationdirect.com/pn/LG5925-48-900-61) |
| **Sum of these lines, one hatch** | | | | **1,644.00 USD** | |

The smaller kit, YBB-14K4-0150-G012, is 500.00 USD a pair, but its protective height (137 mm) is shorter than
the 143 mm clear opening, so it is not the candidate. Whether the 266 mm curtain fits at hatch 1, where the beam
haunch is 191 mm above the rail, is not checked (it depends on how the curtain is mounted). A cheaper curtain at
these sizes was not found. In Canadian dollars, Omron F3SG-4SRA0160-14 is 1,791.04 (Digi-Key CA; the page does
not say whether that is one unit or a pair).

### 2.3 Not known yet, one hatch

| Part | Rating from the design | Why no price |
|---|---|---|
| Door, frame, guides, hard stop | Type B: panel about 4 mm (A), lapping 20 mm at the sides and 10 mm above and below, guides 40 mm deep. Type A (riley316, 2026-12-27): door rising into the wall, slots for the rails in its lower edge, foam strip landing on the sill. Which type at each location is set after the site is measured | riley316's area; not chosen |
| Drive: motor and belt | riley316's proposal (PR #290, 2026-12-27): NEMA 17 driving the door both ways through a smooth belt with a hand-set tensioner; no cord or lead screw | riley316's; no model named |
| Force limit | Belt slip at 20 N in either direction (riley316's starting value, set and checked on the bench), in place of a separate slip clutch; a fixed, locked tensioner is asked about (note 2A.4) | riley316's; no part named |
| Opening spring | None in riley316's proposal; revision 9 and Ron's design keep one (10 N, A). Open for the owners (note 2A.4, D-540) | Not known yet; not chosen |
| Damper | Not needed if the motor drives the door open (no spring); revision 9 had a one-way opening damper | Not known yet |
| Holding magnet | Only if the door must be held shut with the driver off (riley316); 24 V, 0.25 A or less (Ron); about 13 N or less if a 20 N push must open it while fed (note 2A.4) | riley316's; not chosen |
| Motor board | One Rev H per stepper (riley316); 10 boards on order (riley316, PR #290) | What was paid is not known here |
| Motor card (stop and permission relays) and close timer | Ron's machine card; timer 6.6 s (hatch 1), 10.4 s (hatch 2) | Not designed for the hatch yet |
| Contact edge on the fixed jamb, with controller | Short pressure-sensitive edge, about 150 to 200 mm, safety output that opens the motor feed | No shop price found: short edges (Mayser, Tapeswitch) are sold by quote; the Digi-Key edges are 0.6 m or longer |
| Lamp "you may close" | Node's 5 V through 220 ohm, 15 mA (Ron's W65) | The 22 mm lamp found is 12 V; no 5 V one found |
| Boxes for RESET, OPEN and lamp | | Where they mount is not decided |
| Wiring W30 to W36, W65, terminals, ferrules | Lengths in Ron's 4.3 | No cable product chosen |
| Labour, and fixing the frame | | Not known yet |

## 3. Shared by both hatches

### 3.1 Electrical, in Canadian dollars

| Part | Qty | Type (state) | Unit price | Line | Source |
|---|---|---|---|---|---|
| 12 V supply for both hatch nodes | 1 | Mean Well GST40A12-P1J (type decided, D-633) | 26.94 | 26.94 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/mean-well-usa-inc/GST40A12-P1J/7703704) |
| K4a, K4b | 2 | Omron G7SA-3A3B DC24 (proposed, Ron's table) | 60.00 | 120.00 | [Proax](https://proax.ca/en/product/132233/omrg7sa3a3bdc24); no shipping or tax terms on the page. Digi-Key CA: 91.77, obsolete, 2 in stock |
| Sockets for K4a, K4b | 2 | Omron P7SA-14F (proposed) | 86.08 | 172.16 | [Digi-Key CA](https://www.digikey.ca/en/products/detail/omron-automation-and-safety/P7SA-14F/416341) |
| **Sum** | | | | **319.10** | |

### 3.2 Wall openings, sleeves and seals, in Canadian dollars (Home Depot Canada)

Quantities are for both openings together; whole lengths are sold, so most of each length is left over.

| Part | Qty | Type (state) | Unit price | Line | Source |
|---|---|---|---|---|---|
| Head, sill and side pieces | 1 | Bailey 3-5/8 in x 10 ft steel track, 362T125-18 (gauge not stated on the page; the "-18" suffix suggests 25 gauge) | 8.53 | 8.53 | [homedepot.ca/product/1000497093](https://www.homedepot.ca/product/1000497093) |
| Framing screws | 1 box of 100 | Paulin #8-15 x 3/4 in pan head self-drilling, 232-534 | 18.78 | 18.78 | [homedepot.ca/product/1000140573](https://www.homedepot.ca/product/1000140573) |
| Corner bead round both faces of both openings (about 3.2 m) | 2 | CGC Beadex paper-faced metal corner bead, 8 ft, 680051 | 6.29 | 12.58 | [homedepot.ca/product/1000168283](https://www.homedepot.ca/product/1000168283) |
| Joint compound | 1 | CGC Sheetrock Dust Control, 2 L, 380521 | 23.67 | 23.67 | [homedepot.ca/product/1000668441](https://www.homedepot.ca/product/1000668441) |
| Sleeves T and D (four of about 150 mm) | 1 | Carlon 1 in x 10 ft Schedule 40 PVC conduit, 49008CC-010 | 14.87 | 14.87 | [homedepot.ca/product/1000101185](https://www.homedepot.ca/product/1000101185) |
| Sleeves L (two of about 150 mm) | 1 | Carlon 1-1/4 in x 10 ft Schedule 40 PVC conduit, 49009CC-010 | 21.45 | 21.45 | [homedepot.ca/product/1000101181](https://www.homedepot.ca/product/1000101181) |
| Bushings, both ends of each sleeve: 1 in, 8 | 2 bags of 4 | Iberville 2708-RP4 | 4.41 | 8.82 | [homedepot.ca/product/1000138476](https://www.homedepot.ca/product/1000138476) |
| Bushings, 1-1/4 in, 4 | 2 bags of 2 | Iberville 2710-RP2 | 3.45 | 6.90 | [homedepot.ca/product/1000138497](https://www.homedepot.ca/product/1000138497) |
| Brush seals and pocket guards (about 3.9 m) | 1 roll, 17 ft (5.2 m) | M-D WS31163 pile weatherstrip, about 5.6 mm pile, peel and stick (candidate; pile height not checked against the panel gap) | 16.97 | 16.97 | [homedepot.ca/product/1001120748](https://www.homedepot.ca/product/m-d-building-products-17-ft-storm-door-and-window-replacement-weather-stripping-grey/1001120748) |
| **Sum** | | | | **132.57** | |

Home Depot Canada lets the store pick itself (Vancouver Cambie); prices may vary by store and between online and
in-store. The track page showed delivery to V5Z at 50.00 or pickup at nearby stores; the weatherstrip page showed
free delivery. The backing band (D-542) and any drywall patching are not known yet: not designed.

## 4. Sums and shipping

| | Canadian dollars | US dollars |
|---|---|---|
| Hatch 1, priced lines | 1,103.90 | 1,644.00 |
| Hatch 2, priced lines | 1,103.90 | 1,644.00 |
| Shared, priced lines | 451.67 | 0 |
| **Both hatches, priced lines only** | **2,659.47** | **3,288.00** |

These sums are **not the cost of the hatches**. They add only the lines with a shop price, mostly candidates, and
leave out everything in 2.3 (the whole mechanism, the contact edges, the motor boards and cards, wiring and
labour). The two currencies are not added together. No tax is included.

Shipping: Digi-Key Canada's delivery page says delivery is free to Canada on orders of 100 CAD or more, otherwise
15 CAD ([page](https://www.digikey.ca/en/help-support/delivery-information/delivery-time-and-cost)). Proax and
AutomationDirect shipping, and any duty on the AutomationDirect parts, are not known yet.

## 5. What the prices show

- **The light curtains are the largest priced part:** 1,644 USD a hatch, against 1,104 CAD for all the rest of
  the priced electrical parts. Ron may want to weigh them against another way of meeting W1 and W4 before
  anything is chosen; the design does not change here.
- **The safety relay candidate is the next largest** (659 CAD each). Ron's SR is not chosen. The G9SA-501
  datasheet (Omron CSM_G9SA_DS_E_11_15) shows manual reset with a feedback loop and detection of shorts between
  channels; whether its reset acts only on a press and release (Ron's "monitored manual reset") is not stated
  there: UNVERIFIED.
- **Stock:** G2R-2 DC5 has 7 at Digi-Key CA (4 needed), G7SA-3A3B is obsolete at Digi-Key CA, and the curtain
  cable is backordered.

## Sources read, 2026-12-25

Digi-Key Canada (pages say "All prices are in CAD"), Proax, AutomationDirect (USD), Home Depot Canada (Vancouver
Cambie store). Not used: Mouser Canada (timed out), the Arduino store (HTTP 429), RONA (HTTP 403).
