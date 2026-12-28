import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

# small drawing: the beer car with a can on its side, on two rails (HO track, 16.5 mm gauge)
s = S(720, 120)
s.l(40, 92, 680, 92, GN, 2.2); s.l(40, 99, 680, 99, GN, 2.2)
for x in range(52, 680, 22): s.r(x, 88, 12, 16, LG, 'none')
s.l(40, 92, 680, 92, GN, 2.2); s.l(40, 99, 680, 99, GN, 2.2)
s.r(250, 62, 220, 16, '#fff', INK, 1.5)
for x in (280, 440): s.c(x, 84, 7, '#fff', INK, 1.5)
s.r(300, 34, 120, 28, '#fff', BL, 1.8, 13)
s.t(360, 52, 'can, 66 mm', 12, BL, 600, 'middle', 0)
s.t(250, 24, 'beer car at the mark', 12.5, GR, 400, 'start', 0)

body = f'''<div style="padding:40px 0 0 10px">
<div style="font-size:96px;line-height:1;color:#0000dd">KITT</div>
<div style="font-size:24px;color:#6c6d6f;margin-top:10px">Kokanee Integrated Transport Team</div>
<div style="font-size:40px;line-height:1.1;margin-top:46px">Stakeholder report</div>
<div style="font-size:20px;color:#6c6d6f;margin-top:8px">Revision of 28 December 2026</div>
<div style="font-size:15px;margin-top:18px;max-width:640px;line-height:1.35">Automated DCC model railway, HO scale (1:87), that delivers cans of beer in the office.
Hardware, power and logic connections of each subsystem, the beer delivery sequence, prices with a source, the decisions required and the information not yet known.</div>
</div>
<div style="margin-top:18px">{s.html()}</div>
<div class="row" style="margin-top:14px;gap:26px">
<div style="flex:1.25"><h2>Status marks used on every page</h2>{table(['Mark', 'Meaning'], [
 (st('built'), 'a source records a test on the bench or on the track'),
 (st('bought'), 'in hand or on order, by a host decision or the expense record'),
 (st('designed'), 'drawn or written in a design file or decided; not built'),
 (st('proposed'), 'a proposal or open option; no decision adopts it'),
 (st('unknown'), 'no source gives it; the role that finds out is named')], (110, None))}</div>
<div style="flex:1"><h2>Roles named in this report</h2>{table(['Role', 'Scope'], [
 ('host', 'owner; decides and buys'),
 ('lift designer', 'loading lift, fridge, unloader, wall lift, order station, Rev H board; hatch mechanics and motor board'),
 ('hatch designer', 'wall hatch design and track supports'),
 ('coordinator', 'paper designs: test oval, turnout huts, wiring, stops; this report')], (105, None))}</div>
</div>'''
h = port('', body, foot='Sources: fact sheets A to H of 27 December 2026 and their corrections; host decisions to 27 December 2026. Nothing is powered: no power returns to the layout before the conditions of the power ban are met.')
h = h.replace('<h1></h1>', '')
finish(__file__, h)
