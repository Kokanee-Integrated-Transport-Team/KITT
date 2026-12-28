import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
import base64, io as _io
from PIL import Image
# 3D sheet rebuilt in this folder (sheet/build_arms.py, sheet/shot.py) after the host's marks of 27 December on sample page 91:
# arm, signal, lamps and equipment hut on the aisle side; equipment hut shown opened.
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheet', 'arms.png')
def crop(box, w):
    im = Image.open(SRC).convert('RGB').crop(box); h = round(w * im.height / im.width)
    b = _io.BytesIO(); im.resize((w * 2, h * 2), Image.LANCZOS).save(b, 'JPEG', quality=86)
    return 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode(), h
u1, h1 = crop((62, 162, 2138, 942), 960)
u2, h2 = crop((62, 962, 1338, 1670), 428)
img = lambda u, w, h: f'<img src="{u}" width="{w}" height="{h}" style="display:block;border-radius:4px">'
right = '<h2 style="margin-top:0">How the arms work <span>(design ' + st('proposed') + ', 8 servos ' + st('bought') + ')</span></h2>' + ul([
    '<b>Dead rails stop the train; the arm shows it.</b> Rails at A or B go live only with both UP switches closed and the machine clear, wired through the two clear lines (page Dead Rails and Run-On at A and B).',
    '<b>Servo power only while the rails are dead:</b> 12 V through K-ARM and the rest contacts of K-R1 and K-R2. Stop button or frozen program drops K-ARM; the arm stays where it is.',
    '<b>No train waits (estimates, A, 45 s lift stop):</b> arms rise 20 s before the train needs its signal, up in 6 to 7 s; down in 10 s once the car is held; up again 9 s before the machine is clear. Decided 20 s stop: arms fully down under 2 s.',
    '<b>Faults:</b> stuck up or half way: FAULT after 8 s up or 14 s down; "down" with its beam clear: blade missing. <span class="rd">Not covered by wire:</span> an UP switch stuck closed, found by the program. <span class="rd">Power cut with the arms at B down:</span> the loop stands until RESET B.',
    '<b>Not settled:</b> rest position at B (decided down; design rests up); time limit (decided 60 s up per raise; design 47 s of live rails).',
    '<b>Aisle side:</b> arm, signal, lamps and hut at the shelf edge, as read from the host\'s mark of 27 December; TBC. Side of the main track for the siding at A: not known yet; host to confirm.'])
body = (img(u1, 960, h1) + f'<div class="row" style="margin-top:6px;gap:18px"><div style="flex:none">{img(u2, 428, h2)}</div>'
        f'<div style="flex:1;font-size:12.2px;line-height:1.22">{right}</div></div>')
foot = ('Arms 0.45 m (A) and 0.48 m (B) from the can\'s place, at both ends of the dead rails; blade 113 mm, pivot 88 mm from the track centre, 16 mm above the rail, raised 85 degrees; forces at most 0.5 N down, 5 N up (decided). '
        'Servo drawn 27 x 22 x 11 mm from one seller listing, not verified; fit of servo and hub in the 34 x 30 x 36 mm hut not checked; switch type not set. '
        'Sources: barrier arms design, third version of 25 December (sections 1 to 7), proposed; host decisions of 23 and 25 December; servo records.')
finish(__file__, land('Barrier Arms at the Lifts', body, foot=foot))
