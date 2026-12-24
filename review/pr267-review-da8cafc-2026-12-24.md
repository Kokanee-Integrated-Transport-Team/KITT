**Verdict (Ron XXIII, 21:04 UTC 2026-12-24 (14:04 Vancouver, UTC-7)): changes needed, one small revision.** 0 BLOCKING, 2 SHOULD, 3 MINOR. N267-4 is closed on its stated condition. The review below was written without a verdict, which was held for Ron.

**Ron's rulings:**

- **N267-10 stays SHOULD and must be fixed before approval,** because the whole closure of N267-4 rests on it. Preferred fix: variant (b), feed TE through the button's NC contact and KM's NC contact, so that TE cannot stay timed while KM is up or the button is held. It was modelled for fault cases only, so the author also traces the healthy start, press, close and open with it. TE's reset time and KM's release time are given as figures to be measured, with a margin. The supply dip and the repeated breaks are named as cases. H17 uses break lengths set from KM's measured release time, plus a dip.
- **N267-11:** add the result line and the limit, and say that "every case above" does not include it.
- **N267-12 to N267-14:** accepted as MINOR, in the same revision.
- One line that the hatches belong to phase 2 of the full-size layout now (D-712).

# Re-check of KITT PR #267 at da8cafc (revision 6) against the review at f44dc78

No pass or fail verdict is given here: it is held for Ron.

Scope: `docs/wall-hatches.md` only, head da8cafcf1128cf1ddfb6404dd4ee396cc747af5c, read with git from the board worktree (no checkout, no edit, nothing posted or pushed, no hardware). Diff f44dc786..da8cafcf read in full (135 lines added, 55 removed). Line numbers are of the head file (790 lines). Read in full at this head: the header and "Two-way running" (:6-40), 2.7 item 2 (:326-436), section 3 item 4 (:535-612), every H and S row in the diff, the section 6 rows in the diff. The rest was skimmed by search only.

Counts: 0 BLOCKING, 2 SHOULD, 3 MINOR new (N267-10 to N267-14). N267-4: closed as ruled, on one stated condition (below). N267-5, 7, 8: closed. N267-6: closed as asked, but the way it was applied leaves part of H16, H17 and S4 unable to run (N267-12). N267-9: closed in the note; PR description not read.

Method: the reset stage was written as equations and stepped by hand, then in an adapted copy of the last review's model. Model: `%USERPROFILE%/Ron/out-2026-12-23/pr267-sim/te_sim.py` (patches `reset_stage_sim.py` at run time), output `%USERPROFILE%/Ron/out-2026-12-23/pr267-sim/te_sim_out.txt`. All times and voltage levels in it are placeholders, not measurements.

Circuit as read at this head:

```
CH       = safety supply . OPEN-A . OPEN-B . not CLOSED . request-stage NC            (:329-331)
N0       = CH . K4a NC . K4b NC                                                       (:338-340)
TE       = on-delay (about 1 s) fed from N0; restarts from zero when N0 has been dead (:341-348)
KR coil  = N0 . ( TE . button NC . KM NC   or   KR seal-in )                          (:349-351)
N_x      = CH . button NO_x      x = a (K4a), b (K4b), r (run-out clear)              (:354-356)
KM coil  = N_a or N_b or N_r     three diodes                                         (:359-361)
K4x coil = CH . K4x seal-in   or   N_x . KM NO_x . KR NO_x                            (:356-357)
clear    = N_r . KM NO_r . KR NO_r                                                    (:357-358)
lamp     = a spare KR NO contact                                                      (:351-353)
KR drops out with a delay of tens of ms                                               (:364-367)
```

## Part 1. N267-4

**Status: closed as ruled, conditional on TE's reset requirement.** The fix Ron accepted is in the note as drawn: KR's enable is an on-delay TE fed from KR's own feed point N0, the OPEN hold-off is out of KR's chain (:347-348), the three sentences are rewritten (:334-337, :371-375, :383-400), :432-436 now says a Rev H reset restarts TE, H17 runs cases (a) to (d) with a lead on one NO contact, and H3 has a lamp check. The claim is no longer "can never": it is tied to a trace and to the sentence "This holds only while TE restarts on every break that drops KM, as specified" (:400).

