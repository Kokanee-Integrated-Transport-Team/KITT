"""Redrawn pages of 32-power24, 11-loading, 40-communication (page 2) and 47-brewery. python -I d_pages.py [32 11 40 47]"""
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
    a += page(S, 'How is a 24 V fault contained?', 'Five provisions keep a damaged cable from overheating or reaching another system.', table(['Provision', 'What it prevents', 'How'], [
        ('One supply for each machine', 'A pinched cable, or a braking motor that returns energy, stops all machines', 'The machines share no conductor'),
        ('Supply of limited energy (Class&nbsp;2)', 'A damaged cable overheats on the timber shelf', 'Delivers approximately 100 W at most. Six machines on one supply could draw 432 W'),
        ('Fuse at the supply, 4 A at first', 'A screw through the cable overheats it', 'Opens on a short circuit. The 3 A fuse on the machine protects only the parts after it'),
        ('Distance from the track wiring', '24 V reaches the rails and a locomotive starts by itself', 'Separate cable, different connector, 50 mm (2 in) apart (assumed), crossing at a right angle'),
        ('Separate 12 V supplies', 'Signals go dark when a machine is stopped', 'Turnout huts, tag readers and signals keep their power and report')], [250, 330, 380]),
        ('Proposed, not constructed. To be confirmed: enclosure location, motor currents, and the total leakage current of the supplies,', 'which can trip a shared GFCI (protection that opens on a small leakage current to ground).'))
    ul = lambda L: '<ul>' + ''.join(f'<li>{x}</li>' for x in L) + '</ul>'
    col = lambda x, w, h, c, L: f'<div style="position:absolute;left:{x}px;top:6px;width:{w}px"><div style="font-size:20px;font-weight:600;color:{c};border-bottom:3px solid {c};padding-bottom:7px;margin-bottom:14px">{h}</div>{ul(L)}</div>'
    a += page(S, 'Is it safe to reach in after an emergency stop?', 'No. Unplug the equipment before any contact: some parts stay energized.',
        col(0, 285, 'Switched off', BLUE, ['<b>Station stop:</b> the 24 V motors of that station', '<b>Master stop:</b> the 24 V output of every supply, and all track']) +
        col(337, 285, 'Still energized', RED, ['<b>120 V at the fridge:</b> risk of shock', '<b>120 V at the supplies</b> in the enclosure', '<b>12 V:</b> a turnout can still move']) +
        col(675, 285, 'Not solved yet', INK, ['<b>Trapped hand:</b> a stop may not free it. Hand protection must be proven before unattended operation', '<b>Lifts:</b> a motor without power holds nothing. A brake, spring or counterweight is required; none is selected', '<b>Unloader:</b> opens without power, so it needs a catch below']),
        ('The stops are hardwired and do not depend on software. A restart requires a manual reset.', 'Designed on paper, not constructed or tested.'))
    save('32-power24.html', a)

