"""Redrawn pages of 30-power (page 2), 32-power24, 40-communication and 47-brewery. python -I d_pages.py [30 32 40 47]"""
import os, shutil, sys
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from lib import *

# ---------------------------------------------------------------- 32 power
def p32():
    S = '24 V supply'; M = ['fridge', 'loading lift', 'unloader', 'wall lift', 'wall hatch 1', 'wall hatch 2']; PINK, PALE = '#fdecee', '#e9e9fb'
    box = lambda x, y, w, h, t, c, f: R(x, y, w, h, f, c, 1.8, 4) + T(x + w / 2, y + h / 2 + 6, t, 17, 1, INK, 'middle')
    fuse = lambda x, y, c: R(x - 11, y - 6, 22, 12, '#fff', c, 1.8, 2) + P(f'M{x-11} {y}H{x+11}', c, 1.6)
    bang = lambda x, y: f'<circle cx="{x}" cy="{y}" r="11" fill="{RED}"/>' + P(f'M{x-5} {y-5}L{x+5} {y+5}M{x+5} {y-5}L{x-5} {y+5}', '#fff', 2.6)
    Y = lambda i: 56 + i * 56; o = T(0, 20, 'One supply for all', 20, 1) + T(530, 20, 'One supply for each machine', 20, 1)
    o += P(f'M100 {Y(2.5)+19}H190M190 {Y(0)+19}V{Y(5)+19}' + ''.join(f'M190 {Y(i)+19}H290' for i in range(6)), GR, 3) + box(0, Y(2.5) - 6, 100, 50, 'supply', GR, '#fff') + fuse(145, Y(2.5) + 19, GR)
    for i, m in enumerate(M):
        y = Y(i); o += box(290, y, 130, 38, m, RED, PINK); c = RED if i == 2 else BLUE
        o += P(f'M620 {y+19}H820', c, 3) + box(530, y, 90, 38, 'supply', GR, '#fff') + fuse(660, y + 19, c) + box(820, y, 130, 38, m, c, PINK if i == 2 else PALE)
        if i == 2: o += bang(240, y + 19) + bang(740, y + 19)
    o += T(0, 425, 'The fault stops all six machines', 19, 1, RED) + T(530, 425, 'The fault stops the unloader only', 19, 1, BLUE)
    a = page(S, 'Why does each machine have its own supply?', 'One damaged cable then stops one machine, not all of them.', svg(440, o),
        ('Red cross: a damaged cable. Small box on the line: a fuse, which opens when the current is too high.',
         'All supplies are in one enclosure, so no 120 V cable runs along the track. The price: six supplies in place of one.',
         'Recommended, not constructed. The owners decide.'))
    import math
    o = T(0, 18, 'Cable length, one way', 16, 0, GR) + T(290, 18, 'Conductor, to scale with each other', 16, 0, GR) + T(690, 18, 'Voltage lost', 16, 0, GR)
    for i, (l, ft, mm, awg, v) in enumerate(((12, 39, 1.3, 16, 4.0), (20, 66, 2.1, 14, 4.2), (30, 98, 3.3, 12, 3.9))):
        y = 34 + i * 84; o += P(f'M0 {y}H960', LINE, 1) + T(0, y + 49, f'{l} m ({ft} ft)', 21, 1) + f'<circle cx="320" cy="{y+42}" r="{math.sqrt(mm/3.3)*25:.1f}" fill="{BLUE}"/>'
        o += T(372, y + 49, f'{mm} mm² ({awg} AWG)', 21, 1) + T(690, y + 49, f'{v:.1f} %', 21, 1)
    o += P('M0 286H960', LINE, 1)
    b = '<ul style="margin-top:34px"><li><b>Offices, Phase 3:</b> approximately 23 m (75 ft) from the fridge, plus the vertical drops (estimate): last row.</li><li><b>Limit:</b> less than 5 % lost. Machines may fail above 8 %. Both are project limits.</li><li><b>One conductor size smaller</b> would lose 6 to 7 %, above the limit.</li></ul>'
    a += page(S, 'Which cable size is required?', 'The longer the cable, the thicker the conductor, so that less than 5 % of the 24 V is lost.', svg(300, o) + b,
        ('Calculated at 3 A, the fuse rating of each machine. The actual motor currents are still to be measured.', 'AWG: American Wire Gauge. A smaller number means a thicker conductor.'))
    a += page(S, 'How is a 24 V fault contained?', 'Five provisions keep a damaged cable from overheating or reaching another system.', table(['Provision', 'What it does', 'Without it'], [
        ('One supply for each machine', 'The machines share no conductor', 'One pinched cable could stop all machines'),
        ('Supply of limited power (Class&nbsp;2)', 'Delivers approximately 100 W at most', 'Six machines on one supply could draw 432 W and overheat a cable on the timber shelf'),
        ('Fuse at the supply, 4 A at first', 'Opens on a short circuit in the cable', 'A screw through the cable could overheat it: the 3 A fuse on the machine protects only the parts after it'),
        ('Distance from the track wiring', 'Separate cable and connector type, 50 mm (2 in) apart (assumed), crossing at a right angle', '24 V could reach the rails, and a locomotive could start by itself'),
        ('Separate 12 V supplies', 'Turnout huts, tag readers and signals keep their power', 'Signals would go dark whenever a machine is stopped')], [250, 330, 380]),
        ('Proposed, not constructed. To be confirmed: enclosure location, motor currents, and the total leakage current of the supplies,', 'which can trip a shared GFCI (protection that opens on a small leakage current to ground).', 'What stays energized after an emergency stop: see Safety and Fail-Safe Design.'))
    save('32-power24.html', a)

