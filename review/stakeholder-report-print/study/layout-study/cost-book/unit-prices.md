# KITT unit prices: what one piece costs

- Canadian dollars, before tax and shipping. Prices from receipts include tax. No labour.
- **KNOWN PRICE** = read or quoted in the project records. **ESTIMATE** = no record, a reasoned guess with a low and a high figure.
- "Paid" = what the expense record shows. An approval, or an order without a payment on record, does not count.
- US prices at 1.4347 CAD per USD, the newest rate in the records. No seller was looked up.
- Made by `build_unit_prices.py`. Machine-readable: `unit_prices.json`.

**Working file: prices of single parts only.** The complete price of a siding, a place, a phase or a layout is in `cost-book.md`. Its lengths and counts are newer than the ready-made sums below.

## One more turnout

| Part | Low | Middle | High |
|---|---|---|---|
| Turnout, large, live frog, code 100 | $39.99 | $46.99 | $54.95 |
| Turnout controller electronics, design of today | $202.00 | $229.78 | $274.66 |
| Turnout box, printed | $6.40 | $9.00 | $13.00 |
| Servo, two position switches, link | $8.43 | $11.05 | $13.05 |
| Turnout signals | $5.80 | $9.60 | $17.20 |
| Power and data to one box | $37.67 | $65.57 | $130.97 |
| **Together** | **$300.29** | **$371.99** | **$503.83** |

- First 8 turnouts: servo and switches are in hand, so $364. Six turnouts are also bought; four of them lie on the test table.
- A turnout laid now for a later phase, without controller: $40 to $57.

### The controller electronics, part by part

| Part | Number | Low | Middle | High | Class |
|---|---|---|---|---|---|
| Controller board, Mega 2560 type (KS0002) | 1 | $35.63 | $35.63 | $35.63 | known |
| Sensor shield (KS0006) | 1 | $12.12 | $12.12 | $12.12 | known |
| Network controller chip, crystal, two capacitors | 1 | $5.64 | $5.64 | $5.64 | known |
| Isolated network driver chip | 1 | $9.84 | $9.84 | $9.84 | known |
| Isolated 5 V converter for the network | 1 | $7.35 | $7.35 | $7.35 | known |
| Adapter boards for the two small chips | 1 | $2.00 | $3.00 | $5.00 | estimate |
| Network socket on a small board | 2 | $4.00 | $5.00 | $8.00 | estimate |
| Circuit board, chip sockets, pins, spacers | 1 | $10.00 | $12.00 | $18.00 | estimate |
| Keep-alive timer and small parts | 1 | $4.00 | $6.00 | $8.00 | estimate |
| Voltage monitor chip with capacitors | 1 | $1.50 | $2.20 | $3.00 | estimate |
| Small resistors, about 40 | 1 | $2.00 | $4.00 | $8.00 | estimate |
| Capacitors, about 11 | 1 | $1.00 | $2.00 | $3.00 | estimate |
| Diode against reversed 12 V | 1 | $0.50 | $0.90 | $1.50 | estimate |
| 12 V fuse, 2 A, with its place in a holder | 1 | $2.00 | $3.00 | $5.00 | estimate |
| 5 V regulator, 1.5 A (OKI-78SR) | 3 | $25.56 | $25.56 | $25.56 | known |
| Frog relay, 16 A (G2R-1-E) | 2 | $20.24 | $20.24 | $22.72 | known |
| Keep-alive or servo relay, two poles (G2R-2) | 2 | $21.80 | $21.80 | $21.80 | known |
| Small transistor (2N7000) | 4 | $3.48 | $3.48 | $3.48 | known |
| Transistor for a relay coil | 4 | $4.80 | $8.00 | $12.00 | estimate |
| Light driver, 8 channels (TBD62083APG) | 2 | $6.14 | $8.82 | $8.82 | known |
| Track signal input in the box: opto, diode, resistor, capacitor | 2 | $3.00 | $4.40 | $7.00 | estimate |
| Track signal feed: two flameproof resistors, small fuse, holder | 2 | $5.00 | $7.60 | $11.00 | estimate |
| Small diodes | 1 | $1.00 | $1.50 | $2.00 | estimate |
| Resettable fuse | 6 | $3.00 | $4.80 | $7.20 | estimate |
| Light beam sender | 3 | $2.40 | $2.40 | $2.40 | known |
| Light beam receiver, 38 kHz | 3 | $3.00 | $4.50 | $6.60 | estimate |
| Plugs, sockets and contacts, about 16 | 1 | $5.00 | $8.00 | $14.00 | estimate |
| **Controller electronics** | | **$202.00** | **$229.78** | **$274.66** | 66 % known |

### The old controller price, taken apart

| Step | Amount |
|---|---|
| The order: five sets | $755.56 |
| The order: parts needed once | $166.78 |
| The order, together | $922.34 |
| One set: $755.56 / 5 | $151.11 |
| + Network controller chip, crystal, capacitors | $5.64 |
| + Light beam receivers and keep-alive parts, held back in the order | $9.00 |
| + Two more 5 V regulators and the keep-alive relay (later change) | $27.94 |
| **One more set, by the records** | **$193.69** |
| Used before | $265.58 |

- My figure for the design of today is $230, because it adds the second two-pole relay ($10.90) and small parts that no list priced.
- Parts needed once: network adapter, breakout, end plugs, USB isolator (already bought). The 12 V supply is needed again for each two boxes.

## Faults found in the old prices

| # | Was | What | Effect |
|---|---|---|---|
| 1 | too high | Controller order divided by four instead of five, with parts needed once | $265.58 against $193.69 per turnout: $72 per turnout, $144 per siding |
| 2 | too high | Lights and 12 V supply counted twice: in the controller and in the allowance of $60 to $120 per box | The box itself is about $9 of filament. The supply and cords cost $16 to $21 per turnout, the masts and lights about $10 |
| 3 | too high | A siding was charged a full shelf at $7 to $12 per metre | A track beside another track only needs a wider shelf, about $3 to $7 per metre |
| 4 | too high | Servos and position switches for 8 turnouts are paid for, but were still in the price to buy | about $8 per turnout for the first 8 |
| 5 | too high | The USB isolator of the controller order ($51.00) is among the four isolators already bought | $51 once |
| 6 | too high | Two separate reversing units ($40 to $80 each) and a third command station ($164 to $189) are in the report or its reconstruction | The turning design needs no reversing unit in Phases 1 and 2, and one motor shield ($57.70) in Phase 3. A motor shield is already paid for; its type must be read |
| 7 | too low | The servo relay is on no price: the later change added one two-pole relay, the design has two | $10.90 per turnout |
| 8 | too low | Parts of the box that no order list prices: track signal inputs, resettable fuses, plugs, coil transistors, reverse-polarity diode, small capacitors | about $24 to $59 per turnout, middle about $38 |
| 9 | too low | The 12 V pair and the track signal pair from the cupboard to every box: only the cable beside the siding itself was priced | about $19 to $90 per turnout, middle about $41 |
| 10 | too low | Shelving at $7 to $12 per metre pays for little more than the painted board | With the steel rails and hung supports of the supports draft: $155 to $328 per metre. It hits every layout, because the main track needs it, not the sidings |
| 11 | too low | A lift place in the report is only its mechanical parts and light beams ($240 to $300) | With controls, locks, brake, stop, arms, guard and trays: $1,980 to $5,020. Most of the difference is estimate |
| 12 | too low | A second wall lift needs a cart and a motor. The first one uses those in hand | $31 to $79 for each further unloading place |
| 13 | too low | PASS-01 at $1,900 to $2,700 | With the exact VIA models that were asked for, at prices in the record: $2,365 to $3,380, with a second-hand locomotive. So the low end is too low |

## Ready-made sums (working figures, replaced by cost-book.md)

- Do not quote a complete siding, place or hatch from here: typical lengths and older counts.
- Each sum lists its parts in `unit_prices.json`. Do not add a sum and its own parts.
- "Known" = share of the middle figure that has a price in the records.

