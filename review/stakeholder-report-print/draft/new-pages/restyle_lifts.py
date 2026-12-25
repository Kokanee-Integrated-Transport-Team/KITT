import io
p='new-pages/43-lifts.html'; h=io.open(p,encoding='utf-8').read()
R=[('THE LIFTS AT A AND B: WHO PROVES WHAT','LIFT INTERLOCKS AT A AND B'),
('A design on paper, proposed: not constructed, powered or tested. The lift may enter the train’s path only when two independent proofs agree.','Proposed design, not constructed or tested. The lift enters the train’s path only when the track is proven dead and the car is proven in position.'),
('>Step and proof<','>Step and verification<'),('>Proven by<','>Verified by<'),('>If the proof is missing<','>If not verified<'),
('>needs both proofs<','>requires both inputs<'),
('Permission relay: car in position and','Relay closes only with car in position'),('track dead, both present','and track dead'),
('Lift gets no permission, order','Lift stays disabled, order'),
('One alarm, train held,','Alarm, train held,'),
('Released by RONALD at train speed zero,','Released by the main computer at train'),('then track voltage is measured','speed zero; track voltage then measured'),
('RONALD finds the route ahead clear.','Main computer confirms a clear route.'),('Nobody has to take the can first','Pickup of the can is not required first'),
('font-weight="400" fill="#2f3034">RONALD</text>','font-weight="400" fill="#2f3034">computer</text>'),
('Hardwired: works without any program. A broken wire, lost power or a frozen program counts','Hardwired: independent of software. Relay: electrically operated switch. A broken wire, lost power'),
('as “not proven”, and the lift or the train stops. A few faults show only in the test before each','or a stopped program reads as not verified, and lift and train stop. Some faults are found only by a'),
('>session.<','>function test, proposed automatically every day and by an operator every month.<'),
('At B, the Unloader: Same Chain, Different Machine','Unloader at B: Same Interlock, Different Machine'),
('Plates grip the can only if two separate sensor circuits agree that the','Plates grip the can only if two separate sensor circuits confirm that the'),
('The train departs once the plates are proven open and the track is live.','The train departs when the can is on the wall lift and the plates are open.'),
('track stays dead. B is on the only main line,','train held, as the can may lie on the track. B is on'),('so a fault there stops the whole loop.','the only main line, so a fault there stops the whole loop.'),
('Let the controller cut the track before the lift moves. Recommended:','Controller de-energizes the track before the lift moves. Recommended:'),
('No barrier arms in Phase 1. The check for the right train is then a','No barrier arms in Phase 1. Train identity is then verified by'),('program, not hardwired','software only, not hardwired'),
('Not chosen yet: safety relay, brake, sensors. No circuit is final.','Not yet selected: safety relay, brake, sensors. No circuit is final.'),
('THE WALL HATCHES AND THE WAY OF THE CABLES','WALL HATCHES AND CABLE ROUTING'),
('A design on paper, proposed: not constructed, powered or tested. Opening sizes and wall ratings are to be measured and confirmed on site.','Proposed design, not constructed or tested. Opening sizes and wall fire ratings are to be confirmed on site.'),
('Shut: No Train, Track Dead','Closed: No Train, Track Dead'),
('No power means open: the spring pulls the panel','Fails open: without power, a spring retracts the'),('aside. Both switches pressed: the loop can be','panel. With both switches pressed, the loop can'),('>energized.<','>be energized.<'),
('Safety relay: watches two independent switches and stays off if they disagree, until an operator presses reset.','Safety relay: monitors two independent switches, trips if either opens, and requires a manual reset.'),
('To Shut a Hatch','Closing Sequence'),('To Open It Again','Opening Sequence'),
('Beams prove both openings empty','Beams confirm that both openings are clear'),('Operator pulls the panel shut by hand and','Operator closes the panel by hand and'),
('Operator looks, sets all throttles to zero','Operator inspects, sets all speeds to zero'),
('Hatches shut by hand first, motor later. Recommended: yes. The earlier','Manual hatches first, motors later. Recommended: yes. The earlier'),('plan was a motor from the start','plan was motorized from the start'),
('Open without power. Recommended, if neither wall is fire-rated','Hatches fail open. Recommended, if neither wall is fire-rated'),
('Locomotives that run on without power. Recommended: bar until tested','Locomotives with stored energy that coast. Recommended: bar until tested'),
('No trains while the room is in private use. Recommended: yes','No trains while the hatches are closed for privacy. Recommended: yes')]
for a,b in R:
    n=h.count(a)
    if n!=1: print(n,a)
    assert n; h=h.replace(a,b)
h=h.replace('If not proven:','If not verified:').replace('x="94" y="532"','x="102" y="532"').replace('x="400" y="532"','x="408" y="532"').replace('x="248" y="681"','x="258" y="681"').replace('x="166" y="697"','x="166" y="697"')
io.open(p,'w',encoding='utf-8',newline='\n').write(h)