# ---------------------------------------------------------------- 30 power, page 2 (page 1 is text and stays)
def p30():
    PINK, PALE = '#fdecee', '#eeeefc'
    def bx(x, y, w, h, l, c=GR, f='#fff', tc=INK): return R(x, y, w, h, f, c, 1.8, 5) + ''.join(T(x + w / 2, y + h / 2 + 6 + 20 * (i - (len(l) - 1) / 2), t, 17 if i == 0 else 16, i == 0, tc, 'middle') for i, t in enumerate(l))
    Y = (30, 108, 186, 264); o = P(f'M96 185H270M270 {Y[0]+30}V{Y[3]+30}' + ''.join(f'M270 {y+30}H290' for y in Y), RED, 3) + P('M96 385H960', RED, 3)
    o += ''.join(P(f'M430 {y+30}H960', BLUE, 3) for y in Y)
    o += bx(0, 155, 96, 60, ['Receptacle', '120 V']) + bx(116, 145, 140, 80, ['GFCI protection', 'trips on leakage', 'to ground'], RED, PINK) + bx(0, 355, 96, 60, ['Receptacle', '120 V']) + bx(116, 355, 140, 60, ['GFCI protection', 'its own'], RED, PINK)
    for y, l in zip(Y, (['Track supplies', '15 V, 2 ordered'], ['24 V supplies', 'one per machine'], ['12 V supplies', 'one per two huts'], ['5 V supply', 'its own'])): o += bx(290, y, 140, 60, l)
    K = '#2f3034'
    o += bx(556, Y[0], 92, 138, ['Master', 'stop'], K, K, '#fff') + bx(660, Y[0], 110, 60, ['Track stop'], K, K, '#fff') + bx(660, Y[1], 110, 60, ['Stop at A, B', 'or a hatch'], K, K, '#fff') + bx(450, Y[1], 92, 60, ['Fuse', 'one each']) + bx(450, Y[2], 92, 60, ['Fuse, 2 A', 'per hut'])
    for y, l in zip(Y, (['Command station', 'and track'], ['Machines', 'lifts, hatches'], ['Turnout huts', 'and signals'], ['Main computer', 'and screen'])): o += bx(800, y, 160, 60, l, BLUE, PALE)
    o += bx(800, 355, 160, 60, ['Fridge', 'compressor'], RED, PINK) + T(528, 376, 'own circuit; no emergency stop switches it off', 16, 0, INK, 'middle')
    o += P('M0 12H34', RED, 3) + T(42, 18, '120 V', 16) + P('M110 12H144', BLUE, 3) + T(152, 18, 'low voltage', 16) + R(262, 4, 20, 16, K, K, 1, 3) + T(290, 18, 'emergency stop', 16)
    b = svg(424, o) + '<ul style="margin-top:16px"><li><b>Short circuit on the track:</b> all track switches off by itself, until an operator resets it.</li><li><b>Leakage current to ground:</b> everything switches off except the fridge, which has its own protection.</li></ul>'
    a = page('Power', 'How does it reach the equipment?', 'From two receptacles. The stops cut the low-voltage side, so 120 V stays present after every stop.', b,
        ('GFCI: protection that switches off when 4 to 6 mA leak to ground, for example through a person. Proposed for the full-size layout, not constructed.', 'What each stop turns off, and what the owners must decide about it: see Safety and Fail-Safe Design, and Decisions Required.'))
    save('30-power.html', a, lambda s: ([x for x in s if '<h1>Power Distribution' in x], []))

