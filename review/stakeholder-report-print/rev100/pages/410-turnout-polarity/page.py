import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *
# Rail and frog polarity of one modified Electrofrog for both routes, and the relay contacts that feed the frog.
# Geometry is a schematic plan of a right-hand turnout; the circuit is the test-oval draft's (section 6.4). Facts: sources.md.
R_, K_ = RD, INK                      # red rail, black rail (wire colours of the DCC feed)
s = S(960, 330)

def panel(x0, rev):
    fr = K_ if rev else R_            # frog polarity in this route
    U, L = 50, 86                     # upper and lower straight rails
    xt, xp, xf, xj, xe = 112, 150, 330, 366, 470
    k = (L - U) / (xf - xp) ** 2
    cy = lambda x, base: base + k * max(0, x - xp) ** 2
    def curve(a, b, base, c, w, dash=''):
        pts = [(x0 + x, cy(x, base)) for x in list(range(a, b, 4)) + [b]]
        s.p('M' + 'L'.join(f'{px:.1f} {py:.1f}' for px, py in pts), c, w, dash=dash)
    title = 'Route set to siding: reverse, points thrown' if rev else 'Route set to main: normal, points closed'
    s.t(x0, 14, title, 13, INK, 600)
    s.t(x0 + xt - 8, U + 4, 'black (outer)', 12, INK, 600, 'end'); s.t(x0 + xt - 8, L + 4, 'red (inner)', 12, RD, 600, 'end')
    s.l(x0 + xt, U, x0 + xe, U, K_, 3)                                   # upper stock rail, black
    s.l(x0 + xt, L, x0 + xp, L, R_, 3); curve(xp, xe, L, R_, 3)          # lower stock rail, red, curves away
    tipU = U + (2.5 if rev else 8)                                       # upper blade, curved closure rail
    s.l(x0 + xp, tipU, x0 + xp + 40, cy(xp + 40, U), K_, 2.2); curve(xp + 40, xf - 16, U, K_, 2.2)
    tipL = L - (8 if rev else 2.5)                                       # lower blade, straight closure rail
    s.l(x0 + xp, tipL, x0 + xp + 40, L, R_, 2.2); s.l(x0 + xp + 40, L, x0 + xf - 16, L, R_, 2.2)
    s.l(x0 + xf, L, x0 + xj, L, fr, 4.4); curve(xf, xj, U, fr, 4.4); s.c(x0 + xf, L, 4.4, fr, fr, 0)   # frog
    s.l(x0 + xj + 6, L, x0 + xe, L, R_, 3); curve(xj + 6, xe, U, K_, 3)                                  # next track
    for jx, jy in ((xj + 3, L), (xj + 3, cy(xj + 3, U)), (xj + 3, U), (xj + 3, cy(xj + 3, L))): s.r(x0 + jx - 3.5, jy - 5.5, 7, 11, '#fff', INK, 1.3, 1)   # joiners: both rails of both legs
    for y1, y2, c in ((U, cy(xp + 80, U), K_), (L, cy(xp + 80, L), R_)): s.l(x0 + xp + 80, y1, x0 + xp + 80, y2, c, 1.4, '2 2')
    s.t(x0 + xp + 84, U - 6, 'bonds', 12, GR)
    s.t(x0 + xp, U - 6, 'points', 12, GR, 400, 'middle')
    s.t(x0 + xf - 4, L - 10, 'frog', 12.5, fr, 600, 'end')
    s.t(x0 + xe, L + 16, 'main leg', 12, GR, 400, 'end'); s.t(x0 + xe, cy(xe, L) + 16, 'siding leg', 12, GR, 400, 'end')
    if rev:
        curve(xt + 6, xe - 8, (U + L) / 2, GN, 1.4, '6 4')
        s.tt(x0 + xj + 12, U - 20, ['leg not set:', 'black meets red'], 12, RD, dy=13); s.l(x0 + xj + 22, U - 4, x0 + xj + 5, L - 6, RD, 1)   # leader clear of the outer-rail joiner
    else:
        s.l(x0 + xt + 6, (U + L) / 2, x0 + xe - 8, (U + L) / 2, GN, 1.4, '6 4')
        s.tt(x0 + xf - 12, 172, ['leg not set:', 'red meets black'], 12, RD, 'end', dy=13); s.l(x0 + xj - 1, cy(xj + 3, U) + 4, x0 + xf - 8, 166, RD, 1)   # leader clear of the outer-rail joiner
    # relay feed below the plan
    yr, yb = 232, 262; yc = (yr + yb) / 2; xc = x0 + 112
    s.t(x0, yr - 6, 'red rail feed', 12, RD, 600); s.t(x0, yb + 16, 'black rail feed', 12, INK, 600)
    s.l(x0, yr, x0 + 80, yr, R_, 2.4); s.l(x0, yb, x0 + 80, yb, K_, 2.4)
    nc, no = (x0 + 80, yr), (x0 + 80, yb)
    for p_, n in ((nc, 'NC'), (no, 'NO')): s.c(*p_, 3, INK, INK, 0); s.t(p_[0] + 8, p_[1] + (-5 if n == 'NC' else 15), n, 12, GR)
    s.c(xc, yc, 3, fr, fr, 0); s.l(xc, yc, *(no if rev else nc), fr, 2.6)
    s.l(xc, yc, xc + 40, yc, fr, 2.6); s.c(xc + 40, yc, 2.6, fr, fr, 0); s.l(xc + 40, yc, xc + 70, yc, fr, 2.6); s.c(xc + 70, yc, 2.6, fr, fr, 0)
    s.l(xc + 70, yc, x0 + xf, yc, fr, 2.6); s.p(f'M{x0+xf} {yc}L{x0+xf} {L+8}', fr, 2.6, dash='6 3', ex=f'marker-end="url(#m{fr[1:]})"')
    s.t(xc - 4, yb + 16, 'K-RT ' + ('on, wire B = 1' if rev else 'off, wire B = 0'), 12, INK, 600)
    s.t(xc + 55, yc - 8, 'K-FE closed: X = 1, D8 high', 12, INK, 600)
    s.t(x0 + xf + 8, yc + 16, 'frog feed', 12, fr, 600)

