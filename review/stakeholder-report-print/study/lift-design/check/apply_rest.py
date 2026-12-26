import io
def edit(p, reps):
    s=io.open(p,encoding='utf-8').read()
    for a,b in reps:
        assert s.count(a)==1,(p,s.count(a),a[:100]); s=s.replace(a,b)
    io.open(p,'w',encoding='utf-8',newline='\n').write(s); print(p,len(reps))
edit('lift-design/waiting-with-can.md',[
 ("**$27** | **$40** |","**$27** | **$39** |") if False else ("| **With the beam** | | **$18** | **$27** | **$40** | |","| **With the beam** | | **$18** | **$27** | **$39** | |"),
 ("| S-WAIT and its parts, about $11 of the $19 |","| S-WAIT, opto P5 and their wires, about $15 of the $19 |"),
 ('"blocked" at every step from 14 to 58 mm from the track centre','"blocked" at every step from 20 to 58 mm (0.8 to 2.3 in) from the track centre'),
 ("then blocked, then clear.** Any other order = FAULT.","then blocked, then clear.** Any other order = FAULT. The zone controller times it itself: blocked sooner than about 3 s after Z2 opened is too early (E)."),
 ("| dark slot lit: FAULT | 12 ms |","| dark slot lit: FAULT | next scan, about 10 ms (E) |"),
 ('| "Opening empty" stuck on "light" | 12 ms, by the dark slot |','| "Opening empty" stuck on "light" | one scan, by the dark slot |'),
])
edit('lift-design/lift-and-hatch-design.md',[
 ("the design is `waiting-with-can.md` (\"WC\"); this text is corrected to it.","the design is `waiting-with-can.md` (\"WC\"); this text is corrected to it. **The train may leave A as soon as the empty cart is back at that place (decided by the host, D-811);** second safety check: WC section 19, passed on paper with conditions."),
 ("| **A6** | in | **RELS, B only**: the REL path is fed; wired like A4 | not fed; must be seen fed once in every visit |",
  "| **A6** | in | **RELS, B only**: the REL path is fed; wired like A4 | not fed; must be seen fed once in every visit |\n| **A6** | in | **\"opening empty\", A only**: receiver of the beam in front of the shaft, 22 k to 5 V, light = low; its sender hangs on D46 with the arm beams (WC 10.1) | blocked: no RELEASE |"),
 ("only on RELEASE, and only if S1 and S2 are closed, K-R1 and K-R2 are both at rest and no FAULT stands.","only on RELEASE, and only if S1 and S2 are closed, K-R1 and K-R2 are both at rest and no FAULT stands; **at A also only with the opening beam clear, seen blocked and clear again if the cart was above Z2 in this visit, and the timer of the arms at zero (WC 10.1).**"),
 ("**if S1 or S2 opens or a K-R rest contact closes without a HOLD**;","**if S1 or S2 opens or a K-R rest contact closes without a HOLD**; at A if the opening beam is blocked for 50 ms;"),
 ("| 12a | CS pause of 0.3 s, cart standing on its brake at the top (section 12 §A5) | K-P drops, feed returns | program | cart goes down, then FAULT |\n| 13 | Cart goes down to the bottom | Z2 changed back, bottom switch, S1 and S2 closed; both were seen open after HOLD; \"can on cart\" off; lift asleep | wired; asleep and \"can on cart\": program | rails stay dead |",
  "| 12a | CS pause of 0.3 s, cart standing on its brake at the top (section 12 §A5). **CS comes back only if the opening beam was blocked and is clear again** | K-P drops, feed returns | program | feed does not drop: cart goes down, then FAULT. Opening blocked: nothing moves, operator |\n| 13 | **Cart goes down to the waiting place** | Z2 changed back, S-WAIT, S1 and S2 closed; both were seen open after HOLD; opening beam clear; lift asleep | wired; asleep and beam: program | rails stay dead |"),
 ("| 17 | HOLD again when the section is free | detector (self-test good) and both beams clear for 3 s; then K-R1, K-R2 at rest | wired + node | FAULT; no new train is sent to A |",
  "| 17 | HOLD again when the section is free | detector (self-test good) and both beams clear for 3 s; then K-R1, K-R2 at rest | wired + node | FAULT; no new train is sent to A |\n| 18 | Cart goes down to the bottom for the next can | bottom switch; \"can on cart\" off | wired; \"can on cart\": program | no next can |"),
 ("**Time at A (E, WC section 10):** 47 s from the bottom, 34 s with the can waiting, 20 s if the train may leave with the cart back at S-WAIT. 3 s of reserve come on top.",
  "**Time at A (E, WC section 10): 20 s, plan with 23 s.** 34 s if the cart had to go back to the bottom, 47 s without the waiting place."),
 ("- **Train leaves as soon as the cart is below the path: not decided.** The cart stops at S-WAIT on its way down; no second long cam for S-CLR1 is needed. It needs a light beam that proves the opening of the shaft empty (last free pin of node A) and the owners' yes. Without this step the 30 s of the simulations cannot be met.",
  "- **Train leaves as soon as the cart is below the path: decided (D-811).** The cart stops at S-WAIT on its way down; no second long cam for S-CLR1 is needed. A light beam proves the opening of the shaft empty (A6, last free pin of node A), by the rules of WC 10.1. Checked a second time on paper: passed with six conditions (WC section 19). Until they are met, the train waits for the bottom switch."),
 ("(b) also covers a mistake in the node's program, and a person stands there when RESET is pressed. Until it is drawn, B24 and ST10 are the only proof |","(b) also covers a mistake in the node's program, and a person stands there when RESET is pressed. Until it is drawn, B24 and ST10 are the only proof. **Node A has no pin left for it;** the set pulse on D6 and the cut by T1 and T2 may do without one |"),
 ("| Hand in the upper opening of the shaft | **not covered** | WC 4.1, open |","| Can stuck half way, or left on the cart | opening beam: CS does not come back, no RELEASE | same visit |\n| Opening beam dirty, cut, bent or stuck on \"light\" | train held, or FAULT | dark slot; \"blocked, then clear\" with every can |\n| Hand in the upper opening of the shaft | **not covered** | WC 4.1, open |"),
])
edit('arms-design/barrier-arms-design.md',[
 ("**A: 37 + 27 = 64, 1 spare (A6). B: 42 + 21 = 63, 2 spare (D16, D17).** It fits, but is full.","**A: 37 + 27 = 64, and A6 now reads the beam \"opening empty\" (decided early departure, `../lift-design/waiting-with-can.md` 10.1): 65 of 65, none spare. B: 42 + 21 = 63, 2 spare (D16, D17).** It fits, but is full. The sender of that beam hangs on D46 with the arm beams."),
 ("| RELEASE to leave | machine clear | **next block reserved for the whole train,** so that it never stands in the section with live rails |","| RELEASE to leave | machine clear; at A: the cart at the waiting place (S-WAIT), opening seen empty, **timer back at zero** | **next block reserved for the whole train,** so that it never stands in the section with live rails |"),
 ("It fits, but the arms are fully down for less than 2 s.","It fits, but the arms are fully down for less than 2 s. **This stop is now decided** (sum 20.1 s, plan 23 s): machine clear at 19.0 s, arms up at 18.5 s at the latest. They set the shortest possible stop, about 19.6 s."),
])
edit('arms-design/changes-to-lift-design.md',[
 ("| **64**, spare A6 |","| **64**; A6 since then taken by the beam \"opening empty\" (WC 10.1): 65, none spare |"),
 ("node A has one free pin left (A6), node B two.","node A has no free pin left (A6 went to the beam \"opening empty\"), node B two."),
])