| What | Counted per | Low | Middle | High | Known |
|---|---|---|---|---|---|
| 12 V supply for two boxes, ready to connect | per 2 turnout boxes | $32.94 | $35.94 | $41.94 | 75 % |
| Controller with network connection, bare | one of any box | $95.58 | $105.68 | $125.08 | 67 % |
| Turnout controller electronics, design of today | one more turnout | $202.00 | $229.78 | $274.66 | 66 % |
| Servo, two position switches, link | one more turnout | $8.43 | $11.05 | $13.05 | 73 % |
| Turnout signals | one more turnout | $5.80 | $9.60 | $17.20 | 0 % |
| Power and data to one box | one more turnout | $37.67 | $65.57 | $130.97 | 21 % |
| ONE MORE TURNOUT, complete | one more turnout | $300.29 | $371.99 | $503.83 | 60 % |
| The same with servo and switches in hand (first 8 turnouts) | one more turnout | $293.36 | $363.94 | $495.78 | 59 % |
| Turnout laid now for a later phase, without controller | turnout | $40.49 | $47.99 | $56.95 | 98 % |
| One more block | one more block | $45.60 | $59.50 | $84.60 | 55 % |
| Second track beside the first, on a wider shelf | metre of siding | $19.11 | $25.96 | $34.03 | 46 % |
| Shelf with steel rails and hung supports, as in the supports draft | metre of shelf | $154.80 | $225.25 | $327.90 | 0 % |
| Shelf on wall brackets, cheaper alternative | metre of shelf | $30.00 | $45.00 | $64.00 | 0 % |
| Main track without shelf | metre of main track | $17.41 | $23.16 | $30.63 | 52 % |
| Siding of 2.1 m (7 ft), complete | one siding | $686.31 | $858.00 | $1,163.72 | 58 % |
| Siding of 8.2 m (27 ft), complete | one siding | $802.88 | $1,016.35 | $1,371.31 | 56 % |
| Data network, once per layout | layout | $86.98 | $91.98 | $103.45 | 86 % |
| Main computer set | layout | $705.39 | $766.39 | $855.39 | 77 % |
| Control cupboard with 120 V protection | layout | $310.97 | $550.47 | $968.92 | 20 % |
| Machine control board, ready to use | machine | $52.69 | $60.69 | $79.53 | 64 % |
| Machine card with its locks and safety relay | machine | $168.12 | $282.52 | $474.32 | 3 % |
| Controls of one machine: board, card, 24 V supply | machine | $278.81 | $432.41 | $692.45 | 11 % |
| Lift place controller: cuts the rails, reads tag and beams | lift place | $283.40 | $355.60 | $474.60 | 43 % |
| Two barrier arms at a lift place | lift place | $59.80 | $78.04 | $104.04 | 56 % |
| Station stop at a lift place | lift place | $24.40 | $47.20 | $101.80 | 0 % |
| Unloader, machine only | unloading place | $113.67 | $144.50 | $178.46 | 63 % |
| Wall lift, machine only, the first one | unloading place | $254.12 | $325.00 | $455.49 | 64 % |
| Wall lift, machine only, each further one | unloading place | $279.12 | $361.00 | $510.49 | 58 % |
| UNLOADING PLACE, complete | unloading place | $1,981.42 | $3,090.37 | $5,018.40 | 20 % |
| Loading lift, machine only | loading place | $346.34 | $568.45 | $904.45 | 8 % |
| Fridge, machine only | loading place | $311.22 | $558.65 | $927.65 | 5 % |
| LOADING PLACE, complete | loading place | $1,838.99 | $2,966.47 | $4,809.75 | 13 % |
| MOTORIZED WALL HATCH, complete | hatch | $1,373.71 | $2,683.08 | $4,547.52 | 6 % |
| Master stop and track stop, once per layout | layout | $581.60 | $1,002.00 | $1,691.80 | 0 % |
| Tools and test aids still to buy | layout | $229.17 | $381.55 | $580.44 | 26 % |
| Tests before drilling | first phase | $445.00 | $880.00 | $1,520.00 | 0 % |
| PASS-01 from exact VIA models: 1 locomotive, 16 cars | train | $2,364.88 | $2,585.88 | $3,379.95 | 30 % |
| Lift place or hatch controller without supply, rail relays and feed side | one box | $166.82 | $188.42 | $226.92 | 64 % |

Notes on the sums:

- **Servo, two position switches, link:** Servos and switches for 8 turnouts are already bought.
- **Power and data to one box:** One 12 V pair and one track signal pair run from the cupboard to each box: 12, 17 and 25 m (39, 56 and 82 ft) in Phases 1, 2 and 3, from the quantity list. A supply serves two boxes, so half of it belongs to each turnout. A siding with two turnouts needs exactly one more supply.
- **Second track beside the first, on a wider shelf:** No second shelf and no second set of supports: the shelf only gets wider.
- **Shelf with steel rails and hung supports, as in the supports draft:** Phase 1 of the draft: 8 supports of type R and 3 of type H for about 14.5 m of loop. The corner braces are not added.
- **Data network, once per layout:** The isolator is one of the four already bought.
- **Main computer set:** Screen, drive and fan are in hand but not checked after the fault. If all three fail, add $188 to $435.
- **Lift place controller: cuts the rails, reads tag and beams:** The report's $94.66 for a box without a turnout has no relays, rail cut, supply or box.
- **Wall lift, machine only, each further one:** The first lift uses the cart in hand.
- **UNLOADING PLACE, complete:** Track, siding and detector are counted with the line.
- **Fridge, machine only:** $154.98 of controls and hardware is already paid. What it covers is not recorded, so it is not taken off here.
- **LOADING PLACE, complete:** Without a separate 120 V circuit for the fridge: $250 to $900 more.
- **MOTORIZED WALL HATCH, complete:** The motor supply and one box are included. The rail relays for both hatches are in the stop set.
- **PASS-01 from exact VIA models: 1 locomotive, 16 cars:** Not all car types are in stock at the shops in the record.
- **Lift place or hatch controller without supply, rail relays and feed side:** For the quantity list only. Supply, fuse, light beams, filament and six-pole relays have their own lines there.

## Prices under the names of the quantity list

- For multiplying with `quantities.json`. Cut so that nothing is counted twice there: filament, supplies, relays, switches and cables have lines of their own.
- Optional = for looks only. A delivery works without it.

