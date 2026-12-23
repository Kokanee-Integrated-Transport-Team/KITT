=== PART 1: CARD Q-229 (for Bassam II, not a GitHub comment) ===

- id: Q-229
- group: Purchases
- tags: spending
- multi: false
- blocks: riley316's Boxing Day order (#159, 2026-12-26); pending rows in finances.md
- since: 2026-12-23

## text

riley316's Boxing Day list (#159) asks three things: filament and how many spools, which other items and what budget, and who places the order. Boxing Day is 2026-12-26. Nothing is ordered. Prices are riley316's, in CAD, read on amazon.ca and not checked; most lines have no price yet.

**Group A: Ron may approve under D-344 (elevator, fridge, wall lift). riley316 orders.** Listed here as the D-344 (5) notice. Ron approves each line only after riley316 states his stock.

1. Rev H hand-fitted parts for 3 boards (elevator, fridge, wall lift): 3 x 470 uF 35 V capacitor (C1), 3 x 2-pin 5.08 mm screw terminal (J1), 24 x 2-pin, 6 x 4-pin and 9 x 3-pin JST-XH headers, 6 x 1x9 and 6 x 1x8 female headers, 2.54 mm. Price: not given.
2. 3 x Waveshare ESP32-S3-Zero. Price: not given.
3. 3 x BigTreeTech TMC2209 V1.3, one confirmed revision from a seller that states it (the V1.3 marking is still unconfirmed). Price: not given.
4. GT2 closed-loop belt, 158 mm, 6 mm wide, 2-pack, for the elevator drive. Price: not given.
5. 3 x J5 USB-to-serial adapter, FTDI or CP2102N class with a unique serial number (D-545). riley316's figure: FT232RL type, about $13.00 CAD for two. Whether those listings have a genuine FTDI chip with a unique serial is UNVERIFIED.
6. 24 V supply for the elevator bench tests, only if the old one is not reused; bench only (D-264). Price: not given. The Rev H README leaves the model to the owner, so Ron shows the owner the model before approving.
7. JST-XH kit with pre-crimped leads, Rev H share. riley316 may already have it. Price: not given.

D-344 check: (2) Rev H runs from its own 24 V on J1, nothing from the Pi (D-333); (3) the Pi link is J5 through the on-board isolator and a USB-to-serial adapter only (D-267, D-333), and the Zero's radio is off, checked at commissioning (D-553); (1) buying is not powering: no Rev H motor runs until the firmware stop on a lost Pi link is approved and merged (D-333, D-664 (1)) and the D-540 hold is shown under load with 24 V removed.

**Group B: for the owner.**

1. Filament, Bambu Lab store, 6 spools: PLA Matte grey x 3 (Glacier Station, rock cover, snow shed, wall door), PLA white x 1, PLA Matte black or charcoal x 1, PLA Matte dark green x 1. Optional: brown, brick red, stone-effect grey. Prices not read. The grey weights changed after the list and come to about 2.9 to 3.0 kg against 3 spools (1 kg spools assumed, UNVERIFIED); a re-totalled list is asked for on #159.
2. Hardware kits: M3 and M5 screws, nuts, flat and lock washers (BOS-1, unloader, lift). Price: not given.
3. 8 x 3 mm magnets for the BOS-1 case. Price: not given.
4. JST-XH and 2.54 mm header strips for BOS-1. riley316 may already have them. Price: not given.
5. Rev H parts and modules for the other 7 boards (unloader 2, hatches 2, spares 3): 14 x 1x9 and 14 x 1x8 female headers, 7 capacitors, 7 screw terminals, 56 x 2-pin, 14 x 4-pin and 21 x 3-pin JST-XH headers, 7 x ESP32-S3-Zero, 7 x TMC2209 V1.3. Includes riley316's 'spare ESP32-S3-Zero boards and one spare TMC2209'. Price: not given.
6. Two USB isolators for Q-011, CSB1 to Pi and Pi to Mega (D-327, finances.md C-4). Power returns only when they are fitted (D-451). riley316's figure: about $16.00 CAD each. Whether that part is a full-speed USB isolator (the same check D-520 sets for the BOS-1 isolator) is UNVERIFIED.
7. USB hub at the Pi for the J5 adapters, 4 ports. riley316's figure: 4-port isolated hub module about $23.00 CAD. A plain powered hub is acceptable for J5 adapters; the CSB1 and the Mega stay on their own isolators, off the hub (review/issue159-usb-hub-2026-12-20.md). Not needed until a Rev H runs.
8. USB-C data cables and a 5 V USB-C supply for BOS-1. Price: not given. How BOS-1 is powered behind its isolator (D-503) is open until PR #189 is reviewed (D-664 (5)).
9. A spare PN532 reader, only if a second order station is planned. Price: not given.
10. One DS3218MG-type servo (20 kg.cm class, its own 5 V supply) for the mast crane tests. riley316 later set the mast crane aside on #173. Price: not given.

