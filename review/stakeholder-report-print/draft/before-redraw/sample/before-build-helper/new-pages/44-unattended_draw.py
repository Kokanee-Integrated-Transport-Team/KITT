"""Draws the pages of 44-unattended.html (calling the operator, relay checks) and the emergency stop pages of 38-failsafes.html (all sections between page 1 and Failure Modes).
Sources: stop-design/emergency-stop-design.md, lift-design/lift-and-hatch-design.md sections 4.6, 5.4 and 12, arms-design/changes-to-lift-design.md part 2.
python -I 44-unattended_draw.py: writes both files to the folder given, or with 'install' into new-pages/ and chapters/."""
import io, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); CH = os.path.join(D, '..', 'chapters')
RED, BLUE, INK, GR, LINE, PALE = '#c8102e', '#0000dd', '#2f3034', '#6c6d6f', '#dcdde1', '#f3f3f6'
def T(x, y, s, fs=18, b=0, c=INK, a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>\n'
def TT(x, y, s, fs=18, b=0, c=INK, a='start', dy=23): return ''.join(T(x, y + dy * i, l, fs, b, c, a) for i, l in enumerate(s.split('|')))
def P(d, c=INK, w=2, x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {x}/>\n'
def R(x, y, w, h, f='#fff', c=GR, sw=1.6, r=5): return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}"/>\n'
def C(x, y, r, f, c='none', sw=0, x2=''): return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{c}" stroke-width="{sw}" {x2}/>\n'
def bul(x, y, a, s, fs=18, c=INK): return C(x + 5, y - 6, 4, c) + f'<text x="{x+22}" y="{y}" font-size="{fs}" fill="{INK}"><tspan font-weight="600" fill="{c}">{a}</tspan> {s}</text>\n'
def num(x, y, n, r=15): return C(x, y, r, BLUE) + T(x, y + 6.5, n, 19, 1, '#fff', 'middle')
def arrow(x1, y, x2, c=BLUE, w=3): return P(f'M{x1} {y}H{x2-9}', c, w) + f'<path d="M{x2-12} {y-7}L{x2} {y}L{x2-12} {y+7}z" fill="{c}"/>\n'
def page(q, ans, body, foot=()):
    o = T(0, 26, q.upper(), 26, 0, GR) + T(0, 62, ans, 20, 1) + body + ''.join(T(0, 704 - 23 * (len(foot) - 1 - i), s, 17, 0, GR) for i, s in enumerate(foot))
    small = [s for s in re.findall(r'font-size="([\d.]+)"', o) if float(s) * .96 < 14]; assert not small, small
    return f'<section class="wide" style="height:7.15in"><svg viewBox="0 0 1000 715" style="display:block;width:10in;height:7.15in" xmlns="http://www.w3.org/2000/svg" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif" fill="{INK}"><title>{q.upper()}</title>\n<rect width="1000" height="715" fill="#fff"/>\n{o}</svg></section>\n'
PLAN = 'Proposed design, not constructed or tested.'

# ---------- 38: emergency stops
def restart():
    y = [126, 176, 226, 276, 326, 566]; o = ''
    S = [('Read the reason on the screen,', 'then look at the machine.'), ('Press the stop button at that machine.', 'Unplug the machine before reaching in.'), ('Remove the cause.', 'Check that no can is missing.'),
         ('Release the stop buttons and plug in again.', 'Set the speed of every train to zero.'), ('Press the four reset buttons, in this order:', ''), ('Confirm on the screen where every train is.', 'Then give three commands: clear stop, power on, start run.')]
    for i, (a, b) in enumerate(S): o += num(17, y[i] - 6, i + 1) + f'<text x="48" y="{y[i]}" font-size="20"><tspan font-weight="600">{a}</tspan> {b}</text>\n'
    B = [('Master', 'Machines have power|and stand still'), ('Hatches', 'Accepted only if the|hatch is proven open'), ('Track', 'Command station starts,|track still off'), ('Lifts at A and B', 'Lifts ready,|track there still off')]
    for i, (a, b) in enumerate(B):
        x = 48 + i * 240; o += R(x, 354, 196, 58, PALE, BLUE, 2) + T(x + 98, 390, a, 21, 1, BLUE, 'middle') + TT(x + 98, 441, b, 17, 0, INK, 'middle')
        if i < 3: o += arrow(x + 200, 383, x + 236)
    o += T(48, 510, 'The track stays off until the command &#8220;power on&#8221; in step 6.', 18, 0, GR)
    o += bul(0, 622, 'No message, web page or program', 'can reset the railway. After a power cut or a computer restart it waits for the operator.', 18, RED)
    return page('How is the railway restarted after a stop?', 'Only by an operator on the spot, in six steps. Releasing a stop button starts nothing.', o,
        (PLAN + ' That the trains stand still until the last command relies partly on untested software.', 'Shown for a master stop. After another stop, only the parts it switched off are reset, for example a hatch and then the track.'))
def matrix():
    X = [330, 497, 664, 831]; W = 160; o = ''
    for x, h in zip(X, ('Track', 'Fridge and|loading lift, A', 'Unloader and|wall lift, B', 'Wall|hatches')):
        l = h.split('|'); o += TT(x + W / 2, 122 - 21 * (len(l) - 1), h, 17, 0, GR, 'middle', 21)
    rows = [('Master stop', '4 buttons', 'all off', 'off', 'off', 'off'), ('Track stop', '1 button', 'all off', 'on', 'on', 'on'), ('Stop at A', '1 button', 'off at A *', 'off', 'on', 'on'), ('Stop at B', '2 buttons', 'off at B *', 'on', 'off', 'on'), ('Hatch stop', '1 button at each hatch', 'all off *', 'on', 'on', 'that hatch off')]
    for i, r in enumerate(rows):
        y = 138 + i * 62; o += T(0, y + 25, r[0], 20, 1) + T(0, y + 46, r[1], 17, 0, GR)
        for x, s in zip(X, r[2:]):
            off = s != 'on'; opn = '*' in s
            o += (f'<rect x="{x+1.5}" y="{y+1.5}" width="{W-3}" height="51" rx="4" fill="#fff" stroke="{RED}" stroke-width="2.5" stroke-dasharray="7 5"/>' if opn else f'<rect x="{x}" y="{y}" width="{W}" height="54" rx="4" fill="{RED if off else PALE}"/>')
            o += T(x + W / 2, y + 34, s, 20 if len(s) < 8 else 18, off, RED if opn else '#fff' if off else GR, 'middle')
    o += T(0, 478, '* Red outline: recommended, not decided', 18, 1, RED)
    o += bul(0, 518, 'Machine off:', 'motors stop, brakes hold the lifts, a spring opens the unloader.')
    o += bul(0, 550, 'Hatch off:', 'a spring slides the panel open. *')
    o += bul(0, 582, 'Without a button:', 'all track also turns off if a hatch is not proven open or a track supply fails.')
    o += bul(0, 614, 'The stop on the screen is not an emergency stop:', 'it needs a working computer and stops trains only.', 18, RED)
    return page('What does each stop button turn off?', 'The master stop turns off all track and all machines. Each other stop turns off only a part.', o,
        (PLAN + ' All ten buttons are wired directly: no stop passes through a computer.', 'Hatch: a sliding panel that closes a track opening in the wall. The compressor of the fridge stays on in every case.'))
def live():
    o = R(0, 96, 1000, 92, '#fff', RED, 3) + T(500, 136, 'Unplug the equipment before reaching in', 28, 1, RED, 'middle') + T(500, 168, 'the 24 V supply of that machine, and at A also the fridge', 19, 0, INK, 'middle')
    o += T(0, 236, 'Still live after every stop', 20, 1) + T(480, 236, 'What a stop does not do', 20, 1)
    for i, s in enumerate(('Fridge, 120 V', 'Supplies in the control enclosure, 120 V', 'Main computer and screen', 'Turnout huts and signals, 12 V *', 'Controllers at A and B', 'Stop circuit, 24 V', 'Operator alarm, 12 V battery')): o += C(5, 268 + i * 36, 4, RED) + T(22, 274 + i * 36, s, 19)
    for i, (a, b) in enumerate((('It does not free a trapped hand.', 'The motor is off, but the brake may still hold the lift in place.|Hand protection must be proven before unattended operation.'), ('It does not hold a load by itself.', 'Both lifts need a brake for that; none is selected yet.'), ('It does not catch a can.', 'The unloader opens without power. The catch below is not designed yet.'), ('It does not stop everything.', 'Except after a master stop, other machines can still move.|A turnout can move after any stop. *'))):
        y = (274, 364, 430, 496)[i]; o += T(480, y, a, 19, 1) + TT(480, y + 24, b, 17.5)
    return page('Is a stopped machine safe to touch?', 'No. A stop button turns motors and track off, but other parts stay live.', o,
        ('Barrier arms stay where they are. After a track or hatch stop, only software keeps them from moving.', PLAN, '* Also after a master stop: recommended, so that the turnouts keep reporting. The owners decide.'))
def where():
    k = 1.32; X = lambda x: 340 + (x - 743.4) * k; Y = lambda y: 126 + (y - 104.2) * k; o = ''
    o += f'<rect x="{X(743.4):.1f}" y="{Y(104.2):.1f}" width="{230.3*k:.1f}" height="{330.3*k:.1f}" fill="#fff" stroke="#b4b6bb" stroke-width="6"/>\n'
    o += P(f'M{X(743.4):.1f} {Y(148.9):.1f}V{Y(174.9):.1f}M{X(926.7):.1f} {Y(434.5):.1f}H{X(952.7):.1f}M{X(809.4):.1f} {Y(434.5):.1f}H{X(871.4):.1f}', '#fff', 9)
    q = lambda *a: ' '.join(f'{X(a[i]):.1f} {Y(a[i+1]):.1f}' for i in range(0, len(a), 2))
    o += P(f'M{q(688.3,161.9)}H{X(909.7):.1f}Q{q(939.7,161.9,939.7,191.9)}V{Y(443.8):.1f}Q{q(939.7,473.8,909.7,473.8)}H{X(688.3):.1f}Q{q(658.3,473.8,658.3,443.8)}V{Y(191.9):.1f}Q{q(658.3,161.9,688.3,161.9)}z', '#b4b6bb', 3)
    o += P(f'M{q(756.1,161.9)}C{q(774.1,161.9,770.1,188.9,790.1,188.9)}H{X(859.7):.1f}C{q(879.7,188.9,875.7,161.9,893.7,161.9)}', '#b4b6bb', 3)
    def box(x, y, w, h, s, b=0): return R(round(X(x), 1), round(Y(y), 1), round(w * k, 1), round(h * k, 1), PALE, '#9a9ca1') + T(X(x + w / 2), Y(y + h / 2) + 6, s, 17, b, INK, 'middle')
    o += box(796, 114, 30, 26, 'A', 1) + box(838, 114, 60, 26, 'fridge') + box(886, 280, 28, 28, 'B', 1) + box(752, 352, 92, 60, '') + TT(X(808), Y(380), 'control|enclosure', 17, 0, INK, 'middle', 20)
    o += T(X(842), Y(245), 'Wellness room', 18, 0, GR, 'middle') + T(X(700), Y(300), 'Lounge', 18, 0, GR, 'middle') + T(X(664), Y(462), 'track', 17, 0, GR) + T(X(840.4), Y(437.5) + 2, 'door', 17, 0, GR, 'middle')
    def dot(x, y): return C(round(X(x), 1), round(Y(y), 1), 9, RED, '#fff', 2)
    def lab(tx, ty, a, b, x, y, an='start'):
        ex = tx - 8 if an == 'start' else tx + 8
        return P(f'M{ex} {ty-6}L{X(x):.1f} {Y(y):.1f}', RED, 1.3) + T(tx, ty, a, 19, 1, INK, an) + T(tx, ty + 22, b, 17, 0, GR, an)
    o += lab(172, 206, 'Hatch 1 stop', 'at the opening', 727, 149, 'end') + lab(172, 455, 'Master stop', 'control enclosure', 768, 362, 'end') + lab(172, 515, 'Track stop', 'control enclosure', 768, 402, 'end')
    o += lab(172, 126, 'Stop at A', 'fridge and loading lift', 785, 127, 'end') + lab(710, 304, 'Stop at B', 'unloader', 893, 268) + lab(710, 366, 'Stop at B', 'wall lift, where the beer is taken', 921, 316)
    o += lab(710, 476, 'Master stop', 'inside the room, by the door', 883.4, 420.5) + lab(710, 532, 'Hatch 2 stop', 'at the opening', 961.7, 424.5) + lab(710, 590, 'Master stop', 'outside the room, by the door', 840.4, 456)
    for x, y in ((727, 149), (768, 362), (768, 402), (785, 127), (893, 268), (921, 316), (883.4, 420.5), (961.7, 424.5), (840.4, 456)): o += dot(x, y)
    o += C(702, 223, 9, '#fff', RED, 2.5, 'stroke-dasharray="4 3"') + T(720, 229, 'Master stop, the tenth', 19, 1) + T(720, 251, 'order station, place to be decided', 17, 0, GR)
    return page('Where are the ten stop buttons?', 'Nine are shown: at the machines, the hatches, the control enclosure and the door. The tenth is at the order station.', o,
        (PLAN + ' Plan not to scale, positions approximate. The place of the control enclosure is not decided.', 'A: fridge and loading lift. B: unloader and wall lift. Hatch: a sliding panel that closes a track opening in the wall.'))
def channels():
    o = '<g transform="translate(0 -70)">' + R(20, 220, 150, 130, PALE) + C(95, 270, 27, RED) + T(95, 330, 'stop button', 18, 0, INK, 'middle')
    o += R(390, 220, 170, 130, PALE) + T(475, 279, 'safety relay', 20, 1, INK, 'middle') + T(475, 304, 'compares both', 17, 0, GR, 'middle')
    for y, n, c in ((248, 1, BLUE), (322, 2, BLUE)): o += arrow(170, y, 390, c) + T(275, y - 11, f'wire {n}', 18, 1, BLUE, 'middle')
    o += P('M590 420H650M700 420H760M810 420H850', INK, 3) + P('M650 420L697 394M760 420L807 394', RED, 4) + ''.join(C(x, 420, 5, INK) for x in (650, 700, 760, 810))
    o += P('M560 248H784V400', BLUE, 2, 'stroke-dasharray="7 5"') + P('M560 322H674V400', BLUE, 2, 'stroke-dasharray="7 5"')
    o += T(584, 426, 'supply', 18, 0, INK, 'end') + R(850, 390, 130, 60, PALE) + T(915, 427, 'motor', 20, 1, INK, 'middle')
    o += T(674, 452, 'contact', 18, 0, INK, 'middle') + T(784, 452, 'contact', 18, 0, INK, 'middle') + T(800, 300, 'Stopped: either open', 18, 1, RED) + T(800, 323, 'contact is enough', 18, 1, RED)
    o += '</g>'
    o += bul(0, 454, 'A wire breaks:', 'the machine stops at once.') + bul(0, 490, 'A contact sticks closed:', 'the other contact still stops the machine.') + bul(0, 526, 'Either way', 'the next reset is refused until the fault is repaired.')
    o += bul(0, 562, 'Not covered: a jammed button.', 'It is found only when it is pressed, so an operator presses two of the ten', 18, RED) + T(22, 585, 'at the start of every run, in turn.', 18)
    return page('What if a wire or contact in a stop fails?', 'The machine still stops: every stop has two separate paths, like a dual-circuit brake.', o,
        ('Safety relay: a switching unit that opens both contacts and refuses a reset if its two wires disagree.', PLAN + ' Shown for one machine; the track and master stops work the same way.', 'To be measured: motors off in 0.1 s, all track off in 0.25 s (estimates). Not selected yet: safety relay, stop buttons, brakes.'))
def table(cols, rows, y, h, fs=18, dy=22):
    o = ''.join(T(x, y, t, 17, 0, GR) for x, t in cols); y += 14
    for r in rows:
        n = max(len(s[0].split('|')) if isinstance(s, tuple) else len(s.split('|')) for s in r); hh = h + dy * (n - 1); o += P(f'M0 {y}H1000', LINE, 1.2)
        for i, ((x, _), s) in enumerate(zip(cols, r)):
            s, c, b = (s[0], s[1], 1) if isinstance(s, tuple) else (s, INK, i == 0)
            o += TT(x, y + h / 2 + 6, s, fs, b, c, 'start', dy)
        y += hh
    return o + P(f'M0 {y}H1000', LINE, 1.2)
def undecided():
    y = ('yes', BLUE)
    o = table([(0, 'Question'), (500, 'Recommended'), (630, 'Reason')], [
        ('Does a hatch stop turn off all track?', y, 'No train can restart when a hatch is reset'),
        ('Does a stop at A or B also turn off the track there?', y, 'Keeps trains away from the stopped machine'),
        ('After a reset, is that track held off by wiring?', y, 'Otherwise only software holds it off'),
        ('Does a hatch open when its power is lost?', y, 'Frees a hand and clears the track, but a master|stop or power cut then ends privacy in the room'),
        ('Do turnout controllers and signals stay on|after a master stop?', y, 'They keep reporting train positions, but a faulty|controller could still move a turnout'),
        ('Is the button at the order station a master stop?', y, 'No motor of its own is there to stop')], 116, 48)
    o += bul(0, 548, 'Not yet selected:', 'safety relay, stop buttons, brakes.') + bul(0, 582, 'To be measured:', 'motors off in 0.1 s, all track off in 0.25 s after the button is pressed (both estimated).')
    return page('What is still open about the stops?', 'Six questions for the owners. The recommended answer is yes to all six.', o, (PLAN,))

# ---------- 44: calling the operator, relay checks
def after():
    X = [70, 245, 420, 595, 770, 940]; o = f'<rect x="{X[0]}" y="130" width="{X[5]-X[0]}" height="52" fill="{RED}"/>' + T((X[0] + X[5]) / 2, 163, 'Trains held, the stopped machine has its motors off and its brakes on', 20, 1, '#fff', 'middle')
    o += P(f'M{X[0]} 260H{X[5]}', BLUE, 3)
    E = [('At once', 'Reason on screen.|Message to the|operator on duty.'), ('After 5 s', 'Lamps flash in the|wellness room and|the lounge. Sounder|for 30 s.'), ('After 5 min', 'Second message|to the operator.'), ('After 10 min', 'Message also to a|second operator.'), ('Then every 30 min', 'Again to both, until|one confirms.'), ('Reset', 'By an operator|on the spot.|Lamps go out.')]
    for x, (a, b) in zip(X, E): o += C(x, 260, 9, BLUE, '#fff', 2) + T(x, 237, a, 19, 1, BLUE, 'middle') + TT(x, 298, b, 17, 0, INK, 'middle')
    o += bul(0, 446, 'Confirm:', 'an operator types at the control computer that the call has arrived. Only the messages end.', 19)
    o += bul(0, 486, 'Reset:', 'an operator clears the fault at the machine and follows the six steps of the restart.', 19)
    o += bul(0, 526, 'The call is not a safety function.', 'The stops and interlocks protect people. The call only shortens the wait.', 19)
    o += bul(0, 566, 'No alarm', 'when the operator ends a run as planned.', 19)
    return page('What happens after a stop?', 'The trains stay held, and KITT calls an operator until one comes.', o,
        (PLAN + ' Times are design values, not to scale.', 'An operator starts every run. Orders then run unattended, once the system is accepted.', 'How the message is sent is to be decided: see Decisions Required.'))
def dead():
    X = [455, 605, 755, 905]; o = ''
    for x, h in zip(X, ('Lamps and|sounder', 'Screen', 'Message', 'Outside|monitor')): l = h.split('|'); o += TT(x, 142 - 22 * (len(l) - 1), h, 18, 1, INK, 'middle', 22)
    for i, (n, r) in enumerate((('A stop or a fault', '111-'), ('Main computer dead', '1001'), ('Power failure', '1001'), ('A stop while the office Wi-Fi is down', '1101'), ('Power failure and alarm battery flat', '0001'))):
        y = 160 + i * 56; o += P(f'M0 {y}H1000', LINE, 1.2) + T(0, y + 35, n, 19)
        for x, v in zip(X, r): o += f'<rect x="{x-50}" y="{y+10}" width="100" height="36" rx="18" fill="{BLUE}"/>' + T(x, y + 35, 'calls', 18, 1, '#fff', 'middle') if v == '1' else T(x, y + 35, 'silent' if v == '0' else 'not needed', 18, 0, GR, 'middle')
    o += P('M0 440H1000', LINE, 1.2)
    o += bul(0, 490, 'Outside monitor:', 'a small online service that expects a report from KITT every 2 min during a run.', 19) + T(22, 515, 'After 6 min of silence it sends its own message: &#8220;KITT silent, may be Wi-Fi&#8221;.', 19)
    o += bul(0, 556, 'Between runs', 'the monitor rests. Only the lamps then report a dead computer or a power failure.', 19)
    return page('Who calls the operator if KITT itself fails?', 'Lamps with their own battery, and an outside monitor that notices the silence.', o,
        (PLAN + ' Times are design values.', 'Tested: the call at every run start, the alarm battery every six months, both by an operator.', 'Where the monitor runs depends on how the message is sent: see Decisions Required.'))
def lamps():
    o = R(0, 130, 190, 76, PALE) + T(95, 175, 'main computer', 19, 0, INK, 'middle') + arrow(190, 168, 290) + R(290, 130, 190, 76, PALE) + T(385, 164, 'status board', 19, 0, INK, 'middle') + T(385, 187, 'small controller', 17, 0, GR, 'middle') + arrow(480, 168, 610) + T(541, 153, 'pulse', 18, 1, BLUE, 'middle') + R(610, 130, 190, 76, '#fff', BLUE, 2.5) + T(705, 175, 'alarm relay', 20, 1, INK, 'middle')
    o += P('M705 206V346', BLUE, 2.5, 'stroke-dasharray="7 5"') + R(0, 332, 170, 76, PALE) + T(85, 366, 'alarm battery', 19, 1, INK, 'middle') + T(85, 390, '12 V', 18, 0, INK, 'middle')
    o += P('M170 370H225M285 370H400M455 370H680M735 370H860', INK, 3) + R(225, 358, 60, 24, '#fff', INK, 2.5, 2) + P('M225 370H285', INK, 1.5) + P('M400 370L455 367', INK, 4) + P('M680 370L729 344', BLUE, 5) + ''.join(C(x, 370, 5, INK) for x in (400, 455, 680, 735))
    o += T(255, 410, 'fuse', 18, 0, GR, 'middle') + T(428, 410, 'key switch', 18, 0, GR, 'middle') + T(705, 410, 'contact, held open', 18, 0, BLUE, 'middle')
    for i, s in enumerate(('lamp, wellness room', 'lamp, lounge', 'sounder, lounge')): y = 330 + i * 40; o += P(f'M860 {y}V370' if i != 1 else 'M860 370', INK, 3) + P(f'M860 {y}H876', INK, 3) + C(886, y, 10, '#fff', INK, 2.5)
    o += T(1000, 303, 'lamps in the wellness', 17, 0, INK, 'end') + T(1000, 283, '', 17) + T(904, 336, 'lamp', 18) + T(904, 376, 'lamp', 18) + T(904, 416, 'sounder', 18)
    o = o.replace(T(1000, 303, 'lamps in the wellness', 17, 0, INK, 'end') + T(1000, 283, '', 17), '')
    o += num(16, 474, 1) + T(46, 481, 'While all is well, the pulse holds the contact open. The lamps are dark.', 19)
    o += num(16, 516, 2) + T(46, 523, 'After a stop, or if the computer, the status board or the power fails, the pulse ends.', 19)
    o += num(16, 558, 3) + T(46, 565, 'A spring then closes the contact, and the battery feeds two lamps and a sounder.', 19)
    o += bul(0, 614, 'Key switch:', 'turned off by hand, only before a planned shutdown. While it is off, no run starts.')
    return page('Why do the lamps work without the computer?', 'The computer only holds them off. If it goes silent, a spring turns them on.', o,
        ('Relay: an electrically operated switch. This one works like a spring-applied brake. One lamp is in the wellness room, one in the lounge.', PLAN))
def stuck():
    o = ''
    for i, (h, c, on, st, a, b) in enumerate((('Switched on', INK, 1, 0, 'Motor runs', 'Check contact is open'), ('Switched off, healthy', INK, 0, 0, 'Motor stops', 'Check contact closes'), ('Switched off, but stuck', RED, 0, 1, 'Motor still has power', 'Check contact stays open'))):
        x = i * 345; up = on or st; o += T(x, 122, h, 20, 1, c) + R(x, 136, 310, 210, '#fff', RED if st else GR, 3 if st else 1.6)
        o += R(x + 20, 206, 66, 66, BLUE if on else '#fff', BLUE if on else GR, 2) + T(x + 53, 245, 'coil', 18, 0, '#fff' if on else INK, 'middle')
        for y, cl, t in ((190, up, 'to the motor'), (290, not up, 'check contact')):
            k = RED if st and y == 190 else BLUE if cl else GR
            o += P(f'M{x+120} {y}H{x+165}M{x+225} {y}H{x+280}', k, 4) + P(f'M{x+165} {y}L{x+225} {y}' if cl else f'M{x+165} {y}L{x+219} {y-24}', k, 5) + C(x + 165, y, 5, k) + C(x + 225, y, 5, k) + T(x + 200, y - 32 if y == 190 else y + 34, t, 17, 0, INK, 'middle')
        o += P(f'M{x+195} {190 if up else 177}V{277 if up else 290}', INK, 3, 'stroke-dasharray="3 4"') + T(x, 378, a, 19, 1, c) + T(x, 403, b, 18)
    o += bul(0, 462, 'Stuck:', 'a current surge has fused the contact shut (also called welded).')
    o += bul(0, 498, 'Rigid link, dotted:', 'it joins both contacts. If the upper one is stuck, the lower one cannot close, and KITT sees it.')
    o += bul(0, 534, 'Second relay:', 'every motor is fed through two relays in a row. If one is stuck, the other still stops the motor.')
    return page('How is a stuck relay found?', 'KITT switches each relay off and checks that it let go, as one tests a valve that may have seized open.', o,
        ('Relay: an electrically operated switch. The coil moves the contacts.', PLAN))
def during():
    x = 330; o = P(f'M{x} 118V552', BLUE, 4) + T(x + 40, 100, 'What is checked', 17, 0, GR) + T(960, 100, 'Added time', 17, 0, GR, 'end')
    E = [(0, 'Order placed'), (1, 'Loading lift: relays and brake', 'none'), (1, 'Track at A: relays and controller', '0.8 s'), (0, 'Train arrives at A'), (1, 'Loading lift, at the top: position switches', '0.7 s'), (1, 'Loading lift: brake. Track at A: relays', '0.7 s'), (0, 'Train leaves A with the can'), (1, 'Unloader and wall lift: relays', 'none'), (0, 'Train at B, can on the wall lift'), (1, 'Track at B: relays and controller', 'none *'), (0, 'Train leaves B')]
    for i, e in enumerate(E):
        y = 126 + i * 42
        if e[0]: o += f'<rect x="{x+26}" y="{y-20}" width="{644}" height="36" rx="4" fill="{PALE}"/>' + C(x, y - 2, 6, BLUE) + T(x + 40, y + 4, e[1], 19) + T(960, y + 4, e[2], 19, 1, INK if 's' in e[2] else GR, 'end')
        else: o += C(x, y - 2, 9, '#fff', BLUE, 3) + T(x - 24, y + 4, e[1], 19, 1, INK, 'end')
    o += R(0, 576, 1000, 62, '#fff', RED, 2.5) + T(20, 602, 'If a check fails or does not take place:', 19, 1, RED) + T(340, 602, 'motors off, brakes on, train held, operator called.', 19) + T(20, 626, 'Nothing moves again until an operator has reset the system.', 18)
    return page('When are the safety parts checked?', 'At six points of every delivery. Together the checks delay the can by approximately 2.2 s.', o,
        ('None: the check runs while the train is still under way. * The train leaves B 0.8 s later, but the can is already on the lift.', PLAN + ' Times are calculated. The relays of the stop buttons are checked at every run start.'))
def blocks():
    w, s = ('wiring', BLUE), ('software only', RED)
    o = table([(0, 'Fault'), (500, 'Found'), (770, 'Next movement blocked by')], [
        ('Stuck relay of the track, or of the|permission for a motor to run', 'in every delivery', w),
        ('Stuck relay of a stop button', 'at the next run start', w),
        ('Stuck second relay of a motor', 'before the next order or run', ('wiring *', BLUE)),
        ('Two signal wires touch', 'in every delivery', s),
        ('A position switch of a lift has moved', 'in every delivery', s)], 112, 52, 19)
    o += bul(0, 476, 'Until a stuck relay is found,', 'a second relay still stops the motor or the track.')
    o += bul(0, 510, 'A moved switch:', 'reported from 2 mm (0.08 in), and the lift stops from 4 mm (0.16 in).')
    o += bul(0, 544, 'Software can be wrong,', 'so every fault in this table is made on purpose at acceptance, to prove that it is found.')
    o += bul(0, 578, 'A hand in the wall lift is not a fault:', 'the check waits, and after 2 min an operator is called.')
    return page('What if a safety part has failed?', 'Nothing moves again. A stuck relay is blocked by the wiring, two other faults only by software.', o,
        ('Stuck: the contact has fused shut, so the relay no longer switches off.', '* If all contacts of the second relay stick, software blocks first, and wiring only from the next reset on.', PLAN))
def tests():
    o = table([(0, 'When'), (190, 'What the operator does'), (700, 'What it proves')], [
        ('Every run start', 'Press the stop button named on the screen, then a master stop|Look and listen: lamps and sounder', 'The stops work|The call works'),
        ('Every month', 'Cover the hand sensor while the wall lift goes down|Open each guard|Pull each plate of the unloader off its magnetic link|Close each hatch and press its stop button|Order the loading lift up while its set-up button is held', 'The lift stops for a hand|The machine stops|The unloader gets no power|The hatch opens, the track goes off|The lift refuses'),
        ('Every six months', 'Test the alarm battery with the lamps on|Measure the relays at the turnouts and the diodes in the lifts|Look at springs, cams and catch trays', 'It lasts through a power failure|No hidden first fault|No wear'),
        ('After any work', 'Repeat the acceptance tests of that machine', 'The settings are still right')], 116, 50, 18, 25)
    return page('What must an operator still test?', 'Four short lists. If one is overdue, KITT refuses to start a run.', o, ('The screen names other buttons at each run start, so that all ten are tested in turn. Diode: a one-way valve for current.', PLAN + ' Intervals are estimates.'))
S38 = [matrix, where, live, channels, restart]; S44 = [after, dead, lamps, stuck, during, blocks, tests]
def build():
    old = io.open(os.path.join(CH, '38-failsafes.html'), encoding='utf-8', newline='').read()      # read right before writing: page 1 and the failure page stay as they are
    a = old.index('</section>') + len('</section>'); z = old.index('<section class="page tight">\n<h1>Failure Modes'); assert 0 < a < z
    return old[:a] + '\n' + ''.join(f() for f in S38) + old[z:], ''.join(f() for f in S44)
if __name__ == '__main__':
    x38, x44 = build(); inst = 'install' in sys.argv
    out = [(os.path.join(CH, '38-failsafes.html'), x38), (os.path.join(CH, '44-unattended.html'), x44), (os.path.join(D, '44-unattended.html'), x44)] if inst else [(os.path.join(sys.argv[1], '38-failsafes.html'), x38), (os.path.join(sys.argv[1], '44-unattended.html'), x44)]
    for p, t in out: io.open(p, 'w', encoding='utf-8', newline='').write(t); print(p, len(re.findall('<section', t)), 'sections')