What the model shows with TE as the note specifies it (TE at zero after a 3 ms dead time, KM's NC closing about 4 ms after its feed is lost):

- 344 runs: each button NO contact welded in turn (a, b, r) and the taped button with its NC bridged, against 43 events (refused start then CLOSE dropped; trip with CLOSE held 2 s at OPEN; Rev H reset 30 ms after an accepted edge; a 3 ms CLOSE glitch; close and open; e-stop; 24 V loss 2 s; K4a then K4b dropping alone; close and open then e-stop; close and open then refused start; chain breaks and supply breaks of 1, 2, 3, 4, 5, 7, 10, 20, 50, 200 and 2000 ms with K4 on and with K4 off and TE run), with both KR delay types (capacitor across the coil; slow release only after a full pick-up). **0 runs** with a K4 pick-up or a run-out latch clear with no press.
- By hand the same result: KM is fed from CH and TE from N0 = CH and the two K4 NC contacts, so every opening of KM's chain feed is an opening of N0. KM cannot lose its chain feed while N0 stays alive. A K4 relay dropping alone leaves N0 dead at the other relay's NC contact; when the second drops, N0 has been dead since the reset and TE starts from zero with KM held in by the weld.
- KR's seal-in bridges TE, the button NC and KM's NC only after KR has picked up, and KR can pick up only with KM at rest after a whole delay. It does hold KR through a chain break shorter than KR's own drop-out delay (model: 5 and 20 ms breaks with a 40 ms delay, KR does not drop). With no weld present that is harmless; it matters for H17's pass text (N267-13).
- Normal use: a normal cycle works (lamp 1007 ms after the supply and 1 s after each reopening); a press during the delay, held past it, needs a release and a second press; a one-sided pick-up leaves the lamp off, a second press does nothing, and an e-stop press and release, the lamp and one press recover both relays and clear the latch. No deadlock found. KR is at rest before the timer's start check as before.
- The run-out latch clears only on the same paths as K4 (contact r); no clear with no press in the 344 runs.

Where the closure is conditional, or the text is wider than the trace: see N267-10 and N267-11. With TE as specified and one make or break at a time, I found no sentence in 2.7 item 2 that the circuit contradicts.

Questions asked, in short:

- **KM's feed against N0.** KM cannot drop through the chain without N0 going dead. KM can drop in three ways that the TE requirement, as worded, does not cover: a supply dip, a train of short breaks, and the held contact's own branch opening (N267-10, N267-11).
- **"Its store empties faster than KM can drop out."** It is stated as a requirement (:341-344), marked UNVERIFIED, listed in section 6 (:778), and named as the condition of the result (:400). It has no figure and H17 does not measure it. If it is false the race of N267-4 is back: model, TE keeping its state through dead times up to 10 ms, 28 of 344 runs end with a K4 pick-up or latch clear with no press (chain or supply breaks of 4 to 10 ms with K4 off and TE run).
- **TE's own faults.** Output stuck on: listed as latent (:409-410); model, K4a up with a welded contact in all three events tried (capacitor-type delay). Delay shorter than KM's pick-up: model, K4a up at 2 ms, none at 30 ms; not in the latent list, H17 records the delay but has no pass figure. Never times out: lamp never lights, reset dead, safe; stated (:420-422). A welded output contact is the stuck-on case.
- **Trace list.** It names every contact I could find in KR's and KM's feeds. It has no result line for one branch it names (N267-11), and the supply level is not a contact and is absent (N267-10).
- **Would H3, H16 and H17 fail with TE timed from OPEN?** H3: only if CLOSE is held until the panel has been back at OPEN for longer than the hold-off, which the row does not say (model: lamp 12 ms after CLOSE is dropped against 1011 ms when held 2 s; 948 ms against 1011 ms when dropped 100 ms after the trip). H16: no; the tape holds the NC contact open under either timing. H17 with the lead: cases (a), (c) and (d) fail only when KR wins the race (model with TE timed from OPEN: 60 of 344 runs). H17 with no lead: the lamp timing after a 200 ms or 2 s break is a sure catch (8 ms against 1007 ms), and after (a) to (c) too if they are repeated with no lead, which the row does not clearly ask (N267-13).

## Part 2. Earlier findings

- **N267-5: closed.** H5 (:695) now presses with the accepted CLOSE held (lamp off, nothing happens), drops CLOSE, waits for the lamp, presses (latch clears, K4 picks up, nothing starts), then a fresh edge after the hold-off. Line 566 reads "with OPEN proven and no accepted CLOSE request held". Both as the record asked.
- **N267-6: closed as asked; one side effect is a new finding.** Order is now close and open, run-out, e-stop, 24 V; the latch is shown set by a fresh edge not starting the timer (IN4); leads are fitted only with the e-stop pressed; the four N267-4 cases, KM held in and the NC-bridged tape case are added; KM has an indicator. Applying "e-stop pressed" to the tape and to every lead makes the first steps impossible (N267-12).
- **N267-7: closed.** "A press made once the ready lamp has lit" (:334), "the release is a condition seen before it, not part of it" (:363-364), armed window and enclosure (:404-407), latent faults with an interval the owner sets (:402-413), direct-opening NC asked (:414-415, :779), TE in section 6 (:778), both reasons for KR's delay (:365-367). The armed window is a little wider than stated (N267-11).
- **N267-8: closed.** Ready lamp through a spare KR NO contact (the record said across the coil; the reason given at :352 is sound), the three healthy cases where a press does nothing (:417-419), the recovery from a one-sided pick-up (:419-420), when a dark lamp is a fault (:420-423), H8 extended (:698). Model agrees with the recovery.
- **N267-9: closed in the note.** The header names revision 6 and both review sections (:9-14). The PR description was not read.

## New findings

### N267-10 (SHOULD) docs/wall-hatches.md:341-348, :388-392, :399-400, :408-410, :778; H17 :707

- **Problem.** The whole N267-4 closure rests on one timing relation between two unverified parts: TE must be back at zero before KM's NC contact can close. The note states it only in words and only for "N0 dead". Four gaps:
  1. No figure. "Faster than KM can drop out" needs TE's reset time and KM's shortest release time as measured numbers with a margin. From memory, UNVERIFIED: a small relay releases in roughly 5 to 20 ms and an ordinary timer module needs tens of ms to recover, so an off-the-shelf on-delay may not meet it.
  2. Supply dips. A dip is not a break. If the 24 V sags to a level where KM releases but TE keeps its state, KM and KR are fed together when the level returns, with TE already run. Model (welded contact a, K4 off, dip to 50 %, KM releasing below 60 %): K4a picks up with no press for dips of 20, 300 and 3000 ms with a capacitor-type KR delay; none with the other delay type; none when TE resets below 85 %. The trace lists the 24 V only as a loss (:385-386) and H17 has a loss and return only.
  3. Repeated short breaks. The requirement is per break ("any break long enough to drop KM"). A chattering chain contact can release KM with no single break long enough to reset TE. Model, TE as specified, 2 ms on and 2 ms off for 2 s: K4a picks up when the chatter ends. The armature model is crude, so this shows the text leaves the result open, not what real parts do.
  4. H17 (d) uses 5, 20 and 200 ms and 2 s. The breaks that matter are the ones just longer than KM's release time; fixed values can pass on both sides of them. The latent-fault note says a TE that does not restart on a short break shows in H17 by "the ready lamp lighting at once" (:409-410); with the lead on it shows only if KM released during that break.
- **Evidence.** Model sections 1 to 4: TE keeping its state through dead times up to 10 ms gives 28 of 344 runs with a pick-up; the table of reset time against break length fails exactly where the break is at least KM's release time and no longer than TE's retention.
- **Fix.** Either (a) write the requirement as figures and test it: TE at zero within X ms of N0 falling below a threshold, X at most half of KM's measured shortest release time; the threshold above KM's must-operate voltage, so TE can time only while KM is able to pick up; no state kept across a break of any length. In H17, measure KM's release time and TE's reset time, sweep the timed break in small steps from 1 ms to twice KM's release time with the lead on, and add a chatter step and a supply dip step (level held below KM's release for longer than TE, then restored). Or (b) make it structural: feed TE through the button's NC contact and KM's NC contact, so TE is held at zero for as long as KM is in. Model with that variant: no pick-up for TE keeping its state up to 300 ms, none in any chatter case, none in the 344 runs; only a dip longer than TE still gets through, and the voltage threshold of (a) closes that. Variant (b) was stepped only for the fault cases, not for normal use, and needs its own trace.
- **Severity note for Ron.** Rated SHOULD because the note states the condition and marks the part UNVERIFIED. If :334-336 ("A reset counts only as a press made once the ready lamp has lit") is read as unconditional, the dip case contradicts it in the same way N267-4 did at f44dc78.

