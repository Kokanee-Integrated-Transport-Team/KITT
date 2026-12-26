# page: master stop and track stop, the two control loops
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    XB, XE = 512, 628
    def relay(y0, y1, name, sub):
        s.r(XB, y0, XE-XB, y1-y0, BG, INK, 1.6, 4); t((XB+XE)/2, y0+20, name, 15, INK, 600, 'middle', 0); t((XB+XE)/2, y0-6, 'safety relay, ' + sub, 12, GR, 400, 'middle')
    # ---------- master loop
    y1, y2 = 96, 124
    relay(66, 190, 'SR-M', 'master stop')
    B = [(70, ['control', 'enclosure']), (180, ['wellness room,', 'inside the door']), (290, ['lounge side', 'of the door']), (400, ['beer order', 'station'])]
    for x, n in B:
        l(f'M{x} 78V{y2}', RD, 1.2, '4 3'); s.mush(x, 78, 14); s.tt(x+18, 63, n, 12, INK, dy=13.5)
    for y, a, b in ((y1, 'S11', 'S12'), (y2, 'S21', 'S22')):
        s.row(y, 14, XB, [('ter', 14)] + [('nc', x) for x, _ in B] + [('ter', XB)], BL, 1.6); t(4, y+16, a, 12, GR); t(XB+7, y+4, b, 12, GR, halo=0)
    t(504, y1-6, 'channel 1, 0.05 A', 12, BL, 400, 'end'); t(504, y2-6, 'channel 2, 0.05 A', 12, BL, 400, 'end')
    def reset(y, nm, rel):
        l(f'M{XB} {y}H88V{y+24}H100', BL); xs = [('no', 116)] + [('nc', x) for x, _ in rel]; s.row(y+24, 100, XB, xs + [('ter', XB)], BL, 1.5); s.ter(XB, y, BL)
        l(f'M116 {y+19}V{y+9}M109 {y+9}H123', BL, 1.4); t(80, y+30, nm, 12.5, BL, 600, 'end')
        for x, n in rel: t(x, y+42, n, 12, INK, 600, 'middle')
        t(XB+7, y+4, 'start', 12, GR, halo=0); t(XB+7, y+28, 'path', 12, GR, halo=0)
    reset(148, 'RESET M', [(190, 'K-S1a'), (265, 'K-S1b'), (340, 'K-S2a'), (415, 'K-S2b')])
    def out(y, k, c, lab, sub):
        """one output with one or two coils"""
        t(XE+8, y-9, f'output {k}', 12, BL)
        l(f'M{XE} {y}H{XE+22}', BL); s.no(XE+33, y, BL); l(f'M{XE+44} {y}H{XE+62}', BL)
        for i, (n, u) in enumerate(c):
            yy = y + (i - (len(c)-1)/2)*24; l(f'M{XE+62} {y}V{yy}H{XE+76}', BL); s.r(XE+76, yy-9, 16, 18, '#fff', BL, 1.5); l(f'M{XE+92} {yy}H{XE+102}M{XE+102} {yy-6}V{yy+6}', BL, 1.6); t(XE+110, yy+4.5, n, 12.5, INK, 600); t(XE+154, yy+4.5, u, 12, INK)
        if len(c) > 1: s.dot(XE+62, y, BL)
    out(94, 1, [('K-S1a', '24 V fridge, loading lift, hatch 1'), ('K-S1b', '24 V unloader, wall lift, hatch 2')], '', '')
    out(148, 2, [('K-S2a', 'in series with K-S1a'), ('K-S2b', 'in series with K-S1b')], '', '')
    # ---------- track loop
    d = 160; y3, y4 = y1+d, y2+d
    relay(66+d, 190+d, 'SR-T', 'track')
    l(f'M{XE-40} 190V{206}H70V{y4-8}', INK, 1.1, '5 3'); t(300, 202, 'outputs 3 and 4 of SR-M open the two channels of SR-T', 12, GR, 400, 'middle') if 0 else None
    X = [(70, 'SR-M', 'output 3', 'output 4'), (175, 'K4a', '', ''), (270, 'K-V1', '', ''), (340, 'K-V2', '', '')]
    for y, a, b in ((y3, 'S11', 'S12'), (y4, 'S21', 'S22')):
        s.row(y, 14, XB, [('ter', 14)] + [('no', x) for x, *_ in X] + [('nc', 425), ('ter', XB)], BL, 1.6); t(4, y+16, a, 12, GR); t(XB+7, y+4, b, 12, GR, halo=0)
    t(82, y3-14, 'output 3', 12, INK, 600); t(82, y4-12, 'output 4', 12, INK, 600)
    for y, n in ((y3, 'K4a'), (y4, 'K4b')): t(175, y-13, n, 12.5, INK, 600, 'middle')
    for x, n in ((270, 'K-V1'), (340, 'K-V2')): t(x, y3-13, n, 12.5, INK, 600, 'middle'); l(f'M{x} {y3-8}V{y4-5}', INK, 1.1, '5 3')
    l(f'M425 {y3-18}V{y4}', RD, 1.2, '4 3'); s.mush(425, y3-18, 14); t(444, y3-22, 'track', 12.5, RD, 600); t(444, y3-9, 'stop', 12.5, RD, 600)
    t(140, y4+16, 'both hatches open', 12, GR); t(258, y4+16, 'both 15 V supplies on', 12, GR)
    reset(148+d+4, 'RESET T', [(265, 'K-T1'), (340, 'K-T2')])
    out(94+d, 1, [('K-T1', 'both 15 V track supplies')], '', '')
    out(148+d, 2, [('K-T2', 'in series with K-T1')], '', '')
    for x, y, k in ((44, 70, 1), (XE-14, 94, 2), (XE-14, 148, 2), (150, 206, 2), (948, 104, 3), (150, y3-16, 4), (XE-14, 94+d, 5), (XE-14, 148+d, 5), (948, 120+d, 6)): s.n(x, y, k)
    svg = s.svg(0, 46, 960, 314)
    rows = [
     ['1', '0', 'Any one of the four buttons opens channel 1 and channel 2. The loop supply (24 V, 1 A, floating, 1 A fuse) drives 0.05 A through 35 m (115 ft) of 0.33 mm² (22 AWG): 1.8 Ω, 0.09 V lost.', 'Cable cut or loop supply lost: same effect as a press. The circuit must be closed to run.'],
     ['2', '20 ms', 'SR-M opens outputs 1 to 4. Outputs 1 and 2 each interrupt two 24 V coils, 2 x 15 mA; outputs 3 and 4 open both channels of SR-T.', 'One output welded: the other output drops the second relay of each pair.'],
     ['3', '30 ms', 'The springs of K-S1a to K-S2b open the 24 V of four machines and two hatches. Without 24 V the brake springs close by 80 ms, the hatch magnets let go and the unloader spring opens its plates.', 'One of a pair welded: the other cuts. The welded one keeps RESET M open.'],
     ['4', '40 ms', 'Second path: K4a and K4b are fed from the 24 V of hatch 1, which is now off. They drop, cut the rails that feed the hatch tracks and open SR-T once more.', 'Not needed for the stop: it covers a fault in outputs 3 and 4 of SR-M.'],
     ['5', '40 ms', 'SR-T opens its outputs; K-T1 and K-T2 lose their coil current.', 'As step 2: two outputs, two relays.'],
     ['6', '50 to 150 ms', 'K-T1 and K-T2 open both 15 V lines. The capacitors of command station and booster run empty in up to 100 ms. Allowed for all track dead: 0.25 s.', '<i>Boards empty more slowly than allowed: trains run on longer. To be measured on each of the three track outputs.</i>']]
    return page('How does one master stop button cut all machines and all track?', 'Two loops in a chain: the master loop drops the 24 V relays and also opens the track loop, which drops the 15 V relays.',
        svg + box(0, 366, 960, table(['', 'Time', 'What acts on what, after a master stop', 'If this step fails'], rows, (22, 84, 530, 324))) +
        box(0, 588, 960, '<ul><li><b>The track stop button</b> opens the track loop alone, steps 5 and 6: all track dead in 20 + 10 + 100 = 130 ms (allowed: 200 ms). Machines and hatches stay on.</li><li><b>The track loop also opens by itself</b> when a hatch leaves “open” (K4a, K4b) or a 15 V supply fails (K-V1, K-V2). A supply that returns can then not start a train: RESET T is needed.</li><li><b>No computer in either loop.</b> Opto-isolators across the coils of K-S1a, K-S1b and K-T1 report to the main computer by light, dark = “stopped”. It cannot feed a loop.</li></ul>'),
        'Drawn at rest: relays without power, buttons released. K-S and K-T: Omron G7SA-3A1B, three working contacts and one rest contact. Designed on paper. Times are allowances, to be measured; their basis is on the page of times. The guard beams proposed at B would add contacts to both channels of SR-T.')