| Key | Low | Middle | High | Class | Note |
|---|---|---|---|---|---|
| flex_track_m | $9.83 | $11.47 | $13.10 | known |  |
| turnout | $39.99 | $46.99 | $54.95 | known |  |
| rail_joiner_metal | $0.25 | $0.34 | $0.45 | estimate |  |
| rail_joiner_insulated | $0.50 | $0.75 | $1.25 | estimate |  |
| roadbed_m | $2.00 | $2.80 | $4.00 | estimate |  |
| track_fixing_m | $1.00 | $2.00 | $3.50 | estimate |  |
| feeder_pair | $0.50 | $1.00 | $1.60 | estimate |  |
| buffer_stop | $3.00 | $4.00 | $6.00 | estimate |  |
| programming_track | $3.00 | $8.00 | $15.00 | estimate |  |
| controller_set | $175.93 | $193.69 | $215.01 | $154.89 known, $38.80 estimate | Goes with hut_extra_set. The sum "controller" holds both, without servo, switches and lights. |
| hut_extra_set | $26.30 | $35.20 | $49.60 | $10.90 known, $24.30 estimate |  |
| hut_box | $0.50 | $1.00 | $2.00 | estimate | Filament is in filament_kg. |
| hut_clock | $25.11 | $25.11 | $25.11 | known | Optional. Only switches the street lamps. |
| street_lamp | $2.00 | $4.00 | $8.00 | estimate | Optional.  |
| rough_in_link | $0.50 | $1.00 | $2.00 | estimate |  |
| signal_mast | $0.80 | $1.50 | $2.50 | estimate |  |
| block_light | $0.80 | $1.50 | $2.50 | estimate | Lights are in the controller set, filament in filament_kg. |
| detector | $25.49 | $26.49 | $27.99 | $23.99 known, $2.50 estimate |  |
| reader | $9.61 | $10.21 | $11.31 | $8.81 known, $1.40 estimate |  |
| tag | $0.56 | $0.56 | $0.56 | known |  |
| command_station | $194.00 | $194.00 | $194.00 | known |  |
| output_board | $57.70 | $57.70 | $57.70 | known | A motor shield is already paid for. If it is this type, the price is zero. |
| reversing_unit | $40.00 | $60.00 | $80.00 | estimate |  |
| polarity_gap | $1.00 | $2.00 | $4.00 | estimate |  |
| section_soft_start | $2.00 | $5.00 | $10.00 | estimate |  |
| track_output_hardware | $25.00 | $45.00 | $80.00 | estimate |  |
| tap_supply_side | $2.50 | $3.80 | $5.50 | estimate |  |
| supply_12v | $32.94 | $35.94 | $41.94 | $26.95 known, $8.98 estimate |  |
| fuse_2a | $2.00 | $3.00 | $5.00 | estimate |  |
| supply_24v_machine | $49.00 | $71.00 | $105.00 | estimate |  |
| supply_24v_hatch | $39.00 | $58.00 | $90.00 | estimate |  |
| supply_24v_stop | $18.00 | $28.00 | $40.00 | estimate |  |
| fuse_24v | $3.00 | $5.00 | $8.00 | estimate |  |
| gfci | $26.99 | $36.49 | $45.98 | known |  |
| receptacle_circuit | $250.00 | $450.00 | $900.00 | estimate | Work by a contractor. |
| power_strip | $20.00 | $32.00 | $55.00 | estimate |  |
| usb_isolator | $56.37 | $58.37 | $63.84 | $54.37 known, $4.00 estimate |  |
| computer_set | $573.81 | $573.81 | $573.81 | known |  |
| computer_small_parts | $93.58 | $125.58 | $169.58 | $18.58 known, $107.00 estimate |  |
| storage_drive_cooler | $68.00 | $90.00 | $135.00 | estimate | In hand. Only if the old parts fail their check. |
| screen | $120.00 | $180.00 | $300.00 | estimate | In hand. Only if the old one fails its check. |
| hut0 | $20.00 | $35.00 | $57.00 | estimate |  |
| can_gateway | $34.84 | $37.84 | $43.84 | $28.84 known, $9.00 estimate |  |
| lift_bus_adapter | $18.00 | $32.00 | $55.00 | estimate |  |
| enclosure | $165.00 | $300.00 | $540.00 | estimate |  |
| call_card | $50.00 | $85.00 | $140.00 | estimate |  |
| order_station | $18.00 | $30.00 | $50.00 | estimate | The electronics are in hand. |
| stop_button_4 | $18.00 | $32.00 | $55.00 | estimate |  |
| stop_button_2 | $4.69 | $18.00 | $40.00 | estimate |  |
| push_button | $4.00 | $8.00 | $15.00 | estimate |  |
| safety_relay | $90.00 | $160.00 | $280.00 | estimate |  |
| relay_6pole | $27.00 | $42.00 | $64.00 | estimate |  |
| relay_4pole | $20.00 | $32.00 | $50.00 | estimate |  |
| relay_small | $6.00 | $10.00 | $16.00 | estimate |  |
| arm_set | $2.00 | $5.00 | $9.00 | estimate | Filament is in filament_kg. |
| arm_electronics | $15.30 | $20.42 | $26.42 | $12.42 known, $8.00 estimate |  |
| arm_servo | $4.15 | $4.15 | $4.15 | known |  |
| arm_timer | $5.00 | $10.00 | $18.00 | estimate |  |
| hands_out_lamp | $12.00 | $22.00 | $40.00 | estimate |  |
| zone_node | $166.82 | $188.42 | $226.92 | $121.34 known, $67.08 estimate |  |
| hatch_node | $166.82 | $188.42 | $226.92 | $121.34 known, $67.08 estimate |  |
| position_beam | $2.50 | $4.00 | $7.00 | estimate |  |
| can_beam | $7.95 | $7.95 | $7.95 | known |  |
| safety_beam_24v | $30.00 | $60.00 | $120.00 | estimate |  |
| machine_board | $30.39 | $32.09 | $42.73 | $27.89 known, $4.20 estimate |  |
| machine_board_modules | $24.80 | $32.80 | $42.80 | $10.80 known, $22.00 estimate |  |
| machine_card | $38.12 | $58.52 | $94.32 | $8.52 known, $50.00 estimate | Safety relay and guided relays have their own lines. |
| motor | $6.49 | $15.00 | $24.00 | known |  |
| brake | $40.00 | $75.00 | $130.00 | estimate |  |
| contact_switch | $1.39 | $1.95 | $1.95 | known |  |
| fridge | $130.00 | $220.00 | $350.00 | estimate |  |
| fridge_dispenser | $105.00 | $200.00 | $350.00 | estimate | $154.98 of controls and hardware is paid; it may cover part. |
| fridge_relay | $20.00 | $35.00 | $60.00 | estimate |  |
| loading_lift | $190.00 | $293.00 | $445.00 | estimate |  |
| flow_panel | $35.00 | $60.00 | $105.00 | estimate | Optional.  |
| wall_lift | $168.00 | $183.45 | $238.94 | $163.45 known, $20.00 estimate | Add wallcart ($25 to $55) for each lift after the first. |
| unloader | $63.80 | $75.80 | $93.80 | $48.80 known, $27.00 estimate | Switches, beams and filament have their own lines, so this is less than the $72.40 to $76.40 of the records. |
| light_tower | $4.00 | $7.00 | $12.00 | estimate | Light strip only. The light beams of the older kit are counted under can_beam. |
| floor_frame | $40.00 | $80.00 | $150.00 | estimate |  |
| guard | $90.00 | $170.00 | $300.00 | estimate |  |
| catch_tray | $10.00 | $20.00 | $35.00 | estimate |  |
| wall_opening | $120.00 | $250.00 | $500.00 | estimate | Work by a contractor, while the wall is built. |
| wall_opening_plain | $150.00 | $300.00 | $600.00 | estimate | Work by a contractor. |
| hatch_mechanics | $100.00 | $183.00 | $325.00 | estimate |  |
| hatch_drive | $25.00 | $45.00 | $80.00 | estimate |  |
| hatch_light_curtain | $250.00 | $600.00 | $1,000.00 | estimate |  |
| hatch_contact_edge | $100.00 | $200.00 | $380.00 | estimate |  |
| hatch_motor_safety | $55.00 | $90.00 | $145.00 | estimate |  |
| cable_sleeve | $2.00 | $4.00 | $6.67 | estimate |  |
| shelf_m | $19.00 | $28.00 | $38.00 | estimate |  |
| carrier_m | $47.00 | $65.00 | $92.00 | estimate | Not needed for a shelf on wall brackets. |
| support_hanger | $120.00 | $175.00 | $260.00 | estimate |  |
| support_cross | $120.00 | $180.00 | $270.00 | estimate |  |
| steel_bonding | $15.00 | $30.00 | $60.00 | estimate |  |
| clear_edge_m | $3.00 | $6.00 | $10.00 | estimate | Optional.  |
| drill_hire | $80.00 | $150.00 | $260.00 | estimate |  |
| shelf_widening_m | $4.50 | $7.00 | $9.50 | estimate |  |
| anchor | $0.00 | $0.00 | $0.00 | estimate | Already in the two support types. |
| module_joint | $10.00 | $18.00 | $30.00 | estimate |  |
| cable_support_m | $1.00 | $2.20 | $5.00 | estimate |  |
| cable_bus | $2.20 | $3.20 | $4.50 | estimate |  |
| cable_block | $1.50 | $2.20 | $3.20 | estimate |  |
| cable_24v | $1.50 | $2.20 | $3.20 | estimate | For the 2.1 mm² (14 AWG) runs take w14. |
| cable_12v | $1.00 | $1.50 | $2.20 | estimate |  |
| cable_tap | $0.60 | $0.90 | $1.40 | estimate |  |
| cable_stop | $1.00 | $1.60 | $2.40 | estimate |  |
| cable_control | $0.70 | $1.10 | $1.70 | estimate |  |
| cable_reader | $1.00 | $1.60 | $2.50 | estimate |  |
| cable_light | $0.30 | $0.50 | $0.90 | estimate |  |
| cable_power_small | $0.80 | $1.20 | $1.80 | estimate |  |
| cable_network | $0.60 | $1.00 | $1.60 | estimate |  |
| cable_lift_bus | $0.60 | $1.00 | $1.60 | estimate |  |
| connector_lot | $40.00 | $70.00 | $120.00 | estimate | The 16 plugs of each turnout box are in hut_extra_set. |
| loco_beer | $280.00 | $345.00 | $420.00 | estimate |  |
| loco_freight | $200.00 | $259.00 | $320.00 | estimate |  |
| flat_car | $51.47 | $51.47 | $51.47 | known |  |
| can_cradle | $0.50 | $1.00 | $2.00 | estimate |  |
| box_car | $41.17 | $48.08 | $55.00 | known |  |
| loco_passenger | $389.95 | $389.95 | $389.95 | known |  |
| passenger_car | $125.31 | $125.31 | $130.00 | known |  |
| resistor_axle | $0.13 | $0.13 | $0.18 | known |  |
| filament_kg | $22.00 | $30.00 | $38.00 | estimate |  |
| label_tool | $61.18 | $94.57 | $135.46 | $69.57 known, $25.00 estimate |  |
| crimp_tools | $39.99 | $54.99 | $79.99 | $14.99 known, $40.00 estimate |  |
| programmer | $8.00 | $12.00 | $20.00 | estimate |  |
| test_tools | $120.00 | $205.00 | $330.00 | estimate |  |
| hand_tools | $45.00 | $60.00 | $90.00 | estimate | All bought. |
| ceiling_test | $50.00 | $100.00 | $200.00 | estimate |  |
| concrete_scan | $300.00 | $600.00 | $1,000.00 | estimate |  |