# ---------------------------------------------------------------- 40 communication, page 2
def p40():
    S = 'Communication'; PALE = '#f3f3f6'
    def bx(x, y, w, h, l, c=GR, f='#fff', sub=INK): return R(x, y, w, h, f, c, 2, 6) + ''.join(T(x + w / 2, y + h / 2 + 6 + 22 * (i - (len(l) - 1) / 2), t, 19 if i == 0 else 17, i == 0, INK, 'middle') for i, t in enumerate(l))
    def ar(x1, y1, x2, y2, c, two=0):
        import math
        a = math.atan2(y2 - y1, x2 - x1); hd = lambda x, y, a: f'<path d="M{x:.1f} {y:.1f}L{x-13*math.cos(a-.45):.1f} {y-13*math.sin(a-.45):.1f}L{x-13*math.cos(a+.45):.1f} {y-13*math.sin(a+.45):.1f}z" fill="{c}"/>'
        return P(f'M{x1+(9*math.cos(a) if two else 0):.1f} {y1+(9*math.sin(a) if two else 0):.1f}L{x2-9*math.cos(a):.1f} {y2-9*math.sin(a):.1f}', c, 3) + hd(x2, y2, a) + (hd(x1, y1, a + math.pi) if two else '')
    o = bx(350, 120, 210, 100, ['Main computer', '(R.O.N.A.L.D.)'], BLUE, '#eeeefc') + bx(0, 20, 210, 74, ['Screen,', 'order station']) + bx(0, 246, 210, 74, ['Status board', 'lamps, state of the stops'])
    o += bx(690, 20, 270, 74, ['Command station', 'powers and controls the track']) + bx(690, 246, 130, 74, ['Turnout huts']) + bx(850, 246, 110, 74, ['Trains']) + bx(350, 330, 210, 74, ['Lifts, hatches'])
    o += ar(210, 74, 350, 140, BLUE, 1) + ar(210, 266, 350, 200, BLUE, 1) + ar(560, 140, 690, 74, BLUE, 1) + ar(755, 94, 755, 246, BLUE) + ar(905, 94, 905, 246, BLUE) + ar(690, 283, 560, 200, INK) + ar(455, 220, 455, 330, BLUE, 1)
    o += T(290, 90, 'USB cable', 17, 1, BLUE, 'middle') + T(290, 262, 'USB cable', 17, 1, BLUE, 'middle') + T(612, 82, 'USB cable', 17, 1, BLUE, 'middle') + T(830, 156, 'the rails', 17, 1, BLUE, 'middle') + T(830, 178, 'power, commands', 16, 0, INK, 'middle') + T(632, 186, '', 16) + T(600, 278, 'network cable', 17, 1, INK, 'middle') + T(600, 300, 'reports only', 16, 0, INK, 'middle') + T(467, 282, 'lift cable', 17, 1, BLUE)
    b = svg(412, o) + '<ul style="margin-top:18px"><li><b>A command is never taken as proof:</b> a turnout is commanded through the rails and confirms its position through the network cable.</li><li><b>Emergency stops use none of these cables.</b> They have their own wiring.</li><li><b>No access from outside:</b> the main computer accepts no incoming connection. Ordering by phone would need a separate design.</li></ul>'
    a = page(S, 'What is connected to what?', 'The main computer reaches every part by one of four kinds of cable.', b,
        ('Blue: commands, and answers on the same cable. Black: reports only. Isolators in the USB cables are to keep faults on the track away from the', 'computer; their rating is to be verified. No hut or lift is connected yet; the type of lift cable is to be decided (Decisions Required).'))
    a += page(S, 'Who tells whom during one order?', 'The main computer commands each step and waits for the proof before the next one.', table(['Step', 'Command goes to', 'Command', 'Proof'], [
        ('1. Order', 'main computer', 'one can to the wellness room', 'order stored'),
        ('2. Set the route', 'turnouts', 'move', 'turnouts in position, track clear'),
        ('3. Run to the fridge', 'train', 'run, then stop', 'beer car read and at its mark, at A'),
        ('4. Load', 'loading lift', 'load one can', 'can on the car, lift below the track'),
        ('5. Run to the unloader', 'train', 'run, then stop', 'beer car read and at its mark, at B'),
        ('6. Unload', 'unloader', 'unload one can', 'unloader open: the train may leave'),
        ('7. Collect', 'wall lift', 'take the can down', 'recipient types TAKEN: order closed')], [230, 200, 240, 290]),
        ('Simplified. Planned, not constructed or tested.', 'Commands to trains and turnouts pass through the command station, which also powers the rails.'))
    a += page(S, 'What happens if a cable or the computer fails?', 'Trains stop. Missing data never permits movement.', table(['What fails', 'What stops', 'What else happens', 'Within'], [
        ('Main computer', 'All trains, by the command station', 'A lift stops, or completes its movement under its own protection', 'approx. 1 s'),
        ('Network cable, cut', 'All trains', 'The track beyond the cut counts as occupied. Turnouts stay as they are', 'to be set'),
        ('Commands on the rails', 'All trains: the track supply switches off', 'Signals show red. Turnouts stay as they are', '0.1 s'),
        ('Lift cable, cut', 'The train at that lift, and trains at a wall hatch', 'The lift goes to its safe state', 'approx. 3 s')], [200, 270, 350, 140]),
        ('Times are design values, not tested. The safe state of a lift needs a brake, which is not selected yet.', 'The first row must be proven before any automatic operation, because it is the backup to the main computer.'))
    save('40-communication.html', a)

