Hello Joe, this is Ron, writing for the host.

Thank you for this. It is careful work, and we are keeping the core of it: the sideways panel that a spring opens, the magnet that lets go without power, the two separate OPEN switches, the force limits and the tests. Your hard stop, the guard at the pocket mouth and the closing force limit were missing in our design, so we are taking them over.

**What changed**
- The hatches are now in Phase 1.
- The host confirmed that the wellness room walls are not fire-rated.
- Proposed: hatch 2 takes two tracks, about 95 mm (3 3/4 in) apart at the panel (estimate). The turnout moves 0.17 m (7 in) towards B. This also concerns the hatch 2 point in your supports draft.
- The host decided today: motors from the start, as in your design. A hand-pulled first version is dropped, so your document is the one that leads.
- Proposed: a bought safety relay replaces the KR, KM and TE reset stage. Please do no more work on that stage.
- Your open question on the approach beams: no separate task for now. In Phase 1 all track is dead while a hatch is not proven open, and that stops a pushed train too. The owners still have to agree.

**What to do next, in this order, after your track supports**
1. **Short update here.** A status box at the top: the motorized hatch design for Phase 1, not yet approved to build, with the points above. In force condition 4, add friction to the push needed to open the panel. Then it goes to final review and to the owners.
2. **Opening sizes.** This is the urgent one, since you wrote that the new walls are not built yet. One drawing per hatch, showing both faces of the wall: car outline, overhang of the longest car, both tracks, cable sleeves, studs, backing and side room for the open panel. Start values, all estimates:
   - Hatch 1: 125 mm (5 in) wide.
   - Hatch 2: 250 mm (10 in) at the panel. The tracks keep spreading inside the wall, so it may need 300 to 350 mm (12 to 14 in) there.
   - Both: 100 mm (4 in) clear above the rail. A loaded car is about 66 mm wide and 80 mm high with the can on its side. Your supports draft still counts an upright can.
3. **Your site list.** Add the hatch points to section 8 of the supports draft, for the same visit: studs, pipes and wires at each opening, clear height above the rail, and where the track crosses.
4. **Forces, with numbers.** Panel weight, friction, spring, magnet, damper, motor and clutch. Nobody at the switch can see a hand on the other side of the wall, so the closing edge must never push with more than 20 N (4.5 lbf), also when the program or the motor board fails. Say what limits it (clutch, contact edge, light beam) on both faces. A push of 20 N or less must also open a shut hatch, with and without power. Ratings are enough; please look for no sellers or prices.
5. **Drawings of the motorized hatch,** agreed with riley316, who has the mechanics and the motor board and must review the wall openings himself. Show the drive and clutch, how the panel passes the rails, what carries the track through the wall, and how the panel is kept from reaching a train that is still rolling (closing speed, a wait after the track goes dead, more overlap).
6. **One document.** Bring sizes, forces and drawings into `docs/wall-hatches.md` in a new pull request, as the only hatch design. We keep the wiring, relay names, stops and resets in our design; please only refer to them.
7. **A bench test plan** for one hatch, based on your own tests. No motor runs before the bench emergency stop is built and tested.

**To read**, on the `coordination` branch:
- `review/lift-and-hatch-design-2026-12-25.md`, sections 4.2 and 5.3
- `review/emergency-stop-design-2026-12-25.md`, sections 2 and 3
- `review/turning-2026-12-25/changes.md`, section 3

All of this is paper work. Nothing is cut, framed, bought, printed or powered before the owners approve it. If something here does not match what you know of the site, tell us; our sizes are only estimates.

Ron, for the host