## All unit prices


### Track

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Turnout, large, live frog, code 100 | each | $39.99 | $46.99 | $54.95 | known | 6 bought | META, category track. Listings of $39.99 and $54.95 are for a sister type; $46.99 is the listing for the type the project uses. Not read on a seller page. Check with the receipt: 4 turnouts, 4 detectors and 4 buffer stops cost $281.89 with tax. Less 5 % tax, the detectors at $23.99 and buffer stops at about $4, one turnout was about $39. The real price is near the low end |
| Flex track, code 100, sold in 0.91 m (3 ft) lengths | metre | $9.83 | $11.47 | $13.10 | known | about 23.8 m (78 ft) bought | META, category track. $8.99 to $11.98 per length. Check with the receipt: 22.9 m (75 ft) with joiners cost $267.62 with tax, about $10.20 per length before tax |
| Rail joiners, metal, two per joint | metre of track | $0.55 | $0.75 | $1.00 | estimate | some bought with the track, number not recorded | no price in the records. One joint per 0.91 m (3 ft), two joiners of about $0.25 to $0.45 |
| Insulated rail joiners, two per block limit | block limit | $1.00 | $1.50 | $2.50 | estimate | no | no price in the records. Two joiners of $0.50 to $1.25 |
| Cork track bed | metre | $2.00 | $2.80 | $4.00 | estimate | no | no price in the records. General knowledge, no seller read |
| Track pins, glue, paint | metre | $1.00 | $2.00 | $3.50 | estimate | no | no price in the records. General knowledge, no seller read |
| Feeder pair, one every 1.5 m (5 ft), with splices | pair | $0.50 | $1.00 | $1.60 | estimate | 0.52 mm² (20 AWG) wire and connectors bought, length not recorded | no price in the records. General knowledge, no seller read |
| Wire link for the frog of a turnout that is laid but not in use | turnout | $0.50 | $1.00 | $2.00 | estimate | no | HW, finding F13. General knowledge, no seller read |
| Buffer stop | each | $3.00 | $4.00 | $6.00 | estimate | 4 bought | no price in the records. General knowledge, no seller read |

### Turnout controller, part by part

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Controller board, Mega 2560 type (KS0002) | each | $35.63 | $35.63 | $35.63 | known | no | NODE, Mega comparison; INTER, line 172. 24.70 USD, converted at the older rate of 1.4426 in the record; $35.44 at 1.4347. A genuine board is $75.11 (SYS, line 2379) |
| Sensor shield (KS0006) | each | $12.12 | $12.12 | $12.12 | known | no | NODE, Mega comparison; INTER, line 173. 8.40 USD, converted at 1.4426 |
| Network controller chip, crystal, two capacitors | set | $5.64 | $5.64 | $5.64 | known | no | NODE, line 26. $4.35 + $0.51 + 2 x $0.39 |
| Isolated network driver chip | each | $9.84 | $9.84 | $9.84 | known | no | NODE, line 4 |
| Isolated 5 V converter for the network | each | $7.35 | $7.35 | $7.35 | known | no | NODE, line 5. The hardware check asks for the version with 3 kV isolation (HW, S11). Its price is not in the records |
| Adapter boards for the two small chips | set of 2 | $2.00 | $3.00 | $5.00 | estimate | no | NREV, finding 3. The record estimates $15.00 for five sets |
| Network socket on a small board | each | $2.00 | $2.50 | $4.00 | estimate | no | HUT, H-P09. General knowledge, no seller read. The socket at $1.78 in the parts list does not fit the board |
| 5 V regulator, 1.5 A (OKI-78SR) | each | $8.52 | $8.52 | $8.52 | known | no | NODE, line 6 |
| Frog relay, 16 A (G2R-1-E) | each | $10.12 | $10.12 | $11.36 | known | no | NREV, frog relay. $10.12 from ten pieces, $11.36 for one |
| Keep-alive or servo relay, two poles (G2R-2) | each | $10.90 | $10.90 | $10.90 | known | no | NODE, line 8 |
| Small transistor (2N7000) | each | $0.87 | $0.87 | $0.87 | known | no | NODE, line 9 |
| Transistor for a relay coil | each | $1.20 | $2.00 | $3.00 | estimate | no | HW, finding F12. General knowledge, no seller read |
| Light driver, 8 channels (TBD62083APG) | each | $3.07 | $4.41 | $4.41 | known | no | SYS, lines 1157 and 1177. $3.07 from 20 pieces, $4.41 for one |
| Keep-alive timer and small parts | set | $4.00 | $6.00 | $8.00 | estimate | no | NODE, line 14. The record estimates $6.00 |
| Track signal input in the box: opto, diode, resistor, capacitor | each | $1.50 | $2.20 | $3.50 | estimate | no | HUT, H-P31. General knowledge, no seller read |
| Track signal feed: two flameproof resistors, small fuse, holder | each | $2.50 | $3.80 | $5.50 | estimate | no | HUT, H-P32 to H-P34. General knowledge, no seller read |
| Voltage monitor chip with capacitors | each | $1.50 | $2.20 | $3.00 | estimate | no | HUT, H-P12. General knowledge, no seller read |
| Small diodes | set | $1.00 | $1.50 | $2.00 | estimate | no | NODE, line 10. The record estimates $10.00 for five sets |
| Resettable fuse | each | $0.50 | $0.80 | $1.20 | estimate | no | HUT, H-P26 to H-P30. General knowledge, no seller read |
| Diode against reversed 12 V | each | $0.50 | $0.90 | $1.50 | estimate | no | HUT, H-P25. General knowledge, no seller read |
| 12 V fuse, 2 A, with its place in a holder | each | $2.00 | $3.00 | $5.00 | estimate | no | NREV, finding 4. The record estimates $3.00 |
| Light beam sender | each | $0.80 | $0.80 | $0.80 | known | no | NODE, line 12 |
| Light beam receiver, 38 kHz | each | $1.00 | $1.50 | $2.20 | estimate | no | NODE, line 13. The record estimates $1.00, before the type was chosen |
| Small resistors, about 40 | set | $2.00 | $4.00 | $8.00 | estimate | no | NODE, line 16. The record puts $8.00 per set. About 40 resistors at $0.05 to $0.10 are $2 to $4 |
| Capacitors, about 11 | set | $1.00 | $2.00 | $3.00 | estimate | no | HUT, H-P57. General knowledge, no seller read |
| Circuit board, chip sockets, pins, spacers | set | $10.00 | $12.00 | $18.00 | estimate | no | NODE, line 18. The record estimates $12.00 |
| Plugs, sockets and contacts, about 16 | set | $5.00 | $8.00 | $14.00 | estimate | no | HUT, H-P58. Share of a crimp kit at $14.99 (LIFTKIT, section 7) and a few larger plugs |
| Servo, small | each | $4.15 | $4.15 | $4.15 | known | 8 bought | NODE, line 7. $4.15 is a project figure, not read again. If a test asks for a stronger type, it costs more |
| Small lever switch | each | $1.39 | $1.95 | $1.95 | known | 16 bought | LIFTBUY, section 4 |
| Servo bracket, screws, wire link | turnout | $0.50 | $1.00 | $2.00 | estimate | steel wire bought | no price in the records. General knowledge, no seller read |
| Turnout box, printed | each | $6.40 | $9.00 | $13.00 | estimate | no | HUT, H-P59. Box 48 x 236 x 97 mm (1.9 x 9.3 x 3.8 in), about 0.29 to 0.34 kg of filament with a floor, at the filament price below |
| Frog wire and rail bonds | turnout | $1.00 | $2.00 | $3.00 | estimate | no | TRK, T1-32. General knowledge, no seller read |

### Signals and lights

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Signal light, 5 mm | each | $0.15 | $0.30 | $0.60 | estimate | no | NODE, line 15. The record estimates $0.30 |
| Three printed signal masts with small boards and fine wire | turnout | $4.00 | $6.00 | $10.00 | estimate | no | HUT, H-P51 and H-P53. About 0.10 kg of filament, three small boards, wire |
| Block light: printed case, 6 lights, resistors, wire | block | $3.00 | $5.00 | $9.00 | estimate | no | HUT, H-P46, H-P47, H-P52. General knowledge, no seller read |
| Street lamp, optional | each | $2.00 | $4.00 | $8.00 | estimate | no | HUT, H-P48. General knowledge, no seller read. No type is chosen |
| Clock for the street lamps, optional | each | $25.11 | $25.11 | $25.11 | known | 1 bought | FIN, F-12. 17.50 USD at 1.4347. The hut check counts one per box |

