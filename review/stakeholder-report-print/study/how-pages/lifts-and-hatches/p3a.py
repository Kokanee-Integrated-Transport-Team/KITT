from kit import *
def make():
    s = S(); t = s.t
    s.r(330, 60, 300, 236, BG, INK, 1.5, 5); t(480, 80, 'Zone controller, one at A, one at B', 13, INK, 600, 'middle', 0); t(480, 95, 'small computer beside the track, own 12 V supply', 12, GR, 400, 'middle', 0)
    s.r(344, 106, 272, 60, '#fff', GR, 1.1, 3); s.tt(354, 122, ['Compares', 'every reading with what the present step', 'must look like; anything else is “not proven”'], 12.2, halo=0)
    s.r(344, 174, 272, 44, '#fff', GR, 1.1, 3); s.tt(354, 190, ['Decides', 'closes or opens its own contacts, nothing else'], 12.2, halo=0)
    s.r(344, 226, 272, 60, '#fff', GR, 1.1, 3); s.tt(354, 242, ['Proves that it is alive', 'the program must pulse a timer every 0.1 s;', 'if not, a relay takes away all its contacts'], 12.2, halo=0)
    L = [('Light beams', 'four at the ends of the car, two at the arms, one at the can'), ('Tag reader', 'which car stands on the mark'), ('Taps 1 and 2, detector', 'voltage ahead, voltage behind, current of a train'),
         ('Clear lines S1, S2, U1, U2', 'lift, plates and arms out of the way'), ('Rail relays at rest', 'each by its own wire'), ('What the lift really receives', '“track off” and “car in place”, sent back')]
    for i, (a, b) in enumerate(L):
        y = 72 + i*34; t(0, y, a, 12.4, INK, 600); t(0, y + 14, b, 12.2, GR); s.ar(300, y + 5, 328, y + 5, BL, 1.5)
    R = [('Hold relay K-H', 'both rail relays: track off, or allowed on'), ('“Car in place”, CS', 'one contact in the permission of the lift'), ('Test contacts T1, T2', 'feed one rail relay at a time'), ('Barrier arms, signals, lamps', 'arms move only over dead track'), ('Report to the main computer', 'data cable, 10 times a second')]
    for i, (a, b) in enumerate(R):
        y = 72 + i*34; t(668, y, a, 12.4, INK, 600); t(668, y + 14, b, 12.2, GR); s.ar(632, y + 5, 660, y + 5, BL, 1.5)
    y = 72 + 5*34; t(668, y + 8, 'Orders HOLD and RELEASE', 12.4, INK, 600); t(668, y + 22, 'through the rails, ahead of all relays, sent three times', 12.2, GR); s.ar(660, y + 13, 632, y + 13, BL, 1.5)
    T = table(['', 'Step of a visit', 'What the zone controller checks', 'Contact it then moves', 'What it reads back', 'If the proof is missing'], [
        ['1', 'Order RELEASE', 'clear lines lit, rail relays at rest, no fault', 'T1, T2 one by one, then K-H closes', 'one relay in: no voltage; both in: voltage', 'K-H opens in 20 ms; no train is sent'],
        ['2', 'Train arrives', 'first tag as expected; beams change in the right order', 'none; the main computer sets the speed', 'speed 0 at the mark', 'no mark within 35 s: K-H opens'],
        ['3', 'Order HOLD', 'picture steady for 0.5 s', 'K-H opens', 'both rail relays at rest, tap 2 dark, within 250 ms', 'fault; lift stays without power'],
        ['4', 'Car in place', 'tag, beams and arms again, 0.5 s over dead track', 'CS closes', '“car in place” has arrived at the lift', 'CS opens; order is held'],
        ['5', 'Lift works', 'the same picture, all the time', 'CS opens at once if a beam, a tag or a relay changes', 'clear lines open, later closed again', 'motor off, brake or spring; rails stay dead'],
        ['6', 'Lift reports “done”', 'both clear lines were seen open and are closed again', 'CS opens', '“car in place” has gone at the lift', 'no RELEASE; train is held']], (18, 108, 216, 200, 212, 206))
    b1 = ul(['<b>It lends contacts, it does not switch motors.</b> K-H and CS lie in series with the switches of the lift. An error in the program can withhold power; it cannot make the rails live while the lift is in the way.', '<b>Weak point:</b> that the right car stands on the mark is known to this program only.'])
    b2 = ul(['<b>Orders and reports take different ways.</b> The main computer never relies on having sent an order; it waits for the state that comes back on the data cable.', '<b>No report for 250 ms</b> counts as “unknown”: all trains stop.'])
    return page('What does the zone controller do at a lift?', 'It proves that the right car stands still over dead track, and only then lends one contact to the lift.', s,
        [box(0, 308, 960, T), box(0, 556, 466, b1), box(496, 556, 464, b2)],
        'Reader, beams and speeds: see the pages on stopping at the mark. Main computer: gives the orders and runs all trains. Designed on paper; program not written.', 1)