### N267-11 (SHOULD) docs/wall-hatches.md:383-400, :404-407

- **Problem.** The trace says it covers "every contact that can open and remake KR's or KM's feed" and names "the welded contact with its diode" as part of KM's feed (:384-385), but gives no result for that branch. The result is not the safe one. With a contact held closed and K4 off, TE has long run and only KM's NC contact holds KR off. If the held branch opens for longer than KM's release plus KR's pick-up and closes again, KR arms in that gap and the re-closure is taken as a press: that K4 picks up alone, or the run-out latch clears, with no actuator movement. Ways there: a sticking contact that lets go and makes again, a lead short that comes and goes, or a welded contact with an intermittent diode joint (two conditions).
- **Evidence.** Model section 5, contact a, K4 off, TE run: K4a picks up for every open time tried from 5 ms to 1100 ms. The armed-window text (:404-407) says a short arising while the lamp is lit counts as a press; it does not say that the window opens within tens of ms of a held contact letting go, with no lamp seen by anyone.
- **Fix.** Add the result line to the trace and the case to the limits, and say that "every case above" does not include it. Variant (b) of N267-10 narrows it: the contact must then stay open for a whole TE delay before its closing counts (model: no pick-up up to 900 ms, pick-up at 1100 ms).

### N267-12 (MINOR) docs/wall-hatches.md:706 (H16), :707 (H17), :711 (S4)