### Train detection and tags

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Occupancy detector (BD20) | each | $23.99 | $23.99 | $23.99 | known | 4 bought | BD, line 66; FIN, C-1 |
| Detector lead, self-test wire, resistor | block | $1.50 | $2.50 | $4.00 | estimate | no | TRK, T1-25. General knowledge, no seller read |
| Tag reader (PN532) | each | $8.81 | $8.81 | $8.81 | known | 15 bought | FIN, F-14. $44.06 for five, with tax. The older estimate of $15.00 is out of date |
| Reader cover, pocket, 1 m (3 ft) of shielded cable | reader | $1.80 | $3.00 | $5.00 | estimate | no | BUY, reader cable has no price. General knowledge, no seller read |
| Tag, 25 mm (1 in) | each | $0.56 | $0.56 | $0.56 | known | 50 bought | FIN, F-13. $28.22 for 50, with tax |
| Tag for a metal floor | each | $1.78 | $1.78 | $1.78 | known | no | RFID, line 32 |
| Resistors for the wheels, 200 with conductive glue: 50 cars | set | $26.30 | $26.30 | $35.63 | known | no | FIN, F-6. High: a second jar of glue at $9.33 (META) |
| Metal wheelsets, pack of 12: 3 cars | pack | $20.99 | $20.99 | $20.99 | known | no | WHEEL, line 92. Only for cars that do not have metal wheels |

### Command stations and reversing

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Command station or booster (EX-CSB1) with 15 V 5 A supply | each | $194.00 | $194.00 | $194.00 | known | 2 bought | FIN, F-1. $388.00 for two before tax |
| 15 V supply for the motor shield | each | $30.00 | $45.00 | $70.00 | estimate | no | TRK, G-06. The shield needs a supply of its own; no price in the records |
| Motor shield (EX-MotorShield8874), two more track outputs | each | $57.70 | $57.70 | $57.70 | known | 1 motor shield bought for $56.54; type and state to be read on the part | INTER, line 77; SYS, line 955. $40.00 converted; currency not named on the page |
| Separate reversing unit | each | $40.00 | $60.00 | $80.00 | estimate | no | COST, allowance. Assumed rate in the report. The turning design needs none: an output of the command station or of the motor shield does it (TURN) |
| Track feed parts: strips, 5 A plug leads, resistors, surge limiters, taps | layout | $25.00 | $45.00 | $80.00 | estimate | no | TRK, T1-10 to T1-16; HW, S3. General knowledge, no seller read |

### Power supplies and protection

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| 12 V 40 W supply (GST40A12), serves two turnout boxes | each | $26.94 | $26.94 | $26.94 | known | no | NODE, line 19 |
| Mains cord for a supply | each | $4.00 | $6.00 | $10.00 | estimate | no | TRK, T1-54. General knowledge, no seller read |
| Plug adapter to screws, 3.4 A or more | each | $2.00 | $3.00 | $5.00 | estimate | no | TRK, T1-55. General knowledge, no seller read |
| 24 V supply for one machine, limited energy, 3.5 to 4.2 A | each | $45.00 | $65.00 | $95.00 | estimate | no | LIFT. Scaled from the 12 V 40 W supply of the same maker family ($26.94) to 85 to 100 W. An open-frame type is known at $15.89 (LIFTKIT, section 7), but it has bare mains terminals and is not the limited-energy type the design asks for |
| 24 V supply for a hatch, 3 A with the motor | each | $35.00 | $52.00 | $80.00 | estimate | no | LIFT. As above, 72 W |
| 24 V 1 A supply for the stop circuit | each | $18.00 | $28.00 | $40.00 | estimate | no | LIFT. As above, 24 W |
| 24 V fuse with holder | each | $3.00 | $5.00 | $8.00 | estimate | no | TRK, T1-59. General knowledge, no seller read |
| 9 V 1 A supply for the central box | each | $10.00 | $15.00 | $22.00 | estimate | no | CTRL, H25. General knowledge, no seller read |
| Computer supply, 27 W | each | $18.58 | $18.58 | $18.58 | known | no | FIN, F-2. 12.95 USD at 1.4347 |
| GFCI plug adapter (cuts 120 V on a small leak to ground) | each | $26.99 | $36.49 | $45.98 | known | no | SYS, lines 226 and 447. Two listings; the middle is their mean |
| Outlet strip | each | $20.00 | $32.00 | $55.00 | estimate | no | TRK, T1-50. General knowledge, no seller read |
| Separate 120 V circuit and receptacle for the fridge, installed | each | $250.00 | $450.00 | $900.00 | estimate | no | TRK, T1-48. General knowledge, no seller read. Work by a contractor |
| USB isolator (2107) | each | $50.14 | $50.14 | $52.61 | known | 4 bought | FIN, F-12; decisions.md, D-686. 34.95 USD at 1.4347; $52.61 at a Canadian seller. The older $51.00 is a rounded project figure for the same part |
| Cover and spacers for an isolator | each | $2.00 | $4.00 | $7.00 | estimate | no | CTRL, H12. General knowledge, no seller read |

### Computer and data network

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Main computer, Raspberry Pi 5, 16 GB | each | $552.36 | $552.36 | $552.36 | known | no | FIN, F-2. 385.00 USD at 1.4347. The record's $576.97 for board and storage board used the older rate. The first computer ($621.50 kit) was lost. No order for the new one is on record |
| Storage board | each | $21.45 | $21.45 | $21.45 | known | no | FIN, F-2. 14.95 USD at 1.4347 |
| Drive, 512 GB, only if the old one fails its check | each | $60.00 | $80.00 | $120.00 | estimate | old one in hand, not checked | CTRL, H04. General knowledge, no seller read |
| Memory card as a fall-back | each | $12.00 | $18.00 | $28.00 | estimate | no | CTRL, H05. General knowledge, no seller read |
| Computer fan, only if the old one fails its check | each | $8.00 | $10.00 | $15.00 | estimate | old one in hand, not checked | CTRL, H06. General knowledge, no seller read |
| Screen, only if the old one fails its check | each | $120.00 | $180.00 | $300.00 | estimate | old one in hand, not checked | CTRL, H07. General knowledge, no seller read |
| Wired keyboard with touchpad | each | $20.00 | $25.00 | $30.00 | estimate | no | META, controls (D-544). The record estimates $20 to $30 |
| Screen cable | each | $8.00 | $12.00 | $18.00 | estimate | no | CTRL, H08. General knowledge, no seller read |
| USB hub with its own supply | each | $23.00 | $30.00 | $40.00 | estimate | no | NODE, option (a2). The record estimates $30.00 |
| USB leads: two without a 5 V wire, one to the central box | set | $12.00 | $22.00 | $35.00 | estimate | 4 other USB leads bought | OVAL, items 17 and 18. General knowledge, no seller read |
| Network adapter at the computer (SH-C30G) | each | $28.84 | $28.84 | $28.84 | known | no | NODE, line 23. 19.99 USD at 1.4426, from a listing summary |
| Network breakout at the adapter | each | $5.00 | $8.00 | $12.00 | estimate | no | NODE, line 24. The record estimates $8.00 |
| Network end plugs, two and spares | set | $1.00 | $1.00 | $3.00 | estimate | no | NODE, line 21. The record estimates $1.00 |
| Adapter for the machine data line at the computer | each | $18.00 | $32.00 | $55.00 | estimate | no | CTRL, H19. General knowledge, no seller read |
| USB to serial adapter | each | $5.00 | $6.50 | $12.00 | estimate | no | NOTES, orders-62. About $13.00 for two, not checked |
| Central box (hut 0) small parts; its controller and shield are in hand | set | $10.00 | $20.00 | $35.00 | estimate | controller and shield in hand | CTRL, H24 to H28. General knowledge, no seller read |
| Activity lights of the central enclosure, optional | set | $30.00 | $60.00 | $120.00 | estimate | no | EPI, options A to D; META, controls. The record gives $30 to $120 |
| Temperature light bar with driver and supply, optional | set | $25.00 | $38.00 | $55.00 | estimate | no | CTRL, H28 and H29. Driver board known at $22.45 (NODE, line 3); lights and supply estimated |