# ---------------------------------------------------------------- 11 loading
def p11():
    S = 'Loading and unloading'; X0, k, GY, LG = 330, 12, '#8f96a8', '#c9cdd8'
    # seconds from lift-design/waiting-with-can.md, sections 10 and 11, rounded; first design of the unloader: 45 s
    rows = [('Loading', None, None), ('First design', '', (2, 17, 9, 19)), ('Can waits just below the track', 'decided', (2, 4, 9, 19)), ('Train also leaves sooner', 'owner approval required', (2, 4, 9, 5)),
            ('Unloading', None, None), ('First design', '', (2, 8, 10, 25)), ('Train leaves once the unloader is clear', 'approved', (2, 8, 10, 7))]
    W = {1: ['', 'lift rises', 'can rolls', 'lift goes down'], 5: ['', 'grips', 'can rolls', 'lift goes down with the can']}
    o, y = '', 24
    for i, (n, s, v) in enumerate(rows):
        if v is None: o += T(0, y + (24 if i else 0), n, 20, 1); y += 24 if i == 0 else 38; continue
        o += T(X0 - 18, y + (18 if s else 25), n, 17, 0, INK, 'end') + (T(X0 - 18, y + 37, s, 15.5, 1, BLUE if s != 'owner approval required' else RED, 'end') if s else ''); x = X0
        for j, t in enumerate(v):
            o += R(x, y, t * k - 2, 40, ('#fff', GY, BLUE, GY)[j], GY if j == 0 else 'none', 1.5)
            lab = f'{W[i][j]}, {t}' if i in W and W[i][j] and t * k > 90 else str(t)
            o += T(x + t * k / 2 - 1, y + 26, lab, 16, 1, INK if j == 0 else '#fff', 'middle'); x += t * k
        o += T(x + 3, y + 26, f'{sum(v)} s', 18, 1).replace('<text', '<text stroke="#fff" stroke-width="7" paint-order="stroke"'); y += 56
    x = X0 + 30 * k; o = P(f'M{x} 6V{y-6}', RED, 2, 'stroke-dasharray="7 5"') + o + T(x, y + 12, '30 s, assumed in the simulations', 17, 1, RED, 'middle')
    a = page(S, 'How long does the train stand at a lift?', '30 s is assumed. Loading meets it only if the train leaves before the lift is back at the bottom.', svg(y + 20, o),
        ('First segment, 2 s: position check. Blue: the can rolls across. Grey: the lift or the unloader moves.', 'Calculated from allowances, not measured. The time for the can to roll across is the least certain one.',
         'Not included: stopping exactly at the lift, 12 to 15 s per stop (estimate). Barrier arms add no time.'))
    a += page(S, 'What makes the stop shorter?', 'The slow travel of the lifts takes place while no train is waiting.', table(['Change', 'Saves', 'Status', 'Required for it'], [
        ('Loading: the can waits just below the track, not at the bottom', '13 s', '<span class="bl">Decided</span>', 'One more switch that proves cart and can are below the train; a brake that holds them; a safety check'),
        ('Loading: the train leaves once the empty cart is just below the track', '13 s', '<span class="rd">Owner approval required</span>', 'A light beam that proves the shaft opening empty; a safety check'),
        ('Unloading: the train leaves once the unloader is clear, not when the can is taken', '18 s, and the wait for the recipient', '<span class="bl">Approved</span>', 'Wall lift back at the top and empty before the train arrives, approximately 96 s after the previous can; a safety check')], [300, 150, 180, 330])
        + '<ul style="margin-top:30px"><li><b>Still open:</b> a hand can reach the upper opening of the loading shaft. A fixed hood is recommended.</li><li><b>No lift motor runs</b> before the emergency stop is constructed and tested.</li></ul>',
        ('Seconds calculated from allowances, not measured. Design on paper only.',))
    # signal-parts/build_loading.py, RES: medians, 40 to 251 orders per bar
    o, k = T(300, 20, 'With the first design', 17, 1, GR) + T(480, 20, 'With all three changes', 17, 1, BLUE) + T(300, 44, 'Minutes from the order until the can is ready', 16, 0, GR), 96
    for i, (n, s, p, q) in enumerate((('To the wellness room', 'Phase 1', 2.5, 2.1), ('To the wellness room', 'Phase 2', 2.6, 2.2), ('To the wellness room', 'Phase 3', 2.1, 1.9), ('To the offices, Phase 3', 'loaded train already waits there', .8, .8), ('To the offices, Phase 3', 'no train waits there', 5.5, 5.2))):
        y = 64 + i * 72; o += T(282, y + 20, n, 17, 1, INK, 'end') + T(282, y + 41, s, 16, 0, INK, 'end') + R(300, y, p * k, 23, '#b4b8c4') + R(300, y + 25, q * k, 23, BLUE) + T(308 + p * k, y + 18, f'{p}', 17) + T(308 + q * k, y + 43, f'{q}', 17, 1, BLUE)
    a += page(S, 'How much sooner does the beer arrive?', 'Up to 0.4 min (24 s) per beer. Nothing changes where a loaded train already waits.', svg(430, o),
        ('Simulated, one order at a time, typical value (median) of 40 to 251 orders per bar. Phases 1 and 2: trains clockwise.', 'First design: 45 s per stop. With all changes: 20 s to load, 26 s to unload. The simulations now assume 30 s; new figures will follow.',
         'Not included: stopping exactly at the lift, 12 to 15 s per stop (estimate).'))
    a += page(S, 'What must be proven first?', 'Each movement waits until sensors or switches have proven the one before it.', table(['Must be proven', 'Proof', 'What it prevents'], [
        ('Correct car, in position, standing still', 'Radio tag of the beer car, four light beams (proposed), then 0.5 s without movement', 'The lift moves into a train that stopped short, or beside the wrong train'),
        ('Track switched off while a lift is in the train&rsquo;s path', 'Two relays (electric switches), operated directly by two switches on the lift, not by software', 'A late command or a software error drives the train into the lift'),
        ('Lift clear before the track is switched on', 'Two switches: cart and can below the train, or unloader open', 'The lift jams halfway and the train strikes it'),
        ('Waiting cart held in place', 'Hardwired interlock and spring-applied brake (not selected); catch below, not designed yet', 'The cart rises into a train, or a can falls after a power failure'),
        ('Wall lift at the top and empty before the can is released', 'Two switches on the wall lift', 'A can falls up to 2.3 m (7 ft 6 in) because the previous one was not taken')], [270, 350, 340]),
        ('Designed on paper, not constructed or tested. Not decided: switching off the track at the unloader.', 'A can lost on the track is noticed only at the unloader, by counting (designed on paper). This must be proven before unattended operation.'))
    save('11-loading.html', a)