panel(0, 0); panel(490, 1)
s.l(478, 6, 478, 290, LG, 1)
s.t(0, 308, 'Red and black: the two DCC rail polarities (wire colours), not on and off. Small boxes: insulated joiners, both rails of both legs. Dashed green: route set. During a move K-FE opens', 12, GR)
s.t(0, 324, 'first, so K-RT changes over with no current through its contacts. Draft rule: points closed, frog at the potential of the red rail; drawn for a turnout whose closed route is straight.', 12, GR)

rows = [('Points', 'lower blade on the red rail', 'in travel', 'upper blade on the black rail', 'blade bonded to its own stock rail: touching it changes nothing'),
        ('Switches; X', 'SW-N pressed; X = 1', 'none pressed; X = 0', 'SW-R pressed; X = 1', 'both frog relay coils fed from X: no proven end, no frog feed'),
        ('Wire B; K-RT', '0: off, COM on NC', 'no coil current', '1: on, COM on NO', 'K-RT follows the points in hardware; no program in the path'),
        ('D8; K-FE', 'high: closed', 'low: open', 'high: closed', 'frog dead while a wheel could stand on either rail'),
        ('Frog', 'red', 'dead', 'black', 'opposite to the other rail of the route it is set for'),
        ('Leg not set', 'siding frog rail red, next rail black', 'n/a', 'main frog rail black, next rail red', 'a wheel across that joiner shorts the track; the output trips')]
tbl = table(['Element', 'Route to main', 'During the move', 'Route to siding', 'Why it matters'], rows, (96, 196, 116, 206, None))
notes = ul(['<b>Modification:</b> frog isolated, closure rails bonded (2 bonds, 24 AWG flexible, per turnout), factory blade-to-frog link cut, so the frog is fed only through the relays. ' + st('designed') + ' decided, not done.',
            '<b>Joiners:</b> the draft cuts both rails just past each frog on both legs, at each end of the main and bypass blocks: 8 locations, 16 insulated joiners on the oval, 4 per turnout.',
            '<b>Not known:</b> which stock rail is red at each oval turnout (metered with the track unpowered before the relays are connected); frog relay rating against a 5 A short until the command station trips.'])
body = s.html() + f'<div style="margin-top:4px">{tbl}</div><div style="margin-top:4px">{notes}</div>'
finish(__file__, land('Turnout and Frog Polarity', body,
    foot='Schematic plan, not to scale; right-hand turnout shown, a left-hand turnout is its mirror image. Lounge triangle and Fort Langley wye turnouts also need a section that swaps polarity: not designed. Nothing modified on the test oval yet.<br>Sources: test-oval system draft of 24 December (sections 2, 6.4, steps 2 to 4; marked do not build); installation notes on the main branch; host decisions of 21 and 22 December.'))