### Cables

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Track bus, 2.1 mm² (14 AWG) pair | metre | $2.20 | $3.20 | $4.50 | estimate | no | TRK, T1-29. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Detected track pair or 24 V pair, 1.3 mm² (16 AWG) | metre | $1.50 | $2.20 | $3.20 | estimate | no | TRK, T1-30. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| 12 V pair, 0.82 mm² (18 AWG) | metre | $1.00 | $1.50 | $2.20 | estimate | no | LIFT, wires W6 to W8. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Small pair, 0.33 mm² (22 AWG) | metre | $0.60 | $0.90 | $1.40 | estimate | no | LIFT, wires. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Four-core signal cable, 0.20 mm² (24 AWG) | metre | $0.70 | $1.10 | $1.70 | estimate | no | LIFT, wires. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Network cable with plugs | metre | $0.60 | $1.00 | $1.60 | estimate | no | NODE, line 22. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read. The record has $51.00 for a roll and four leads |
| Stop circuit cable, 4 x 0.33 mm² (22 AWG) | metre | $1.00 | $1.60 | $2.40 | estimate | no | LIFT, wire W80. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Clips, sleeves, labels | metre | $0.40 | $0.70 | $1.20 | estimate | no | no price in the records. General knowledge, no seller read |
| Connectors at a joint between two shelf modules | joint | $10.00 | $18.00 | $30.00 | estimate | no | report chapter 76. General knowledge, no seller read. Track, 12 V, network and stop lines. Not designed |

### Enclosures

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Control cupboard, ventilated | each | $120.00 | $220.00 | $400.00 | estimate | no | LIFT. General knowledge, no seller read |
| Rails, terminals, cable channels, glands in the cupboard | set | $45.00 | $80.00 | $140.00 | estimate | no | LIFT. General knowledge, no seller read |
| Box for the machine cards at a lift | each | $25.00 | $45.00 | $80.00 | estimate | no | LIFT. General knowledge, no seller read |

### Shelves and supports

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Shelf board 250 mm (10 in) wide with two edges 100 mm (4 in) high, painted | metre | $19.00 | $28.00 | $38.00 | estimate | no | SUPP, section 4. The supports draft names fire-retardant plywood. A 1.22 x 2.44 m (4 x 8 ft) sheet of 18 mm (3/4 in) at $110 to $220, middle $160, gives about 6.5 m (21 ft) of board and edges; paint and glue $2 to $4. Ordinary plywood would be about $18. The report's $7 to $12 per metre covers little more than this board |
| Shelf 100 mm (4 in) wider, for a second track beside the first | metre | $4.50 | $7.00 | $9.50 | estimate | no | SUPP, type D. Same sheet price, fire-retardant |
| Steel carrier rail, 41 x 82 mm (1 5/8 x 3 1/4 in) | metre | $22.00 | $30.00 | $42.00 | estimate | no | SUPP, section 5. General knowledge, no seller read |
| Steel rail, 41 x 41 mm (1 5/8 x 1 5/8 in) | metre | $11.00 | $15.00 | $21.00 | estimate | no | SUPP, section 5. General knowledge, no seller read |
| Two steel carrier rails under the shelf, with splices | metre of shelf | $47.00 | $65.00 | $92.00 | estimate | no | SUPP, section 5. 2 m of the 41 x 82 rail and $3 to $8 for splices |
| Support type H, hung under a beam | each | $120.00 | $175.00 | $260.00 | estimate | no | SUPP, sections 4 and 5. About 4.1 m of 41 x 41 rail, 8 anchors at $3 to $6, 8 brackets, nuts |
| Support type H, double and wide, Phase 3 | each | $180.00 | $260.00 | $400.00 | estimate | no | SUPP, section 5. The draft calls for 10 to 12 double supports in Phase 3 and gives no parts list. Taken as about one and a half times type H |
| Support type R, cross rail between two beams | each | $120.00 | $180.00 | $270.00 | estimate | no | SUPP, sections 4 and 5. 2.33 m of 41 x 82 rail, about 2.9 m of 41 x 41 rail, 4 anchors, brackets, nuts |
| Wall brackets every 0.4 m (16 in), cheaper alternative | metre of shelf | $11.00 | $17.00 | $26.00 | estimate | no | out-2026-12-24/answers/supports.md, section 3. Two and a half brackets at $4 to $9 with screws. Only where a wall with backing is beside the track |
| Clear edge strip against falls, one side | metre | $3.00 | $6.00 | $10.00 | estimate | no | out-2026-12-24/BUY-LIST-phase-1-and-test-table.md. General knowledge, no seller read |
| Earth bonding of the steel | phase | $15.00 | $30.00 | $60.00 | estimate | no | SUPP, section 6. General knowledge, no seller read |

### Site work before mounting

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Laboratory test of the ceiling finish | layout | $50.00 | $100.00 | $200.00 | estimate | no | report chapter 76. General knowledge, no seller read |
| Scan of the concrete beams before drilling | visit | $300.00 | $600.00 | $1,000.00 | estimate | no | report chapter 76. General knowledge, no seller read |
| Hire of a hammer drill and a safe platform | phase | $80.00 | $150.00 | $260.00 | estimate | no | no price in the records. General knowledge, no seller read |

### Guards and trays

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Catch tray at a place where a can is handed over | each | $10.00 | $20.00 | $35.00 | estimate | no | LIFT. General knowledge, no seller read |
| Clear guard round one lift, about 2 m² (22 sq ft) with frame | each | $90.00 | $170.00 | $300.00 | estimate | no | LIFT. Clear sheet at $30 to $80 per m², frame and hinges |

### Wall openings and motorized hatches

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Framed opening for a hatch, made while the wall is built | each | $120.00 | $250.00 | $500.00 | estimate | no | SUPP, section 5. General knowledge, no seller read. Work by a contractor. An opening in a finished wall costs more |
| Opening 650 mm (26 in) wide in the kitchen west wall, Phase 2 | each | $150.00 | $300.00 | $600.00 | estimate | no | SUPP, section 5. General knowledge, no seller read. Work by a contractor |
| Three cable sleeves beside an opening | opening | $6.00 | $12.00 | $20.00 | estimate | no | LIFT, section 4.3. General knowledge, no seller read |
| Hatch panel, frame, slide, hard stop, brush seal, pocket guard | hatch | $70.00 | $125.00 | $220.00 | estimate | no | HATCH. General knowledge, no seller read |
| Opening spring and damper | hatch | $15.00 | $30.00 | $55.00 | estimate | no | HATCH. General knowledge, no seller read |
| Holding magnet, 24 V | hatch | $15.00 | $28.00 | $50.00 | estimate | no | LIFT. General knowledge, no seller read |
| Belt drive with slip clutch | hatch | $25.00 | $45.00 | $80.00 | estimate | no | HATCH. General knowledge, no seller read |
| Switch that proves the hatch open | each | $12.00 | $25.00 | $50.00 | estimate | no | LIFT. General knowledge, no seller read |
| Contact edge with its monitor | hatch | $100.00 | $200.00 | $380.00 | estimate | no | HATCH. General knowledge, no seller read |
| Light curtain, one wall face | each | $250.00 | $600.00 | $1,000.00 | estimate | no | HATCH. General knowledge, no seller read. The hatch design asks for self-checking safety outputs; types with them cost clearly more than simple ones. Widest guess on this list: the design itself does not know whether one this small exists |

### Emergency stop and locks

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Stop button, latching, two contacts (LA38 type) | each | $4.69 | $4.69 | $4.69 | known | no | LIFTKIT, section 6. The records ask to confirm that it latches. Contacts of the type that opens by force are not confirmed |
| Stop button, latching, two to four forced contacts, with box | each | $18.00 | $32.00 | $55.00 | estimate | no | LIFT. General knowledge, no seller read |
| Reset or operating button | each | $4.00 | $8.00 | $15.00 | estimate | no | LIFT. General knowledge, no seller read |
| Safety relay, 24 V, two channels, four contacts | each | $90.00 | $160.00 | $280.00 | estimate | no | LIFT. General knowledge, no seller read. Type not chosen |
| Relay with guided contacts, 4 poles (G7SA), with socket | each | $20.00 | $32.00 | $50.00 | estimate | no | LIFT. General knowledge, no seller read |
| Relay with guided contacts, 6 poles, with socket | each | $27.00 | $42.00 | $64.00 | estimate | no | LIFT; ARMS. General knowledge, no seller read |
| Solid-state relay (TLP241A) | each | $3.00 | $4.50 | $7.00 | estimate | no | LIFT. General knowledge, no seller read |
| Relay "15 V present" with resistor | each | $6.00 | $10.00 | $16.00 | estimate | no | LIFT. General knowledge, no seller read |
| Opto for a status signal, with resistors | each | $0.60 | $1.00 | $1.80 | estimate | no | LIFT. General knowledge, no seller read |
| Call card: battery, charger, lamps, sounder, key switch | set | $50.00 | $85.00 | $140.00 | estimate | no | LIFT. General knowledge, no seller read |
| Light barrier 24 V, with sender test | each | $30.00 | $60.00 | $120.00 | estimate | no | LIFT. General knowledge, no seller read |
| "Hands out" lamp, sounder, label | place | $12.00 | $22.00 | $40.00 | estimate | no | LIFT. General knowledge, no seller read |
| Soft start for the rails of a lift section | section | $2.00 | $5.00 | $10.00 | estimate | no | out-2026-12-24/layout-study/prices.md, "Not priced". General knowledge, no seller read |