# ---------------------------------------------------------------- 40 communication, page 2
def p40():
    S = 'Communication'
    a = page(S, 'Who tells whom during one order?', 'R.O.N.A.L.D., the main computer, commands each step and waits for the proof before the next one.', table(['Step', 'Command', 'Confirmed by'], [
        ('1. Order', 'Recipient, on the screen: one can to the wellness room', 'Order received by R.O.N.A.L.D.'),
        ('2. Set the route', 'To the turnouts: move', 'Turnouts: in position, track clear'),
        ('3. Run to the fridge', 'To the train: run, then stop', 'Loading lift: tag of the beer train read'),
        ('4. Load', 'To the loading lift: load one can', 'Loading lift: can loaded, lift clear'),
        ('5. Run to the wellness room', 'To the train: run, then stop', 'Unloader: beer train in position'),
        ('6. Unload', 'To the unloader: unload one can', 'Unloader: clear, so the train may leave. Wall lift: can at the lower level'),
        ('7. Collect', 'To the screen: can ready', 'Recipient presses TAKEN: order closed')], [250, 350, 360]),
        ('Simplified. Planned, not constructed or tested.', 'Commands to trains and turnouts pass through the command station, which also powers the rails.'))
    a += page(S, 'What happens if it is lost?', 'The trains concerned stop. Missing data never permits movement.', table(['Fault', 'Response', 'Within'], [
        ('Main computer stops responding', 'The command station stops all trains. A lift stops, or finishes its cycle within its own interlock', 'approximately 1 s'),
        ('Network cable cut (reports from the turnouts)', 'The track beyond the cut counts as occupied and all trains stop. Turnouts hold their position', 'to be set'),
        ('Command signal on the rails lost', 'The booster, an added track supply, switches off and all trains stop. Signals show red. Turnouts hold their position', '0.1 s'),
        ('Lift cable cut', 'The lift goes to its safe state and its train waits. No train passes a wall hatch without its status', 'approximately 3 s')], [300, 480, 180]),
        ('Times are design values, not tested. The safe state of a lift requires a brake, which is not selected yet.', 'The first row must be proven before any automatic operation, because it is the backup to the main computer.'))
    save('40-communication.html', a, lambda s: (s[:1], [x for x in s[2:] if 'who tells whom' not in x.lower() and 'what happens if it is lost' not in x.lower() and 'if communication is lost' not in x.lower() and 'if a cable is cut' not in x.lower()]))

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
    a += page(S, 'What has changed since the concept?', 'The concept dates from December 12, 2026 and must be revised before anything is printed.', table(['Subject', 'Concept', 'Today'], [
        ('Main computer and command station', 'In the enclosure', 'Destroyed on December 15; replacements not installed'),
        ('Turnout controls', 'In the enclosure', 'In a hut at each turnout'),
        ('Electrical reference (0 V)', 'Shared by all boards', 'Separate supplies and isolators, which pass data but no current, so that a fault does not spread as easily'),
        ('Track emergency stop, second track supply, three isolators', 'Not drawn', 'To be added')], [300, 260, 400])
        + '<div style="font-size:20px;font-weight:600;margin:32px 0 10px">Still to be decided or measured</div><ul><li><b>Location:</b> this building, or a panel under the table as in the newer draft design.</li><li><b>Space in the curve:</b> approximately 70 mm (2 3/4 in) to the nearest rail, on a plan that is not verified.</li><li><b>Approval</b>, exact scale, and sizes of the power bar and supplies.</li></ul>',
        ('After the oval tests, the boards move on to Phase 1.',))
    save('47-brewery.html', a); shutil.copy2(os.path.join(D, '..', 'chapters', '47-brewery.html'), os.path.join(D, '..', 'new-pages', '47-brewery.html'))
for n in sys.argv[1:] or ['32', '11', '40', '47']: globals()['p' + n]()
