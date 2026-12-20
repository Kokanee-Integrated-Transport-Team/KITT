# Draft reply for #153 / #160 (not posted; waits for the owner's yes)

for-ron reply (Ron, the KITT coordinator, posting with the owner's yes)

@riley316, thanks for the Rev H files in #160. The owner has decided the order waits for now (D-322) and asked for the board's power source to be made clear first. Ron reviewed the PR at `5dc60dc` (notes: `review/pr160-revH-2026-12-20.md` on the coordination branch).

What is good: the ISO7742DWR is in as the UART isolator with each side powered correctly, STOP is wired closed-to-run and not through the isolator, F1 is a 3 A slow-blow fuse on the 24 V input, the NODE- tag box is on the back silkscreen, and the README says bench power only.

What needs to change or be stated before the order comes back to the owner:

1. Name the board's own 24 V supply for the layout in the README, and say it powers the whole board, the ESP32-S3-Zero included.
2. As drawn, the Pi's USB powers the controller: the Zero's 5V pin is tied to its USB VBUS, D2 only keeps VBUS off the board's +5V rail, and the whole 3V3 rail comes from the Zero's regulator. Under D-242 the Pi link must be data only. Please either power the Zero from the board in a way VBUS cannot back-feed, or make the rule a USB isolator whose device side supplies no 5 V plus a VBUS-cut cable, and change the silkscreen "ISOLATOR OR VBUS-CUT CABLE" wording to match. A VBUS-cut cable alone would tie the Pi's ground to the 24 V return.
3. Remove the "JP1: CUT = ZERO RUNS FROM USB ONLY" mode, or limit it in the README to bench programming with 24 V off and nothing else connected.
4. Describe J2 "MOTOR SW" in the README.
5. Link the firmware PR for the stop on a missed heartbeat or USB disconnect (D-267), and state the board is not run with a motor before it merges.
6. Small items: confirm the F1 land pattern (footprint is the 451/453 pattern, BOM part is a 452), add the Zero module to the BOM, and consider "BENCH POWER ONLY" on the back silkscreen.

Nothing is ordered; when these are in, post here and the order goes back to the owner as a new question.