### Barrier arms

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Hardware timer, 47 s, loading place only | place | $5.00 | $10.00 | $18.00 | estimate | no | ARMS. General knowledge, no seller read |
| Printed parts and clear shields for two arms | place | $6.00 | $12.00 | $22.00 | estimate | no | ARMS. General knowledge, no seller read |
| Timer, gates, lights, wires for two arms | place | $12.00 | $22.00 | $38.00 | estimate | no | ARMS. General knowledge, no seller read |

### Lift control boards

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Machine control board (Rev H) | each | $27.89 | $27.89 | $36.73 | known | no | FIN, F-9; decisions.md, D-322. 97.19 USD for five at 1.4347. High: the earlier figure of 128 USD for five. Ten are reported ordered, but no payment is on record, so they do not count as acquired. The price for ten was never quoted |
| Shipping of the board order | order | $25.00 | $42.00 | $60.00 | estimate | no | NOTES, orders-16. The first quote showed 28.95 USD for shipping, with an equal discount |
| Small controller for the board (ESP32-S3-Zero) | each | $8.00 | $12.00 | $16.00 | estimate | at least 1 in hand | LIFTKIT, section 7. General knowledge, no seller read |
| Motor driver (TMC2209) | each | $10.80 | $10.80 | $10.80 | known | no | LIFTKIT, section 7 |
| Sockets, capacitor, terminal and leads fitted by hand | board | $6.00 | $10.00 | $16.00 | estimate | no | UNLKIT, section 5. Share of a crimp kit at $14.99, two socket strips, one capacitor, one terminal |
| Isolated data link on the machine card | each | $8.00 | $15.00 | $28.00 | estimate | no | CTRL, H22. General knowledge, no seller read |
| Soft charge, surge clamp, capacitor | machine | $4.00 | $7.00 | $12.00 | estimate | no | LIFT. General knowledge, no seller read |
| Hand-wired card with terminals and small parts | machine | $14.00 | $22.00 | $35.00 | estimate | no | LIFT. General knowledge, no seller read |

### Lifts, unloader, fridge

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Stepper motor, size 17 | each | $6.49 | $15.00 | $24.00 | known | reported in hand: 4 by the audit; count not confirmed | LIFTBUY, section 3. $6.49 and $24.00 at two sellers |
| Brake that holds without power, 0.5 Nm | each | $40.00 | $75.00 | $130.00 | estimate | no | LIFT. General knowledge, no seller read. Type not chosen |
| Wall lift, mechanical parts to buy | lift | $156.00 | $163.45 | $206.94 | known | no | FIN, F-7; LIFTBUY, totals. Priced lines of the newest list: $163.45. With the screw from the other seller: $206.94 |
| Wall lift, small parts without a price in the list: magnet, screws, rubber, wire | lift | $12.00 | $20.00 | $32.00 | estimate | no | LIFTBUY, "not in the total". General knowledge, no seller read |
| Cart plate with wheels | each | $25.00 | $36.00 | $55.00 | estimate | 1 in hand | LIFTBUY, section 2. General knowledge, no seller read. The first lift uses the one in hand. A second lift needs one more, and one more motor |
| Unloader: rods, bearings, collars, inserts | unloader | $48.80 | $48.80 | $48.80 | known | no | UNLKIT, section 8. $18.00 + $20.00 + $3.00 + $3.00 + $2.40 + $2.40 |
| Light beam pair for a can (2167 type) | each | $7.95 | $7.95 | $7.95 | known | beam sensors bought for $55.17, type and number not recorded; 2 reported in hand | UNLKIT, section 4 |
| Unloader: spring, magnet links, small collar, screws | unloader | $15.00 | $27.00 | $45.00 | estimate | no | LIFT; UNLKIT. General knowledge, no seller read |
| Unloader, printed parts, 0.87 kg | unloader | $19.14 | $26.10 | $33.06 | estimate | no | NOTES, unloaders-82. 0.87 kg at the filament price |
| Wall lift and its two light towers, printed parts, about 0.5 kg | lift | $10.00 | $15.00 | $21.00 | estimate | no | LIFTKIT, sections 1 and 5; NOTES, unloaders-86. End mounts 0.11 kg, brackets 0.09 kg, towers 0.16 kg, gondola and hanger about 0.15 kg |
| Light strip for the towers of one lift | lift | $4.00 | $7.00 | $12.00 | estimate | some strip in hand | NOTES, unloaders-86. General knowledge, no seller read |
| Loading lift: aluminum rail 2.3 to 2.5 m (7.5 to 8.2 ft) | lift | $100.00 | $143.00 | $200.00 | estimate | no | LIFTBUY, section 2; NOTES, orders-64. Middle: the price of the wall lift rail, $141.70 to $143.95. The loading lift has no price of its own in the records. Its rail type is an assumption, so this is an estimate |
| Loading lift: belt, pulleys, cart, brackets, screws | lift | $65.00 | $110.00 | $180.00 | estimate | no | LIFT, part 2 (belt drive). General knowledge, no seller read |
| Loading lift: strip of 202 lights | lift | $25.00 | $40.00 | $65.00 | estimate | some strip in hand | CTRL, H46. General knowledge, no seller read. For show, not needed for a delivery |
| Loading lift: sign panel with 5 V converter | each | $35.00 | $60.00 | $105.00 | estimate | no | CTRL, H48 and H49. General knowledge, no seller read. For show, not needed for a delivery |
| Loading lift, printed parts, about 0.6 kg | lift | $13.00 | $18.00 | $23.00 | estimate | no | no weight in the records. 0.6 kg assumed |
| Floor frame with restraint for a lift | each | $40.00 | $80.00 | $150.00 | estimate | no | LIFT. General knowledge, no seller read |
| Small bought fridge for the cooling | each | $130.00 | $220.00 | $350.00 | estimate | no | report chapter 22. General knowledge, no seller read |
| Can cabinet with insulation, clear door, 9 ramps | each | $80.00 | $150.00 | $260.00 | estimate | no | report chapter 22. General knowledge, no seller read |
| Certified relay box for the fridge, if wanted | each | $20.00 | $35.00 | $60.00 | estimate | no | CTRL, H50. General knowledge, no seller read |
| Barrel, gear, flap, fan, temperature sensor | set | $25.00 | $50.00 | $90.00 | estimate | controls and hardware bought for $154.98, contents not recorded; may cover part of this | report chapter 22; LIFT. General knowledge, no seller read |

### Order station

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| First order station: printed case 0.44 kg, 5 m (16 ft) lead, small parts | set | $18.00 | $30.00 | $50.00 | estimate | electronics built and in hand | CTRL, H51 to H53. General knowledge, no seller read |
| One more order station, complete | each | $60.00 | $95.00 | $150.00 | estimate | no | CTRL, H51. Reader $8.81, controller $12, ring of 24 lights $15 to $30, circuit board, 5 V supply, case |

### Rolling stock

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Box cars, pack of 6 | pack | $247.00 | $288.50 | $330.00 | known | 1 pack bought | COST, last note. From the price paid to the regular price. 14 more cars need 3 packs, which are 18 cars |
| Passenger car, two coaches and a baggage car, exact VIA models | each | $125.31 | $125.31 | $130.00 | known | no | VIA. Two coaches at $122.99 and one baggage car at $129.95; high: $127.50 and $134.99 |
| Passenger car, other types (dome, sleeper, diner, Park car) | each | $123.00 | $140.00 | $200.00 | estimate | no | VIA. No price for these types except one sleeper at $139.99 on an older list; none was found in stock. High: second-hand rarity |
| VIA locomotive F40PH-2D with sound, second-hand | each | $389.95 | $389.95 | $389.95 | known | no | VIA. One piece in one shop when read |
| PASS-01, the report's allowance: 1 locomotive, 16 cars | train | $1,900.00 | $2,300.00 | $2,700.00 | estimate | no | COST, allowances. Assumed, no quotation |
| One more beer locomotive with sound | each | $280.00 | $345.00 | $420.00 | estimate | 4 locomotives bought | FIN, section 4. One third of $1,035.74 paid for three purchases of locomotives |
| Flat car, 53 ft type | each | $51.47 | $51.47 | $51.47 | known | 3 flat cars bought | FIN, section 4. $102.94 for two, with tax |

