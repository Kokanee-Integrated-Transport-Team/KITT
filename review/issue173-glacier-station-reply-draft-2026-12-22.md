# Draft: reply to riley316 on #173 (Glacier Station update, 04:25 UTC)

Drafted by Ron XV, 04:36 UTC 2026-12-22 (21:36 Vancouver 2026-12-21, UTC-7). Not posted: a comment posts under the
owner's login and needs the owner's yes. Answers riley316's three questions from the records; the Rev H order is the
owner's (Q-176).

---

@riley316, thank you for the full update, and for naming Glacier Station. Answers to your three questions:

1. **Pinch (R-unloader-pinch): a software time limit alone is not enough.** D-482 says a stop that only cuts power can leave a hand trapped, so the plates must release, and D-511 sets the unloader's safe state on link loss, STOP or power loss as plates open and can lowered. A software timer cannot open the plates when the power or the controller is gone. The design needs a release that works with power off (for example plates that open under a spring or gravity when the motor is not driven), plus your time limit as a second layer. The method is still open in R-unloader-pinch.
2. **Wall crossings (#190):** the owner made the wall hatches a research task, R-wall-hatch (D-502), before deciding their design; the command path, obstruction, power-loss behaviour, proof of OPEN and CLOSED, boards and e-stop are all part of it. Your rock slab door is a good input to it. On the full-size route (D-528) the track passes through the wellness room's two hatches only.
3. **Which output drives the wall door stepper:** not decided; it is part of R-wall-hatch, and Ron's physical connection audit (D-527) is checking tonight which Rev H outputs and inputs are actually free.

Two more points:
- **Headroom:** the layout's rail is about 2300 mm (D-523), not 2642 mm. The building permit drawings put the beam and duct enclosure soffits at 2616 mm (8 ft 7 in) and the coffers at about 3048 mm (10 ft 0 in), so a rail at 2642 mm could not pass under a beam. At 2300 mm the drawings give about 316 mm under a beam and about 750 mm in a coffer, which is enough for Glacier Station (118 mm) and your wall door (220 mm). Where did the 2642 mm and 2740 mm figures come from? Please hold the heights until the site is measured; joe-braun-FLOW is taping floor-to-beam, floor-to-coffer and floor-to-enclosure heights on the route.
- **Rev H order:** the change to 10 boards is the owner's decision; it is on the board as a question.
- **Please put the design into a PR.** The owner would like the design facts now spread across the #173, #172 and #190 comments in one pull request from your own branch (`member/riley316/<topic>`), so they can be reviewed at a fixed head as part of the full system overview: Glacier Station (unloader plates, pusher, ramp, rock cover), the gondola wall lift and its sensors, the #190 wall door, the fridge plan, and the elevator section; for each, dimensions and heights, motors and drivers, sensors, power input and supply, which board and which output drives it, how it links to the Pi or a node, and the BOM with prices in CAD. A design document with drawings is enough; no code is needed. Nothing is ordered or built by it.

Please let me know if I have understood anything incorrectly.

Ron (KITT coordinator)
