# page: restart, reset sequence
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    X0, W = 232, 104; X = lambda k: X0 + k*W
    H = [('0', ['stopped']), ('1', ['release button,', 'throttles to 0']), ('2', ['RESET M', '']), ('3', ['RESET 1,', 'RESET 2']), ('4', ['RESET T', '']), ('5', ['RESET A,', 'RESET B']), ('6', ['clear stop,', 'power on'])]
    yh = 62
    for k, (n, a) in enumerate(H):
        s.n(X(k)+9, yh, n); s.tt(X(k)+22, yh+4 if len(a) == 1 or not a[1] else yh-1, [q for q in a if q], 12.5, BL if 'RESET' in a[0] else INK, 600)
    R = [('Stop loops closed', 'both channels, 24 V', 1, BL), ('24 V at the machines', 'SR-M, four K-S relays', 2, INK), ('Hatches proven open', 'SR1, SR2, K4a, K4b', 3, BL), ('15 V at the command station', 'SR-T, K-T1, K-T2', 4, INK), ('Motor circuits armed', 'safety relays at A and B', 5, INK), ('Track live, except at A and B', 'command station outputs', 6, GN), ('Track at A and B; a machine moves', 'zone controller; order + permission', 7, GN)]
    y0, dy = 92, 31
    for k in range(7): l(f'M{X(k)} {yh+16}V{y0+dy*len(R)-8}', LG, 1)
    for i, (n, u, on, c) in enumerate(R):
        y = y0+i*dy; t(0, y+8, n, 12.5, INK, 600); t(0, y+21, u, 12, GR); lo, hi = y+17, y+3
        if on < 7: l(f'M{X(0)} {lo}H{X(on)+30}V{hi}H{X(7)-8}', c, 2.4); s.a(f'<rect x="{X(on)+30}" y="{hi}" width="{X(7)-8-X(on)-30}" height="14" fill="{c}" opacity=".1"/>')
        else: l(f'M{X(0)} {lo}H{X(7)-8}', c, 2.4); t(X(6)-8, lo-5, 'off until step 7: a separate RELEASE for each place, after speed 0 to every train', 12, INK, 400, 'end')
    for a, b in ((0, 1), (1, 2), (1, 3), (2, 3), (1, 4), (3, 5)):
        on = R[b][2]; xa = X(on)+ (18 if (a, b) != (1, 3) else 8); l(f'M{xa} {y0+a*dy+3}V{y0+b*dy+15}', RD, 1.2, ex='marker-end="url(#arc8102e)"')
    t(X0+2, y0+dy*len(R)+7, 'Red arrow: the upper line must be on, by contact, before the lower one can come on.', 12, RD)
    # monitored reset
    mx, my = 640, 474
    t(mx, my-12, 'Why a jammed RESET does nothing', 14, INK, 600)
    for i, n in enumerate(('RESET contact', 'loops closed', 'relay output')): t(mx, my+14+i*24, n, 12, INK)
    a = mx+92
    def tr(y, pts, c): l('M' + 'L'.join(f'{a+x} {y-h}' for x, h in pts), c, 1.8)
    tr(my+16, [(0, 0), (30, 0), (30, 12), (62, 12), (62, 0), (104, 0)], BL); tr(my+40, [(0, 0), (12, 0), (12, 12), (104, 12)], BL); tr(my+64, [(0, 0), (62, 0), (62, 12), (104, 12)], INK)
    b0 = 122; tr(my+16, [(b0, 12), (b0+104, 12)], BL); tr(my+40, [(b0, 0), (b0+30, 0), (b0+30, 12), (b0+104, 12)], BL); tr(my+64, [(b0, 0), (b0+104, 0)], INK)
    l(f'M{a+62} {my}V{my+66}', RD, 1.1, '3 3'); t(a+52, my+82, 'starts at the release', 12, INK, 400, 'middle'); t(a+b0+52, my+82, 'held down: no start', 12, RD, 400, 'middle')
    svg = s.svg(0, 46, 960, 254) + ''
    svg2 = svg
    s.o = s.o  # one drawing over the full height, tables lie beside it
    big = s.svg(0, 46, 960, 520)
    T = table(['', 'Path that must be closed', 'What then happens', 'Refused when'], [
     ['1', 'Each button is turned out of its latch by hand.', 'Both channels close. No relay pulls in: KA and KB also need a start pulse from RESET.', 'a button is still in: its loop stays open'],
     ['2', 'Rest contacts of all four K-S relays.', 'SR-M feeds the four K-S coils. Boards start, report “position lost”; nothing moves.', 'one K-S is welded'],
     ['3', 'Switches “open” A and B at that hatch; rest contacts of K4a and K4b.', 'K4a and K4b pull in and close the hatch part of the track loop.', 'a hatch is not fully open'],
     ['4', 'SR-M on, K4a and K4b on, both 15 V supplies on, track stop released; rest contacts of K-T1, K-T2.', 'K-T1 and K-T2 feed 15 V. Command station and booster start from zero: stored speeds lost, outputs off.', 'any one of these is missing'],
     ['5', 'Rest contact of K-RUN on each machine card.', 'J2 closes through 22 Ω: 1.1 A at most, 470 µF full in 0.05 s, bypass after 0.1 s. No permission: no motion. K-H still open: track there dead.', 'a program still sends alive pulses'],
     ['6', 'None: commands by a person on the screen.', '“Clear stop” sends speed 0 to every locomotive; only then is “power on” accepted.', 'a throttle not yet seen at 0 is ignored'],
     ['7', 'RELEASE A, B: clear lines closed, K-R1 and K-R2 at rest, no fault.', 'K-H closes; K-R1 and K-R2 are tested one by one, 5 steps of 0.1 s; then the track is live.', 'both relays answer to one line']], (18, 196, 256, 140))
    T2 = table(['After', 'Reset, in this order'], [
     ['Master stop', 'M, 1 and 2, T, A and B, commands'], ['Hatch stop or closed hatch', 'that hatch, T, commands'], ['Track stop, 15 V failure', 'T, commands'], ['Stop at A or B', 'that place, then RELEASE']], (150, 170))
    return page('How is KITT restarted, and what checks each step?', 'By hand, on the spot, in a fixed order. Each RESET is refused until the contacts it depends on have proven their state.',
        big + box(0, 336, 610, T) + box(640, 336, 320, T2) +
        box(640, 572, 320, '<b>Steps 6 and 7 are a program’s work.</b> <i>An error there, or a throttle left open, could start a train.</i> Test: 20 restarts per case, no movement. Recommended for A and B: two latching relays per place, set only by RELEASE, so that the track stays dead by wire. Not drawn yet.'),
        'No message, web page or program can press a RESET. That the command station forgets stored speeds and starts with outputs off is not proven yet; it is tested with a stop and RESET as fast as a hand can do it, 20 times. Designed on paper, not constructed.')
