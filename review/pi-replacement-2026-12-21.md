# Pi replacement

Read 2026-12-20. Research only; nothing is bought, powered or connected (D-215).

## Answer

1. The Pi 5 16GB board and the 27 W supply are listed at CanaKit and the AI HAT+ 26 TOPS is in stock. CanaKit's pages showed USD only in this read; no CAD price was displayed, so the CAD figures below are not established except where a Canadian retailer is named.
2. Whether the AI HAT+ fits over the Pi 5 Active Cooler, and whether the old kit's Turbine Black case closes with the HAT, is not established by any source read.
3. The old Pi's parts are reused only if each passes the H6 checks in section 3. A part that fails any check is replaced.
4. Nothing on `main` or on the coordination branch uses an AI accelerator. The HAT would do nothing for KITT today.
5. D-267 (USB only, nothing on the Pi's header) conflicts with the HAT as built. That is an owner question (section 4).
6. Advice: buy the Pi without the HAT for now (section 6).

## 1. Prices, stock and kit contents

Source for all CanaKit rows: the CanaKit pages named, read 2026-12-20. Each showed the currency selector set to USD. The selector lists Canada, but no CAD price appeared on the product pages.

| Item | Price as displayed | Stock | Source |
|---|---|---|---|
| Raspberry Pi 5 16GB, board only, SKU PI5-16GB | $385.00 USD | "In Stock" | https://www.canakit.com/raspberry-pi-5-16gb.html (2026-12-20) |
| Raspberry Pi AI HAT+ 26 TOPS (RSP-AI-26T), unit only | $110.00 USD | "In Stock" | https://www.canakit.com/raspberry-pi-ai-hat-26.html (2026-12-20) |
| Same HAT at a Canadian retailer, for a CAD reference | $159.45 CAD | In stock | https://www.pishop.ca/product/raspberry-pi-ai-hat-26-tops/ (2026-12-20) |
| Official Raspberry Pi 5 27 W USB-C supply, black DCAR-RSP-PI-PD-BLK or white DCAR-RSP-PI-PD-WHT | $12.95 USD | Not stated on the page | https://www.canakit.com/official-raspberry-pi-5-power-supply-27w-usb-c.html (2026-12-20) |
| USB isolator, Adafruit 2107 (ADuM3160), per D-327 one per USB link | $34.95 USD at Adafruit; $50.92 CAD at DigiKey Canada, 0 in stock when read by Ron | Not re-read | `system-review.md`, protection study item 3 (Ron's earlier read) |

Other items from the page reads: the board page also lists a Starter Kit (Turbine Black, 128GB card, fan and Mega Heat Sink) at $479.95 USD. The HAT page lists the HAT with an Extended Turbine Case, fan and heat sink at $139.95 USD. These are listed for reference only; the owner asked for the board plus the HAT.

Isolators: the Pi has two USB links under D-327 (CSB1 to Pi, Pi to Mega), so two isolators are needed. Ron's protection study puts two at about $102 CAD (two at $50.92 CAD at DigiKey Canada, listing was out of stock). D-327 states the parts of option A cost about $130 to $160 CAD before tax, as listings, not quotes.

### What PI5-16GB-PC512-C4-BLK contained

Source: https://www.canakit.com/canakit-raspberry-pi-5-desktop-pc-with-ssd.html (2026-12-20). The SKU is the CanaKit Raspberry Pi 5 16GB Desktop PC with a 512 GB SSD, assembled, listed at $569.95 USD (a search result gave the same price). Contents per the page:

1. Raspberry Pi 5, 16GB.
2. 512 GB official Raspberry Pi SSD with 64-bit Raspberry Pi OS.
3. Raspberry Pi M.2 HAT+ (this uses the Pi 5's PCIe connector).
4. CanaKit Turbine Black case.
5. Raspberry Pi Active Cooler (the heat sink with a fan, a single part).
6. USB-C PD power supply (the page does not name it as the official 27 W supply).
7. Two micro HDMI to HDMI cables.

The page is inconsistent on RAM: the feature list says 8GB or 16GB and the "Includes" list names 8GB. The SKU says 16GB. Stock for this SKU is not stated.

The "heat sink and fan" the owner means is therefore the Active Cooler. The case is the Turbine Black. The old kit also had an M.2 HAT+ and SSD, which are not part of the owner's request.

### Totals (before shipping, duty and tax; currencies not mixed)

| | CanaKit items as displayed (USD) | Isolators (CAD, listing) |
|---|---|---|
| Without HAT: Pi 5 16GB ($385.00) + 27 W supply ($12.95) | $397.95 USD | about $102 CAD |
| With HAT: add the HAT ($110.00) | $507.95 USD | about $102 CAD |

The CAD equivalent of the USD figures is not established. CanaKit's cart in Canadian currency would give it; the owner can read it there before ordering.

## 2. Fit: AI HAT+ over the Active Cooler, and the case

Known:

1. Raspberry Pi's AI HAT+ documentation (https://www.raspberrypi.com/documentation/accessories/ai-hat-plus.html, 2026-12-20) says to mount an Active Cooler on the Pi 5, then fit four spacers and the HAT, a stacking header on the GPIO pins, and a ribbon cable from the Pi's PCIe connector to the HAT. The assembly order places the cooler first. The page gives no spacer height and no clearance figure over the cooler. The text I read refers to the AI HAT+ 2 in places, so it may not apply word for word to the 26 TOPS HAT+.
2. CanaKit sells the HAT with an "Extended Turbine Case" at $29.95 USD more than the HAT alone. This suggests the standard Turbine case may not suit the HAT, but CanaKit does not say so. This is an inference, not a stated fact.
3. The old kit's case already enclosed an M.2 HAT+ on the same PCIe connector. Whether the AI HAT+ is the same height is not established.

Not known:

1. Whether the HAT clears the Active Cooler fan in a standard stack. No source states it.
2. Whether the Turbine Black case closes with the HAT fitted. No source states it.
3. Whether the case is intact after the fault.

A measurement of the salvaged case against the HAT's published dimensions, or a message to CanaKit support, would settle it.

## 3. H6 for the salvaged parts

D-215: power returns only after the H6 checks of everything connected during the fault pass and are recorded. The old Pi was in the fault path (D-206: the Pi was connected to the CSB1, to the power bar and to the Mega). The cooler, fan and case sat on that Pi. Each check is made with nothing connected to the layout, the supply, or any Pi. The new Pi is not used to test them.

Cooler and fan (the Active Cooler):

1. Visual: no scorching, discoloration, melted plastic, cracked heat sink or bent fins. Look at the fan housing, blades, the cable and the connector, and the push pins.
2. Burn marks: soot, brown or black marks, or a burnt smell at the fan connector or the cable. Any one fails the part.
3. Continuity: the fan's wires show no break, and no short between its two or three conductors (resistance meter, unpowered).
4. Insulation: no conduction between the heat sink and the fan's conductors, and none between the heat sink and the fan housing pins, on a meter set to its highest range. An insulation tester only if the owner's test procedure calls for one.
5. Fan from a bench supply: only after checks 1 to 4 pass. Use a current-limited bench supply at the fan's rated voltage, current limit set low, and watch it for several minutes. It must start, spin freely without noise, and draw a stable current. Never power it from the new Pi before H6 passes and is recorded.

Case (Turbine Black):

1. Visual: no burn marks, melting, warping, cracking or soot. Check the vents and the places near the ports where a spark could have reached.
2. Fit: the case closes without force and the screws or clips hold.
3. If the case has metal parts or a metal panel: no continuity between them and any other conductor, and no burn marks on or near them.

Rule: a part that fails any check is replaced, not reused. A part that is doubtful is treated as failed. The result of each check, the date and who made it are recorded in the H6 record before any part goes on the new Pi.

## 4. Question for the owner: D-267 and the HAT

D-267 (confirmed by the owner, 2026-12-20): nothing is wired to the Pi's GPIO header, and the Pi connects to other boards only through its USB ports. The AI HAT+ is a board. It is mounted on the Pi's GPIO header by a stacking header and connects to the Pi's PCIe connector. It has no layout wiring on it, but it does sit on the header pins.

Question: was "usb only" meant to cover a mounted add-on board, or only layout wiring?

Options:

1. HAT allowed. The ruling covers wires to layout devices only; the HAT sits on the header and the PCIe connector with nothing connected to it from the layout.
2. No HAT. The ruling covers any board on the header, so the Pi is bought and used without the HAT.
3. An AI accelerator on USB instead, if one is wanted later. No product has been checked for this; it would need its own research.

This is not decided here. It needs the owner's answer, and a record in `decisions.md`.

## 5. What the AI HAT would do for KITT

Checked 2026-12-20:

1. `git grep` for hailo, ai hat and npu on `origin/main` found no use of an AI accelerator (matches were the word "input" only).
2. The same terms in `decisions.md` and `questions.md` on the coordination branch returned nothing about an accelerator.
3. D-267 says nothing on `main` uses the header today.

Nothing on `main` or on the coordination branch uses the HAT. It would add a PCIe board, 26 TOPS of inference capacity, extra heat and a taller stack, with no software to use it. The Pi's present roles (services, MQTT, display) need none of it.

If the owner has a use in mind (for example camera-based train detection), that is a new design item. It would need a requirement, a Q number and a software plan first.

Related open item: Q-047 (is the replacement a Raspberry Pi 5) was answered "Not chosen yet" on 2026-12-19. The owner's request names the Pi 5 16GB, which may settle it; Ron records that on the owner's yes.

## 6. Purchase decision

Purchase decision: buy the Raspberry Pi 5 16GB board and the official 27 W supply now, without the AI HAT+? Isolators (two) are a separate line under D-327.

Advice: yes to the Pi and the supply, no to the HAT for now.

Reasons:

1. Nothing in KITT uses an accelerator, so the HAT adds $110.00 USD (CanaKit) with no function.
2. D-267 is unresolved for a board on the header (section 4).
3. The HAT's fit over the Active Cooler and inside the salvaged case is not established (section 2), and the salvaged parts have not passed H6 (section 3).
4. The HAT can be bought later; the Pi's PCIe connector and header stay free.
5. The CanaKit CAD price was not shown; the owner should see the CAD cart total before paying.

Buying needs the owner's yes. Nothing is bought, powered or connected until then and until D-215 is met.

## Prices in CAD (added by Bassam, 2026-12-21)

CanaKit shows USD only. Converted at 1.4426 CAD per USD (Bank of Canada, 2026-12-18, the rate used in the CSB1 note). Prices re-read on CanaKit 2026-12-21, USD, "In Stock":

- Pi 5 16GB board only: $385.00 USD = $555.40 CAD
- 27 W USB-C supply: $12.95 USD = $18.68 CAD
- Pi and supply: $397.95 USD = $574.08 CAD
- AI HAT+ 26 TOPS, unit only: $110.00 USD = $158.69 CAD
- AI HAT+ with Extended Turbine Case, fan and heat sink: $139.95 USD = $201.89 CAD. CanaKit sells this bundle for the HAT, which suggests the standard Turbine case does not close over the HAT; that remains unconfirmed.
- Pi, supply and HAT unit: $507.95 USD = $732.77 CAD

Shipping, duty and the card's conversion are not included; the CAD cart total is the figure to approve.
