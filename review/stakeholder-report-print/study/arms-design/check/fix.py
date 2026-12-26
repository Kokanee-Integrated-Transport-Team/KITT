import io
O='C:/Users/Matthew/Ron/out-2026-12-24/'
def ed(p,L):
    s=io.open(O+p,encoding='utf-8').read()
    for a,b in L:
        assert s.count(a)==1,(p,s.count(a),a[:80]); s=s.replace(a,b)
    io.open(O+p,'w',encoding='utf-8',newline='\n').write(s); print(p,len(L))
ed('arms-design/barrier-arms-design.md',[
 ('| Dead rail in front of the arm | 0.375 m (15 in) |','| Dead rail in front of the arm | 0.55 m (22 in), **if** the section grows from 1.65 to 2.00 m (79 in), as all times in section 4 assume. At 1.65 m only 0.375 m (15 in) |'),
 ('| Needed without keep-alive (E) | beer train 0.34 m |','| Needed without keep-alive (E) | beer train, locomotive first 0.34 m; car first 0.49 to 0.52 m (BD 5.1) |'),
 ('| Margin (E), UNVERIFIED (T10) | 0.035 m (1.4 in) |','| Margin (E), UNVERIFIED (T10) | locomotive first 0.21 m (8 in); car first 0.03 to 0.06 m (1.2 to 2.4 in), in the worst case the arm is bent aside (BD 5.1) |'),
 ('**arms rise.** S1 and S2 were seen open before | dead rails: K-H open, S1 or S2 open |','**arms rise.** S1 and S2 were both seen open **after HOLD** | dead rails: K-H open, S1 or S2 open |'),
 ('**arms rise.** S1 and S2 were seen open before | dead rails: K-H open, both plate switches open |','**arms rise.** S1 and S2 were both seen open **after HOLD** | dead rails: K-H open, both plate switches open |'),
 ('S1 and S2 must both have been seen open in this visit. So','S1 and S2 must both have been seen open **after HOLD**. Before HOLD does not count: a cart that rises to its waiting place (S-WAIT, decided since) opens S1 once before the train comes. So'),
 ('Any single fault still leaves the rails dead.','**While the machine is in the path, any single fault still leaves the rails dead.** Checked with a model of the wires and a program that gives random orders (`check/interlock_result.txt`). One single fault is not covered by wire, early raise or not: an UP switch stuck closed lets the rails go live with that arm down, if the program misses it (section 7).'),
 ('| S1 and S2 seen open in this visit |','| S1 and S2 both seen open after HOLD |'),
 ('only after S1 and S2 were both seen open in this visit.','only after S1 and S2 were both seen open after HOLD.'),
 ('- **With the shorter lift stop of 20 s:**','- **With the 30 s stop now assumed for simulations:** arms down at 10.5 to 11.5 after the car is in place, raised from 19.5, up at 25.5 to 26.5, machine clear at 28.5 at the earliest. It fits.\n- **Can already waiting below the track (S-WAIT):** the same times. The arms do not depend on the cart.\n- **With the shorter lift stop of 20 s:**'),
 ("| 2 | Lengthen B's dead rails to 2.20 m (87 in)? | **Yes**, before track is laid |","| 2 | Lengthen the dead rails: B to 2.20 m (87 in), A to 2.00 m (79 in)? | **Yes, both**, before track is laid. At A it needs a scale drawing first. With 1.65 m at A a pushed car can reach the machine, so guard beams are needed there (BD 5.1) |"),
 ('not measured (T15); the lift boards must give the event 9 s before "clear"; no second person has checked this version yet.','not measured (T15); the lift boards must give the event 9 s before "clear".\n\n## 13. Second check of the third version\n\nA second checker, 2026-12-25. Files: `check/`. Paper and simulation only.\n\n- **Interlock:** the program was replaced by random orders, also a dead one. In 60 runs of 400 s for each place and each of 11 cases (no fault, or one fault) the rails were never live with the machine in the path. The model has no relay delays and does not cover the servo relay K-ARM or joined wires.\n- **Not covered by wire, as stated before:** an UP switch stuck closed. Rails live with that arm down, if the program misses it.\n- **Added time, stops of 30 s, new starts:** 128 single beers, first timing +4.2 s, **new timing 0.0 s, all in the same second as without arms.** Four orders at once, 128 beers: +0.7 s, one beer +90 s.\n- **Own monitor in 46 of these runs:** no train moved under an arm that was not up, none during loading or unloading, none on dead rails.\n- **The 0.0 s rest on a punctual notice from the lift.** With the raise ordered 6 s instead of 9 s before "clear": +0.2 s per beer on average, 1 s at most.\n- **Corrected:** dead rail in front of the arm at A (0.375 m belonged to the old section length); "seen open in this visit" is now "after HOLD"; the sentence on single faults.')])
