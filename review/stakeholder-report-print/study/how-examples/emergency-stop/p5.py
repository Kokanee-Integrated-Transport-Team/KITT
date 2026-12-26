# page: how faults are found
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    W, G = 222, 24
    def panel(i, head, st):
        x = i*(W+G); t(x, 61, head, 13, RD, 600)
        a1, a2, o, f = 100, 130, 172, 212
        # channels
        for y, k, lab in ((a1, 0, 'KA'), (a2, 1, 'KB')):
            c = BL if st['cur'][k] else '#9a9ca1'
            l(f'M{x+4} {y}H{x+39}', c, 1.6); s.nc(x+50, y, c, 1.6, opened=st['btn'] and not st.get('br') == k); l(f'M{x+61} {y}H{x+120}', c, 1.6)
            s.r(x+120, y-10, 16, 20, LB if st['on'][k] else '#fff', c if not st['on'][k] else BL, 1.6); l(f'M{x+136} {y}H{x+150}M{x+150} {y-6}V{y+6}', c, 1.6); t(x+157, y+4.5, lab + (' on' if st['on'][k] else ' off'), 12.5, INK, 600)
            t(x+4, y-6, str(k+1), 12, BL)
        l(f'M{x+50} {a1-20}V{a2-3}', RD, 1.1, '4 3')
        s.a(f'<path d="M{x+38} {a1-19+(4 if st["btn"] else 0)}q0 -8 12 -8q12 0 12 8z" fill="{RD}"/>')
        # output
        live = st['cl'][0] and st['cl'][1]
        l(f'M{x+4} {o}H{x+59}', INK, 2.2); s.no(x+70, o, INK, 2.2, closed=st['cl'][0]); l(f'M{x+81} {o}H{x+109}', INK, 2.2); s.no(x+120, o, INK, 2.2, closed=st['cl'][1]); l(f'M{x+131} {o}H{x+157}', INK, 2.2); s.r(x+157, o-11, 60, 22, '#fff', INK, 1.4, 2); t(x+187, o+4.5, 'load off', 12, INK, 600, 'middle', 0); t(x+70, o-14, 'KA', 12, INK, 400, 'middle'); t(x+120, o-14, 'KB', 12, INK, 400, 'middle')
        # start path
        l(f'M{x+4} {f}H{x+24}', BL, 1.5); s.no(x+35, f, BL, 1.5); l(f'M{x+35} {f-6}V{f-14}M{x+28} {f-14}H{x+42}', BL, 1.4); l(f'M{x+46} {f}H{x+70}', BL, 1.5); s.nc(x+81, f, BL, 1.5, opened=st['rest'][0]); l(f'M{x+92} {f}H{x+124}', BL, 1.5); s.nc(x+135, f, BL, 1.5, opened=st['rest'][1]); l(f'M{x+146} {f}H{x+160}', BL, 1.5)
        t(x+35, f+16, 'RESET', 12, BL, 600, 'middle'); t(x+81, f+16, 'KA', 12, INK, 400, 'middle'); t(x+135, f+16, 'KB', 12, INK, 400, 'middle'); t(x+165, f+4.5, st['res'], 12, RD, 600)
        return x
    x = panel(0, '1. Broken wire in channel 1', dict(btn=0, cur=(0, 1), on=(0, 1), cl=(0, 1), rest=(0, 1), res='open'))
    l(f'M{x+84} 92L{x+94} 108M{x+94} 92L{x+84} 108', RD, 2.4)
    x = panel(1, '2. Channels 1 and 2 touch', dict(btn=0, cur=(1, 1), on=(0, 0), cl=(0, 0), rest=(0, 0), res='refused', sh=1))
    l(f'M{x+4} 100H{x+39}', RD, 2.2); s.nc(x+50, 100, RD, 2.2); l(f'M{x+61} 100H{x+90}V130H{x+61}', RD, 2.2); s.nc(x+50, 130, RD, 2.2); l(f'M{x+39} 130H{x+4}', RD, 2.2); s.dot(x+90, 100, RD); s.dot(x+90, 130, RD)
    t(x+12, 94, '+24 V', 12, RD); t(x+12, 145, '0 V', 12, RD); t(x+96, 119, 'joint', 12, RD); l(f'M{x+50} 81V127', RD, 1.1, '4 3')
    x = panel(2, '3. Contact 1 bridged, button pressed', dict(btn=1, br=0, cur=(1, 0), on=(1, 0), cl=(1, 0), rest=(1, 0), res='open'))
    l(f'M{x+34} 100V111H{x+66}V100', RD, 2.6); 
    x = panel(3, '4. Contact of KA welded, button pressed', dict(btn=1, cur=(0, 0), on=(0, 0), cl=(1, 0), rest=(1, 0), res='open'))
    s.c(x+70, 172, 11, 'none', RD, 2.2)
    for i in (1, 2, 3): l(f'M{i*(W+G)-G/2} 56V234', LG, 1)
    cap = [
     ['KA drops and opens the load. KB stays on.', 'The two relays disagree: the module', 'locks until both channels have been', 'open together and closed again.'],
     ['Usual method: channel 1 carries plus,', 'channel 2 carries zero. The joint is then a', 'short circuit; the module cuts its loop', 'supply, KA and KB drop, RESET is refused.'],
     ['Only KB drops, and KB alone opens the', 'load. KA is still on, so its rest contact', 'holds the start path open. Found at the', 'first press, not before.'],
     ['Both coils are off, KB opens the load.', 'KA cannot return: its rigid link keeps', 'the rest contact open. The same holds', 'for K-S, K-T, K4 and K-RUN.']]
    for i, c in enumerate(cap): s.tt(i*(W+G), 250, c, 12, INK, dy=14.2)
    # ---- force-guided relay
    y0 = 318
    t(0, y0+4, 'Why a welded relay cannot hide: the rigid link', 14, INK, 600)
    # simple, exact pictogram: link moves two blades; both contacts drawn as electrical symbols joined by the bar
    def rel2(x, head, on, weld):
        t(x, y0+24, head, 12.5, RD if weld else INK, 600); b = y0+40; act = on or weld; dy = 13 if act else 0
        s.r(x+2, b+58, 44, 34, LB if on else BG, INK, 1.4, 2); 
        for k in range(5): l(f'M{x+9+k*7.5} {b+58}V{b+92}', BL if on else '#9a9ca1', 1.5)
        t(x+24, b+107, 'coil on' if on else 'coil off', 12, INK, 400, 'middle')
        l(f'M{x+4} {b+36+dy}H{x+112}', INK, 5); t(x+4, b+30+dy, 'armature', 12, GR)       # armature, pulled down by the coil
        l(f'M{x+24} {b+36+dy+3}V{b+56}', GR, 1, '2 2') if not on else None
        l(f'M{x+110} {b+2+dy}V{b+80+dy}', INK, 6)                                           # rigid link
        for yy, kind in ((b+4, 'no'), (b+62, 'nc')):
            yb = yy + dy; l(f'M{x+110} {yb}H{x+150}', INK, 3.2)
            if kind == 'no':
                s.r(x+140, yy+17, 26, 6, RD if weld else GR, 'none', 0); l(f'M{x+166} {yy+20}H{x+182}', INK, 1.6); s.c(x+146, yb+2, 4, RD if weld else INK)
                t(x+186, yy+16, 'working', 12, INK); t(x+186, yy+30, 'closed' if act else 'open', 12, RD if weld else INK, 600)
            else:
                s.r(x+140, yy-10, 26, 6, GR, 'none', 0); l(f'M{x+166} {yy-7}H{x+182}', INK, 1.6); s.c(x+146, yb-2 if not act else yb, 4, INK)
                t(x+186, yy-8, 'rest', 12, INK); t(x+186, yy+6, 'open' if act else 'closed', 12, RD if weld else INK, 600)
        l(f'M{x+76} {b+36+dy+3}V{b+92}', 'none'); n = 7; h = (b+92-(b+36+dy+3))/n; p = f'M{x+76} {b+39+dy}'
        for k in range(n): p += f'L{x+76+(6 if k % 2 else -6)} {b+39+dy+(k+.5)*h:.1f}'
        l(p + f'L{x+76} {b+92}', GR, 1.4); t(x+86, b+100, 'spring', 12, GR)
    rel2(0, 'At rest', 0, 0); rel2(246, 'Switched on', 1, 0); rel2(492, 'Switched off, but welded', 0, 1)
    s.tt(738, y0+24, ['The spring pushes with the coil off, but the', 'weld holds the armature down. The rest', 'contact on the same link stays open, so no', 'current reaches the start path: RESET is', 'refused until the relay is replaced. The', 'second relay in series still cuts the load.'], 12.5, INK, dy=16)
    svg = s.svg(0, 46, 960, 420)
    T = table(['Other faults', 'What the circuit does', 'Found', 'What remains'], [
     ['Button jammed, or its contacts fallen off', 'Nothing: that button does not stop', '<i>only by pressing it</i>', 'Two of the ten are pressed at each run start, in turn; blocks that open when they fall off are to be chosen'],
     ['RESET held down or taped', 'Accepts only a press and a release', 'at once', 'Same if supply returns with the button held'],
     ['K-V1 or K-V2 welded, or 15 V dips briefly', 'SR-T may stay on', '<i>not by the wiring</i>', 'Command station program restarts with outputs off'],
     ['One stop report (opto) wrong', 'Stop works, screen may be wrong', 'at the next comparison', 'Compared with dead rails and silent boards; no run starts'],
     ['Case 3, then a second button is pressed', 'Both channels open: the lock ends', '<i>can stay hidden</i>', 'Rule needed, not in the design yet: RESET after each test press. Concerns the loops of B (2 buttons) and of the master stop (4)']], (250, 190, 146, 374))
    return page('How does the circuit find a broken wire, a short circuit or a welded contact?', 'Two channels must always agree, and every relay must prove that it has let go before the next start.',
        svg + box(0, 478, 960, T) + box(0, 625, 960, '<b>Why two channels:</b> with one, any fault of cases 3 and 4 would defeat the stop unseen. With two, the first fault only blocks the next start, and it is found before a second can join it, provided each button is pressed regularly.'),
        'Principle of the module: KA and KB are its two internal relays, load = coils, motor or brake feed. Shown for one stop; all eight safety relays are of one type. Not selected yet: finding a short between the channels is a condition of its choice, the method is not known yet. No safety rating is claimed. Designed on paper.')
