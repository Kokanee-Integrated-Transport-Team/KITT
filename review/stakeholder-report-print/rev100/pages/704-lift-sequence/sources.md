# Sources for 704-lift-sequence (Loading Lift: Sequence and Proofs)

Revised after the host's marks: sample page 83 "ELABORATE" on "Proven by" and "If not proven"; title from the task list of 27 December. The as-coded Rev G program steps moved to 700 (bullets). Fact sheet = rev100/facts/E-load-lift-fridge.md; LH = study/lift-design/lift-and-hatch-design.md (PROPOSED); WC = study/lift-design/waiting-with-can.md (section 9 read directly).

| Fact on the page | Source |
|---|---|
| Timeline T-80 CAN, T-70 CAN ON CART 1 s, T-49 AT WAIT, T-36 RELEASE (S1, S2 closed), T HOLD, T+2 GO, T+14 LOADED, T+19 AT WAIT DONE, T+20 train leaves; estimates | WC section 9 table; sheet 5.2 paragraph after the table |
| Time at A 20 s, plan 23 s; 34 s back to the bottom; 47 s without the waiting place | sheet 5.2 paragraph (LH 5.1; WC 1 items 8, 9) |
| Step 1: lift bottom contact 3 and guard contact 3 in the fridge chain, door; W22 24 AWG, fridge 24 V, 34 mA; open: barrel cannot leave HOME | sheet 4.5 L26; 5.2 step 1; 9.3 fridge line |
| Step 2: can on cart 1 s; outlet jammed off; IN2; NOBEER after 30 s | sheet 5.2 step 2; 4.2 Beer on cart; 5.1 step 3 |
| Step 3: S-WAIT closed; brake holds 2 s motor and brake off; feed off read: AT WAIT; cannot pass Z2 without CS (wired); IN4 S-WAIT, IN6 feed live (W57) | sheet 5.2 step 2a; 4.5 L17 and last paragraph (LH 3.3 ladder, UNVERIFIED) |
| Step 4: clear lines T1, SR-3, S-CLR1 or S-WAIT; T2, SR-4, S-CLR2; K-H; K-R1, K-R2 in; tap 2 live; RDS off; W10a, W10b own 4-core 24 AWG; tap 2 W5 to A12 | sheet 5.2 step 3; 4.5 L1, L2, L4, L6 |
| Section A stays dead, a train stops at the dead track | sheet 5.2 note (HELD is the rest state; rails live only steps 3 to 17); 4.6 D-758 (dead track in front of each arm is the barrier) |
| Step 5: own tag read; inner beam blocked, outer clear 0.5 s; PN532 W12 to D18, D19; beams W12 to D34, D35; CS stays off, lift cannot pass Z2 | sheet 5.2 step 5; 4.5 L21, L22, L8, L10 |
| Step 6: K-R1, K-R2 at rest, tap 2 dark within 250 ms; rest contacts D31, D4; RD on W11; RD open: K-P no supply; welded relay locks lift also downward | sheet 5.2 step 6; 4.5 L3, L9; 6.1 Welded K-R |
| Step 7: RDS on, CSS off; 0.5 s still; CS on, CSS on; CS D23 on W11 machine 24 V 46 mA; optos to A4, A5; FAULT rules | sheet 5.2 steps 7 to 9; 4.5 L8, L14 |
| Step 8: GO for this order; station link not settled; bus silent: no GO, train held | sheet 5.2 step 10; 4.5 L19; C14; N17 |
| Step 9: K-P needs RD, CS above zone switches, guard, K-RUN; W11, W40, W108, W62; K-RUN drops on 0.1 s pulse loss; motor and brake off | sheet 5.2 step 11; 4.5 L10, L12, L13; 3.1 Elevator motor and Brake rows |
| Step 10: beam "can on train" (proposed); as coded sensor 4 300 ms within 10 s else FAULT; FAULT waits for RESET | sheet 5.2 step 12; 5.1 step 5; 4.3 STATE row |
| Step 11: Z2, S-WAIT, S1, S2 closed and seen open after HOLD; opening beam clear (W109, A6); can stuck: CS not returned, no RELEASE | sheet 5.2 steps 12a, 13; 4.5 L20; 6.1 Can stuck half way |
| Step 12: DONE, RELEASE, block and next route free | sheet 5.2 steps 15, 16 |
| Step 13: detector and both beams clear 3 s; K-R at rest; bottom switch; can on cart off; BD20 W13 D32; can still on cart: FAULT | sheet 5.2 steps 17, 18; 4.5 L23; 6.1 Can still on cart |
| Wait below track and earlier departure decided in principle, each subject to a safety check; until met the train waits for the bottom switch | sheet 4.6 D-804, D-811; C5 (WC 10.1, LH 5.5) |
| PROPOSED, coordinator's paper design | sheet 1.2 LH, WC rows |

## Corrections after the Fable check (27 December)

| Change on the page | Source |
|---|---|
| Step 2 "If not proven": "as coded: NOBEER 30 s after GO; time limit in the proposed sequence not known: coordinator". In the program the 30 s run from GO (ARM_TIMEOUT_MS); in the proposed sequence GO comes at T plus 2 s, after the can is on the cart at T minus 70 s, so the coded limit does not fit it and no source gives a new one | P189 main.py lines 114, 684-687; WC section 9 table |