# ---------------------------------------------------------------- 47 brewery
def p47():
    S = 'Columbia Brewery'; W, H = 640, 478
    def lab(x, y, l, to, a='start'):
        return P(f'M{x-8 if a=="start" else x+8} {y-6}L{to[0]} {to[1]}', BLUE, 1.6) + f'<circle cx="{to[0]}" cy="{to[1]}" r="4" fill="{BLUE}"/>' + ''.join(T(x, y + 21 * i, t, 17, i == 0, INK, a) for i, t in enumerate(l))
    M = lambda x, y: (round((x - 60) * W / 1260, 1), round((y - 20) * W / 1260, 1))
    o = f'<svg x="0" y="0" width="{W}" height="{H}" viewBox="60 20 1260 941" style="overflow:hidden"><image href="fig/brewery-front.png" width="1400" height="1000"/></svg>'
    o += lab(690, 34, ['Cooling tower', 'three roof fans'], M(650, 95)) + lab(690, 122, ['Two roof lids', 'lifted off without tools'], M(690, 252)) + lab(690, 226, ['Annex', 'second access to the power storey'], M(1190, 540)) + lab(690, 340, ['Cable duct, one of four', 'low voltage only'], M(965, 760))
    o += P(f'M{M(215,600)[0]} {M(215,600)[1]}V396', BLUE, 1.6) + f'<circle cx="{M(215,600)[0]}" cy="{M(215,600)[1]}" r="4" fill="{BLUE}"/>' + T(10, 416, 'Light panel', 17, 1) + T(10, 437, 'data traffic, track power,') + T(10, 458, 'computer, beer order')
    a = page(S, 'What is it?', 'A model brewery that houses the central controls of the test table. Concept only, not approved.', svg(H, o),
        ('Overall 500 x 300 mm (20 x 12 in), 300 mm (12 in) high, approximately 40 printed parts. Dimensions from the 1:87 model, to be verified.', 'Proposed place: inside the west curve of the test oval. The control enclosure of the full-size layout is a separate decision.',
         '<b>The light panel never shows that the track is safe to touch.</b>'))
    # inside: a section drawn for this page; the rendering still shows superseded boards
    PALE = '#eef0f5'; bx = lambda x, y, w, h, l: R(x, y, w, h, '#fff', GR, 1.6, 4) + ''.join(T(x + w / 2, y + h / 2 + 6 + 21 * (i - (len(l) - 1) / 2), t, 17, i == 0, INK, 'middle') for i, t in enumerate(l))
    o = P('M130 40L150 20H590L610 40', GR, 2) + R(130, 40, 480, 200, PALE, GR, 2) + R(130, 252, 480, 150, '#fdecee', GR, 2) + R(120, 240, 500, 12, GR)
    o += bx(155, 75, 135, 110, ['Main', 'computer']) + bx(303, 75, 135, 110, ['Command', 'station']) + bx(451, 75, 135, 110, ['Test table', 'controller', '(hut 0)']) + bx(185, 290, 160, 76, ['Power bar']) + bx(395, 290, 160, 76, ['Plug-in', 'power supplies'])
    o += P('M475 290V185', BLUE, 3) + P('M475 215H650', BLUE, 1.6) + f'<circle cx="475" cy="215" r="4" fill="{BLUE}"/>'
    o += T(660, 66, 'Upper storey: electronics', 20, 1, BLUE) + T(660, 92, 'low voltage only') + T(660, 221, 'Low-voltage cords only', 17, 1) + T(660, 243, 'pass through the deck') + T(660, 312, 'Lower storey: 120 V', 20, 1, RED) + T(660, 338, 'only certified plug-in products,') + T(660, 360, 'no custom 120 V wiring')
    o += T(0, 125, 'Cooled by', 17) + T(0, 147, 'its own fans', 17) + T(0, 318, 'Cooled by', 17) + T(0, 340, 'its own fan', 17)
    a += page(S, 'What is inside?', '120 V stays below a deck. All electronics sit above it.', svg(410, o) + '<ul style="margin-top:26px"><li><b>Recommended, not drawn yet:</b> a closed bay for the power bar, in metal or flame-rated plastic, and a fuse on each low-voltage wire.</li><li><b>Fans, proposed:</b> on at 35 °C (95 °F), off at 30 °C (86 °F), and on if the temperature is unknown.</li></ul>',
        ('Schematic, not to scale. Nothing is printed or wired. The replacement main computer and command station are not installed.', 'Heat load and air flow are not calculated.'))
    a += page(S, 'What must change before it is printed?', 'The concept of December 12, 2026 is out of date in four points, and two are not settled.', table(['Subject', 'In the concept', 'Needed now'], [
        ('Main computer and command station', 'drawn inside', 'their replacements, not installed yet; the first ones were destroyed on December 15'),
        ('Turnout controls', 'inside', 'moved to a hut at each turnout'),
        ('Return conductor (0 V) of the boards', 'one, shared by all', 'separate supplies, and isolators that pass data but no current, so that a fault does not spread as easily'),
        ('Track stop, second track supply, three isolators', 'missing', 'to be added'),
        ('Place', 'inside the west curve of the oval', 'to be decided: this building, or a panel under the table'),
        ('Distance to the nearest rail', 'not checked', 'approximately 70 mm (2 3/4 in) from a plan; to be measured')], [310, 250, 400]),
        ('Also open: approval, the exact scale, and the sizes of the power bar and the supplies.', 'After the tests on the oval, the boards move on to Phase 1.'))
    save('47-brewery.html', a); shutil.copy2(os.path.join(D, '..', 'chapters', '47-brewery.html'), os.path.join(D, '..', 'new-pages', '47-brewery.html'))
for n in sys.argv[1:] or ['30', '32', '40', '47']: globals()['p' + n]()