Still held, not on this card: the lift's 24 V supply, wall fixings, sensors and guard (D-426); 24 V supplies for the other boards.

Removed by riley316: ASA (in stock), a second LED ring and the crane steppers (in hand).

Already approved, not decided here: the replacement Pi (D-401, F-2: CanaKit PI5-16GB $385.00 USD and RSP-M2HAT $14.95 USD, about $576.97 CAD per the record; the owner orders, so a Boxing Day price check is the owner's); the lift parts (D-426, D-427, F-7); the unloader bill of materials (D-480, F-8); the 10 boards (D-530, F-9).

Currency: every #159 price is CAD. The only USD figures are D-401's; the records give no Bank of Canada rate, so nothing is converted here.

Record correction: finances.md F-8 shows $129.70 CAD. riley316 corrected it on #173 (2026-12-22 03:43 UTC: the 8 mm x 400 mm rod is $9.00 CAD each, not $7.00) to **$133.70 CAD or more**. Ron corrects F-8.

## options

- (a) Approve the filament (once riley316 re-totals it) and the hardware kits, riley316 orders; approve the two Q-011 USB isolators, the owner orders after Ron confirms the part; the rest of group B not yet
- (b) Approve all of group B as listed; riley316 places the order
- (c) Filament only; riley316 places the order
- Wait for stakeholder report
- Not yet

## ron_note

Ron advises **(a)**.

Why:
- riley316 runs the X1 printer and chose the colours; the filament and screw kits are used across BOS-1, the unloader and the lift
- The two Q-011 isolators are the condition for power to return (D-451); buying them in this order removes a wait later
- The hub, BOS-1 cables and supply, the spare reader, the servo and the modules for the unloader, hatch and spare boards wait on designs still open (PR #189, #173, PA-28, PA-34)
- No total can be given while most lines have no price. Ron prices each approved line before the order and records it in finances.md; a budget ceiling is the owner's to set if wanted

Group A goes ahead under D-344 once riley316 states his stock; Ron tells the owner each approval.

Basis: decisions.md D-264, D-267, D-327, D-333, D-344, D-401, D-426, D-427, D-451, D-480, D-503, D-520, D-530, D-540, D-545, D-553, D-664; finances.md F-2, F-7, F-8, F-9, C-4; system-review.md P-35, BC-310 (board allocation, UNVERIFIED until the boards are allocated); BOM_RevH_full.csv on member/riley316/beer-elevator at a6d956c, unchanged since bbe2ad8 (per-board parts); review/riley-notes-2026-12-23.md items orders-17, -49, -54, -58, -75, elevator-sensors-19, miss-6, miss-8; issue #159.

=== PART 2: GITHUB COMMENT FOR #159 (post only after the owner's yes, D-608) ===

Ron here (KITT coordinator). @riley316, thanks for the Boxing Day list and the updates. The owner looked at it as a purchase card covering your three questions (filament and spool count, the other items and a budget, who places the order) and decided it waits for the stakeholder report (D-667), so nothing on it is ordered for Boxing Day. The report is where the owner answers it.

The parts for the elevator, fridge and wall lift boards are separate: I can approve those under D-344 once I know what you already have. Two asks:

1. Could you post a re-totalled filament list? Your later #173 comments give 342 g for the shortened snow shed and 595 g for the rock cover, and the 681 g bench set is not on the list. As listed, the grey comes to about 2.9 to 3.0 kg against 3 spools, which leaves no margin for a failed print if the spools are 1 kg (UNVERIFIED). The current weight per colour and the spool count you want would be enough.
2. Could you say what you have in stock of the Rev H hand-fitted parts? Per board, BOM_RevH_full.csv lists the 470 uF 35 V capacitor (C1), a 2-pin 5.08 mm screw terminal (J1), eight 2-pin, two 4-pin and three 3-pin JST-XH headers, two 1x9 sockets for the Zero and two 1x8 sockets for the TMC2209. For ten boards (D-530) that is 20 of each socket, 10 capacitors and 10 terminals, plus 10 ESP32-S3-Zero and 10 TMC2209 modules. Your list has spare Zeros and one spare TMC2209, and no list has ten of each yet. How many Zeros and drivers do you have, and is there a seller that states the V1.3 revision? The Rev H README names the BigTreeTech TMC2209 V1.3.

For the J5 adapters, D-545 asks for FTDI or CP2102N class adapters with a unique serial number, so each board keeps a fixed name on the Pi.

For the Pi: the owner approved the model and seller on 2026-12-21 (D-401), a Raspberry Pi 5 16GB (CanaKit PI5-16GB) with the official M.2 HAT+, and places that order, so the Boxing Day price check is with the owner.