ed('arms-design/changes-to-lift-design.md',[
 ('only if S1 and S2 were both seen open in this visit; rails stay dead','only if S1 and S2 were both seen open **after HOLD** (a cart that rises to S-WAIT before the train comes does not count); rails stay dead'),
 ('at the rail cut, 0.375 m (A) or 0.62 m (B) ahead of the arm †','at the rail cut, 0.55 m (A, with 2.00 m of dead rail) or 0.62 m (B, with 2.20 m) ahead of the arm †'),
 ('2 (section at B 2.20 m)','2 (sections: B 2.20 m, A 2.00 m)')])
ed('arms-design/sim/result.md',[
 ('No second person has checked it yet.','A second checker repeated it with stops of 30 s and new starts (last row, `../check/`).'),
 ('| Phases 1 and 2, both ways round |','| **One order, lift stop 30 s, second check** | 128 | +4.2 s | **0.0 s** | 100 % | not counted |\n| Four orders at once, lift stop 30 s, second check | 128 | not run | +0.7 s, one beer +90 s | 90 % | not counted |\n| Phases 1 and 2, both ways round |')])
s=io.open(O+'arms-design/sim/result.md',encoding='utf-8').read().replace('new starts (last row,','new starts (rows "second check",'); io.open(O+'arms-design/sim/result.md','w',encoding='utf-8',newline='\n').write(s)
ed('report/draft/new-pages/45-arms_draw.py',[
 ("R = [('One order, base stop, 45 s', '256', '+4.2 s', '0.0 s'),","R = [('One order, stop 45 s', '256', '+4.2 s', '0.0 s'), ('One order, stop 30 s (now assumed)', '128', '+4.2 s', '0.0 s'),"),
 ("('One order, short stop, 20 or 26 s',","('One order, stop 20 or 26 s',"),
 ('256, 128 and 256 beers','256, 128, 128 and 256 beers'),
 ('Only after both lift switches have opened in the same visit.','Only after both lift switches have opened since the train stopped.'),
 ('with both arms up and the lift clear\'','with both arms up and the lift clear. An arm|switch stuck closed is found by program only\'')])
ed('layout-study/pages/draw.py',[
 ("'The beer train shares one track with two long trains. They can pass each other only at a siding.'","'The beer trains share one track with two long trains. They can pass each other only at a siding.'"),
 ("and passenger, 4.9 m (16 ft). One runs while the other rests.'","and passenger, 4.9 m (16 ft), from Phase 3. Then one runs while the other rests.'"),
 ("'Phase 2 is slightly slower because the freight train grows from 1.8 to 5.1 m (6 to 17 ft).',f'Half of the Phase 3 beers go to the offices (D), in {bp(\"p3_to_D_min\")} min, because a loaded train already waits there.'","'From Phase 2 the freight train is longer: 5.1 m (17 ft) instead of 1.8 m (6 ft).',f'Phase 3: half of the beers go to the offices (D), in {bp(\"p3_to_D_min\")} min. The {hu(LY[\"p3\"][\"never_wait\"][\"value\"])} of 100 counts B and D together; for B alone it is {hu(BP[\"p3_to_B_never_wait\"][\"value\"])}.'")])