### Filament, tools, test aids

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| 3D printing filament | kg | $22.00 | $30.00 | $38.00 | estimate | $151.36 bought; weight not recorded | NOTES, orders-75 (prices not read). General knowledge, no seller read |
| Label maker | each | $34.19 | $43.09 | $51.99 | known | no | TAGS, line 296; META, other. Two listings; the middle is their mean |
| Label tape, 12 mm (1/2 in) | each | $11.99 | $13.24 | $14.49 | known | no | TAGS, line 296 |
| Embossed tape tool with tape | each | $15.00 | $25.00 | $40.00 | estimate | no | BUY, no price. General knowledge, no seller read |
| Crimp plug kit | each | $14.99 | $14.99 | $14.99 | known | no | LIFTKIT, section 7 |
| Crimp tool | each | $25.00 | $40.00 | $65.00 | estimate | no | no price in the records. General knowledge, no seller read |
| Program loader for the controllers | each | $8.00 | $12.00 | $20.00 | estimate | no | OVAL, item 69. General knowledge, no seller read |
| Adjustable bench supply | each | $60.00 | $95.00 | $150.00 | estimate | no | OVAL, item 71. General knowledge, no seller read. To buy or borrow |
| Load resistors, USB meter, signal analyzer, scales, gauge | set | $60.00 | $110.00 | $180.00 | estimate | no | OVAL, items 73 to 80. General knowledge, no seller read |
| Plywood sheet 1.22 x 2.44 m (4 x 8 ft) with legs, test table | each | $85.00 | $140.00 | $230.00 | estimate | no | out-2026-12-24/BUY-LIST-phase-1-and-test-table.md. General knowledge, no seller read |

### Rest prices for the quantity list

| Item | Unit | Low | Middle | High | Class | Paid | Source and method |
|---|---|---|---|---|---|---|---|
| Turnout controller set by the records, lines with a price | set | $151.53 | $154.89 | $157.81 | known | servos and switches for 8 sets bought | NODE; ORDER; META. Boards, chips, three regulators, three relays, transistors, light senders and drivers, sockets, servo, position contacts |
| Turnout controller set by the records, estimated lines | set | $24.40 | $38.80 | $57.20 | estimate | no | NODE; ORDER. Resistors $8.00, circuit board and terminals $12.00, keep-alive parts $6.00, light receivers $3.00, 16 lights $4.80, diodes $2.00, chip adapters $3.00 |
| Screws and brackets of a printed box; the filament is counted by weight | each | $0.50 | $1.00 | $2.00 | estimate | no | no price in the records. General knowledge, no seller read |
| Foot board and fine wire of a printed signal mast or light | each | $0.80 | $1.50 | $2.50 | estimate | no | HUT, H-P51 to H-P53. General knowledge, no seller read |
| Clear shields, sign, screws of one arm | arm | $2.00 | $5.00 | $9.00 | estimate | no | ARMS. General knowledge, no seller read |
| Two-head signal, lamps, beam, small parts of one arm | arm | $4.00 | $8.00 | $14.00 | estimate | no | ARMS. General knowledge, no seller read |
| Cable duct or clips | metre | $1.00 | $2.20 | $5.00 | estimate | no | no price in the records. General knowledge, no seller read |
| Light beam pair, 38 kHz, in a holder | pair | $2.50 | $4.00 | $7.00 | estimate | no | LIFT. General knowledge, no seller read |
| Signal and lamp wire | metre | $0.30 | $0.50 | $0.90 | estimate | no | HUT. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Reader cable, shielded, four cores | metre | $1.00 | $1.60 | $2.50 | estimate | no | BUY, no price. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Brake or magnet cable, 0.52 mm² (20 AWG) pair | metre | $0.80 | $1.20 | $1.80 | estimate | no | LIFT. Copper size, two or more cores, usual price by the roll. General knowledge, no seller read |
| Tag reader cover and pocket | reader | $0.80 | $1.40 | $2.50 | estimate | no | no price in the records. General knowledge, no seller read |
| Plugs, crimps, sleeves, labels beside those of the turnout boxes | phase | $40.00 | $70.00 | $120.00 | estimate | no | no price in the records. General knowledge, no seller read |
| Stop button, latching, two contacts, with box | each | $4.69 | $18.00 | $40.00 | estimate | no | LIFTKIT, section 6. Low: the LA38 type in the records, if it proves suitable |
| Two motor relays, close timer, trip latch, lamp for a hatch | hatch | $55.00 | $90.00 | $145.00 | estimate | no | HATCH. General knowledge, no seller read |
| Changeover switch and terminals for the programming track | each | $3.00 | $8.00 | $15.00 | estimate | no | no price in the records. General knowledge, no seller read |
| Polarity gap, both rails cut and filled | each | $1.00 | $2.00 | $4.00 | estimate | no | TURN. General knowledge, no seller read |
| Freight locomotive, older or unpowered type | each | $200.00 | $259.00 | $320.00 | estimate | 2 bought | FIN, section 4. $1,035.74 for four units, with tax |
| Meter, cutters, rerailer | set | $45.00 | $60.00 | $90.00 | estimate | all bought | FIN, section 4. Meter $23.99 and wire cutter $15.67 are receipts; the rest was in a mixed purchase |
| USB lead, USB-A to Micro-B | each | $4.23 | $4.23 | $4.23 | known | 4 bought | FIN, F-12. 2.95 USD at 1.4347 |

## Source keys

| Key | File |
|---|---|
| FIN | KITT-coordination/finances.md |
| NODE | KITT-coordination/review/node-tc-bom-4-turnouts-2026-12-21.md |
| NREV | KITT-coordination/review/node-tc-bom-review-2026-12-21.md |
| ORDER | KITT-coordination/review/test-track-order-list-2026-12-21.md |
| META | KITT-coordination/review/drafts/meta-expenses-2026-12-23.json |
| SYS | KITT-coordination/system-review.md |
| BD | KITT-coordination/review/bd20-build-vs-buy-2026-12-20.md |
| WHEEL | KITT-coordination/review/resistive-wheelsets-2026-12-20.md |
| RFID | KITT-coordination/review/rfid-13mhz-2026-12-20.md |
| INTER | KITT-coordination/review/turnout-interlock-2026-12-21.md |
| NOTES | KITT-coordination/review, the lift designer's notes of 2026-12-23 (item number given) |
| LIFTBUY | KITT repository, branch of pull request 282, hardware/bdt1/wall_lift_v2/LIFT_BUY_LIST.md |
| LIFTKIT | KITT repository, branch of pull request 282, hardware/bdt1/gondola_lift_test_kit/hardware_list.md |
| UNLKIT | KITT repository, branch of pull request 282, hardware/bdt1/bdt1_bench_test_kit/hardware_list.md |
| SUPP | KITT repository, track supports branch, docs/track-supports.md (draft, not approved) |
| HUT | out-2026-12-24/hardware-check/hut.md |
| HW | out-2026-12-24/hardware-check/hardware-check-2026-12-25.md |
| CTRL | out-2026-12-24/hardware-check/control.md |
| TRK | out-2026-12-24/hardware-check/track.md |
| LIFT | out-2026-12-24/lift-design/lift-and-hatch-design.md, section 2 |
| STOP | out-2026-12-24/stop-design/emergency-stop-design.md |
| ARMS | out-2026-12-24/arms-design/barrier-arms-design.md |
| TURN | out-2026-12-24/turning/turning-design.md, section 4 |
| HATCH | KITT repository, wall hatch branch, docs/wall-hatches.md |
| COST | out-2026-12-24/signal-parts/build_cost.py (the table behind report chapter 80) |
| BUY | out-2026-12-24/report/draft/chapters/82-buying.html |
| VIA | out-2026-12-24/VIA-CANADIAN-buy-list.md and VIA-CANADIAN-missing-cars.md |
| TAGS | KITT repository, docs/equipment-tags-proposals.md |
| EPI | KITT repository, docs/epicac.md |
| OVAL | out-2026-12-24/test-oval-system.md, section 3 |

## How sure

- **Most certain:** detector, tag reader, tags, isolators, command station: from receipts.
- **Fair:** chips and relays: read on one seller page in December 2026. Turnouts and flex track: listings, checked against the receipts.
- **Weak:** shelves, hatches, safety relays, brakes, guards, fridge. No part is chosen. Light curtains are the widest guess.
- Site measurements will change every length.

## Not priced

- Labour and contractor work, except where a line says so.
- Scenery.
- Permits and fees of a reviewer.
- The version of the isolated converter with 3 kV isolation.
- Drive-on programming track and hand throttle, both later.
