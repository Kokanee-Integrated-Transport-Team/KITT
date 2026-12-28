import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

heads = ['Not known', 'Needed for']
rows = [
 'Host',
 ('On arrival: maker, mark, earthing and short behaviour of the 15 V supplies; booster identity, firmware', 'first power-on'),
 ('Arrival of the isolators; order of the replacement main computer and its supply', 'first power-on'),
 ('Breaker of wall circuit N17 and what else it feeds', 'mains loads'),
 ('BD20 count: 4 by invoice; 3 more decided, purchase not recorded', 'detector wiring'),
 ('Models of parts in hand: IR beam sensors ($55.17), servo controller, the 5 mm LEDs', 'use of the parts'),
 ('Peco model under each oval turnout; frog polarity of each, metered unpowered', 'turnout wiring'),
 ('Can size; loaded car height (80 or 137 mm); car length (225 or 200 mm); tallest locomotive', 'hatches, lifts, beams'),
 ('Rail height (planning value about 2.30 m), ceiling, studs and services at B', 'C-beam cut at B'),
 ('Place of the order station at B, its cable route (5 m limit); place of the stop pod', 'wiring at B'),
 'Lift designer',
 ('Loading lift motor type and current setting; height and travel as built', 'brake, stop wiring'),
 ('Brake part, ratings, mounting and the output that drives it', 'brake purchase'),
 ('24 V supply model and rating for each machine', 'supply purchase'),
 ('Rev H programs: loading lift (heartbeat, latched stop, no motion at power-up); both boards at B', 'any motor run'),
 ('Rev H production start and delivery; driver socket legs against 0.8 mm holes', 'board fit-up'),
 ('Switch types for limits, zones and the waiting place; two switches per Rev H input', 'lift wiring'),
 ('Car-in-position and can-on-car sensors at B; 11 and 7 signals against 5 inputs per board', 'station at B'),
 ('Spring that opens the plates; catch under the transfer; hand sensor at the wall lift', 'holding rule'),
 ('Allowed stop error at the lifts; whether 10 mm beams see coupler heads', 'stopping design'),
 ('Fridge cooling unit, refrigerant, mains connection, barrel hold, stalled-can sensor, relay box', 'fridge build'),
 ('Hatch door type, motor, belt, tensioner, magnet; how the panel passes the rails', 'hatch build'),
 ('Order station serial adapter, 5 V supply, user tag type', 'link to the main computer'),
 'Hatch designer',
 ('Headroom at hatch 1 (beam at 191 or 291 mm) and at hatch 2', 'hatch frames'),
 ('Studs, pipes, wires, ducts at each opening; track centres from walls and beams', 'framing'),
 ('Anchor for 4 kN pull, 2 kN shear at 60 mm depth; strut joint ratings; site seismic value', 'any drilling'),
 ('Pool table, lights and sprinkler heads under the leg of hatch 2 option 2a; access to beam 9', 'supports at hatch 2'),
 'Coordinator',
 ('Safety relay type, buttons, loop supply, 15 V sensing relays, status optos, damping parts', 'stop wiring'),
 ('Hatch motor card, close timer, motor wire and fuse; light curtain small enough; its supply', 'hatch wiring'),
 ('Phase 1 track feed: output for the loop; where RailSync and the node taps leave', 'track wiring'),
 ('Hut parts: coil transistor, resettable fuses, diode, plugs, tap fuse, timer values; relay mounting', 'hut build'),
 ('Whether a hut holds Mega, shield and plugs; node ids: 15 from four straps, about 20 needed', 'hut build'),
 ('Full-size 12 V: number and place of supplies, wire per hut, mains outlet of each', 'node power'),
 ('Swap section at the triangle and the wye, its output and its frog feed', 'reversing sections'),
 ('Main computer programs: card taps, broker, CAN reader, station bus', 'automated runs'),
 ('Station messages; train-side TRAIN OK and plates-home loop; rail cut at B', 'station at B'),
 ('Run-on and creep speed of each locomotive, with and without keep-alive', 'dead rail lengths'),
 ('Servo stall and travel time; switch force; whether the Peco spring holds the blade', 'hut bench test'),
 'Bench tests after power returns',
 ('BD20 hole size, supply current and release time', 'detector wiring'),
 ('Tag read range through cork and tie; 30 mm read zone at a lift; cross-reads; tag number length', 'reader places'),
 ('Locomotive currents; rail resistance; track voltage against supply voltage', 'trip current'),
]
body = '<style>.pp table{font-size:12.2px;line-height:1.2}.pp td{padding-top:1px;padding-bottom:1px}.pp td.k{font-weight:400}</style>' + table(heads, rows, (560, None))
foot = ('Items a builder needs. Hatch designer: anchor check and seismic value with a second engineer. Bench tests: the sources name a detection designer and bench steps, with no person assigned. '
        'Sources: section 8 of fact sheets A to H and their corrections.')
finish(__file__, port('Not Known: Who Finds Out', body, foot=foot))