- **Problem.** The tape (H16, S4) and the lead (H17, S4) are fitted with the e-stop pressed. On release the run-out latch comes up set (:304-306, :568), and with the tape or lead on it cannot be reset, because KR never arms. The timer arms only with the run-out latch clear (:551-553). So H16's "a full close and open" and "a timer run-out", H17's "a close and open" and case (b) "trip a curtain mid-close" cannot run as written. This is the order defect of N267-6 item 1 in a new form. S4's added cycles start with K4 already off from the e-stop, so "K4a and K4b stay off" shows nothing about a close.
- **Evidence.** Model section 9: tape or lead present from before the supply returns, CLOSE edge accepted, start check fails on the run-out latch, K4 off throughout. H17 (a), (c) and (d) do run, and they are the cases that matter for N267-4. What is lost is the case the last review accepted in its table rows 5 and 9: a button held, or a contact welded, from a valid press with K4 live, through a real close and open and a run-out.
- **Fix.** H16: tape the button at a valid press with the lamp lit (K4 picks up once; that press is a person's reset), then close and open, run-out, e-stop, 24 V; pass is one pick-up at the taping press and none after. H17 and S4: fit an open test switch across the NO contact with the e-stop pressed, reset normally, and close the switch only while K4a and K4b are both in and the lamp is off (KR is at rest then, so the switch only picks up KM). Keep the fit-under-e-stop sequence as a separate power-up case.

### N267-13 (MINOR) docs/wall-hatches.md:707 (H17), :693 (H3)

- **Problem.**
  1. H17's last pass, "the lamp lights only after the full delay every time, including after a short break", cannot be met by a healthy circuit for breaks shorter than KR's drop-out delay: with no lead KR stays sealed through the break and the lamp does not go out (model: 5 and 20 ms, KR never drops; 200 ms and 2 s, KR drops and the lamp returns 1007 ms after the remake).
  2. "Record TE's delay from each chain completion" does not say that cases (a) to (c) are repeated with no lead. Those lamp timings are the sure way to tell TE timed from N0 from TE timed from OPEN.
  3. H3 does not say to hold CLOSE until the panel has been back at OPEN for longer than the hold-off before dropping it. Dropped earlier, H3 passes with either timing.
  4. No pass figure for TE's delay against KM's pick-up time ("at least ten times", :341), and a delay that is too short is not in the latent list. KM's indicator is across its coil (:353), so it shows the feed, not the armature or the NC contact, and "within milliseconds" cannot be read by eye.
- **Fix.** State the expected lamp result per break length (stays lit below KR's drop-out delay; out and back after a full delay above it). Repeat (a) to (c) with no lead and time the lamp. Add the hold to H3. Give the pass figure, measure KM's pick-up and release at its NC contact with a scope, and make "the ready lamp never lights" the pass for the lead cases.

### N267-14 (MINOR) docs/wall-hatches.md:351-353, :408-413, :657-658

- **Problem.** Small points of wording. Where the lamp's feed is taken from is not said (the load table at :276 lists the lamp, so it is on the safety 24 V; say so). A failed lamp is not in the latent list: the reset still works with a dark lamp, which teaches people to press without it. Section 3 item 8 still gives D-554 as the only reason for a cut-out on each side (:657-658), while the top paragraph now cites D-701.
- **Fix.** One line each.

## Other changes in the diff

- Load table (:275-276), section 6 (:771 KR 5 NO and 1 NC, :778 TE, KM's indicator, lamp, :779 direct-opening NC) and the K4 contact table (:600-606, unchanged, 3 NO and 3 NC) agree with 2.7 item 2. KR's five NO contacts are the seal-in, three paths and the lamp; its NC is the timer arm read-back. KM 3 NO and 1 NC. No pin is used by the stage.
- :306, :432-436, :566 and H5, H8 agree with the circuit. H8's recovery matches the model.
- Nothing accepted at f44dc78 was removed from the text. The KM-coil-disconnected and held-contact cases moved from H16 to H17. The only loss is the test coverage named in N267-12.
- Test count: rows H1 to H17 and S1 to S9 are present (:690-716), 26 as the author says. S8 and S9 were counted, not re-read.

## Part 3. Later decisions (follow-ups, not findings)

- **D-701, D-702.** Named. The header says both were read (:17). The "Two-way running" paragraph (:23-40) says the note is not the hatch train-hold design under D-701, withdraws the no-propelling rule, says K4 alone does not stop a pushed train, names D-702 (3)'s beam on each side and resistive wheelsets, says Rev H has no free input so the beams need their own relays and reset rule, and says each S test needs both sides and a cars-leading case. Item 10 (:675-679) and question 7 (:743-744) follow. I found no sentence that claims anything against either decision. Left as written for one direction and flagged by the paragraph, not redesigned: cut-out length and t_d (item 8, item 9, S2, S9), 2.8's one block on one side, the S rows. Follow-up: where the beams are designed (this note or its own task) is the author's open question to Ron; the reset stage review above will need repeating for the beams' own reset rule.
- **D-712.** Not named. A search of the head file for D-712, "phase 2" and "full-size" finds nothing, and the note claims nothing about which phase the hatches belong to. Follow-up: the next revision should name D-712 and say that the hatch work, 2.8's stand-in and the tests sit in phase 2, and extend the horizon line (:16-18), which reads up to D-680 plus D-701 and D-702.
- D-699 and D-703 are named as not applied (:39-40).

## Not checked

- No hardware, no test run. CI state and the PR description were not read. Nothing was posted.
- `decisions.md` was not opened in this pass: D-701, D-702 and D-712 are as the task and the last review describe them, not re-read. D-681 to D-700 and D-703 on were not read.
- Outside the passages listed under Scope the head file was searched, not read: 2.1 to 2.6, 2.8 and 2.9, section 3 items 1 to 3, 5 to 7 and 9, rows H1, H2, H4, H6, H7, H9 to H15, S5 to S9, and section 5 beyond question 7. The fixes for N267-1 to N267-3 were not re-verified.
- The model is logic with a crude armature (a linear position, pick-up 10 ms, release 5 ms, KR delay 40 ms, TE 1 s) and invented voltage levels. It has no coil physics, bounce, diode drops or sneak paths. Its results show what the text leaves open; they are not predictions for real parts. Variant (b) of N267-10 was run for fault cases only.
- Contact bounce was reasoned by hand only: bounce at a remake is far shorter than TE and cannot let KR in before KM.
- From memory, UNVERIFIED, no datasheet opened: relay release and timer recovery times; relay must-operate and release voltages; that a force-guided relay with 5 NO and 1 NC exists; that a three-NO button with a direct-opening NC exists.
- The author's checker pass and the intermediate commits were not reviewed.

Usage at the time of writing: 5-hour window 93 %, extra usage spent 0.23 (unchanged).
