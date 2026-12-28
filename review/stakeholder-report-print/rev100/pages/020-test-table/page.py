import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# 3D view drawn by oval3d.py in this folder (python -I oval3d.py writes oval3d.png); geometry from the plan on main.
D = os.path.dirname(os.path.abspath(__file__)); PNG = os.path.join(D, 'oval3d.png')
if not os.path.exists(PNG): import runpy; runpy.run_path(os.path.join(D, 'oval3d.py'))['build'](PNG)
im = Image.open(PNG).convert('RGB'); im = im.crop((20, 0, im.width - 10, im.height - 40)); W = 560; H = round(W * im.height / im.width)
b = _io.BytesIO(); im.resize((W * 2, H * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
s = S(W, H); s.r(0, 0, W, H, '#f3f3f5', 'none', 0, 6)
s.add(f'<image x="0" y="0" width="{W}" height="{H}" href="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}"/>')

N = lambda n: f'<b class="bl">{n}</b>'
key = [(N(1), '<b>Table</b> 1.22 x 2.44 m (4 x 8 ft); curves 560 mm (22 in) radius', 'exists'),
       (N(2), '<b>Turnouts T1 to T4</b>, Peco code 100 Electrofrog', st('bought') + ' laid'),
       (N(3), '<b>Servos</b> Adeept AD002, glued beside each turnout', st('bought') + ' fitted, not wired'),
       (N(4), '<b>Cuts</b> in both rails, 8 places, 16 insulated joiners', st('unknown')),
       (N(5), '<b>B1, B2</b> curves with the turnouts: CS-MAIN', st('designed')),
       (N(6), '<b>B3, B4</b> north main and bypass: A1', st('designed')),
       (N(7), '<b>B5, B6</b> south: A2; shorts found, not fixed', st('designed') + ' plug out'),
       (N(8), '<b>Programming track</b> 300 mm (1 ft)', st('unknown') + ' laid or not'),
       (N(9), '<b>Loading and delivery spot</b> on B4', st('designed'))]
keyt = table(None, key, (18, 236, None))
off_ = table(['Not drawn', 'State'], [
    ('Command station, booster', st('bought') + ' due 4 to 12 Jan'),
    ('Hut 0 Mega, track lamps', st('built') + ' 11 Dec'),
    ('Turnout huts TC-01 to TC-04', st('designed')),
    ('BD20 detectors, 6 needed', st('bought') + ' 4 + 3'),
    ('RFID readers 12, IR beams 12', st('designed')),
    ('Point microswitches 8', st('bought') + ' not fitted'),
    ('Pi 5 (R.O.N.A.L.D.)', st('bought') + ' replacement')], (176, None))
cap = '<p style="font-size:12px;color:#6c6d6f;margin:3px 0 0">Operator at the south (near) edge. Roadbed colour = track output: <span class="gn">green CS-MAIN</span>, <span class="bl">blue A1</span>, <span style="color:#9a6206">amber A2</span>, grey programming. Red = cut in both rails.</p>'

wired = ul(['<b>At the fault of 15 December:</b> rails to the command station; command station to the Pi by USB; Pi to hut 0 by USB. That command station was lost.',
            '<b>Since then nothing is wired.</b> Feeders, detector leads, hut cables and the planned wires W001 to W017 exist on paper only. Power ban in force.',
            '<b>560 mm curves</b> are the minimum radius of the full-size layout: full-length cars can be checked here; curve clearance testing pending.'])
proves = ul(['<b>Power:</b> on only by an operator command; every output proven live first.',
             '<b>Turnouts:</b> move only with the block proven clear, beams clear, no signal off Stop.',
             '<b>Blocks:</b> clear only on a fresh detector report; a dead output, silent hut or stopped Pi reads occupied.',
             '<b>Position:</b> RFID readers and detectors prove where the loco stands and which way it faces.',
             '<b>Stops:</b> speeds wiped, outputs off; return only by two operator commands.'])
cannot = ul(['<b>No lap</b> until the B5, B6 shorts are fixed and recorded.',
             '<b>One loco</b> under command per session; two trains is later work.',
             '<b>No reversing section:</b> turning and polarity change are not tested.',
             '<b>No lift, unloader or wall hatch.</b>',
             'These four are what the second test layout (next page) is for.'])
body = (f'<div class="row" style="gap:16px"><div style="width:{W}px">{s.html()}{cap}<h2>Wired Today</h2>{wired}</div><div style="flex:1">{keyt}<div style="margin-top:4px">{off_}</div></div></div>'
        '<div class="row" style="margin-top:2px;gap:18px">'
        f'<div style="flex:1.1"><h2 style="margin-top:0">What the Oval Proves <span>(as designed)</span></h2>{proves}</div>'
        f'<div style="flex:1"><h2 style="margin-top:0">What It Cannot Prove</h2>{cannot}</div></div>')
c = S(960, 64); c.t(2, 15, 'Test stages (host decision of 25 December)', 12.5, INK, 600)
chain(c, 22, 40, [(0, 210, ['Power permitted again', 'isolators fitted, fault items checked']), (230, 150, ['Stage 0', 'hut 0 alone']),
      (400, 250, ['Stage 1: oval with four turnout huts', 'CS-MAIN first; A2 after the shorts'], BL), (670, 290, ['Stage 2: second test layout', 'with a wye; L-shaped proposal, next page'])])
body += c.html().replace('<svg ', '<svg style="margin-top:6px" ', 1)
foot = ('Geometry from the plan on main (22 in curves, curve centres 1168 mm (46 in) apart, bypasses inside at 51 mm (2 in) centres): to be checked on the table. Track outputs, spot and designed parts: test oval system definition, revision 4 (draft, 24 December). '
        'Sources: host decisions to 27 December; purchase record; fact sheets A, B, D.')
finish(__file__, land('Test Table: The Oval as It Stands', body, foot=foot))
