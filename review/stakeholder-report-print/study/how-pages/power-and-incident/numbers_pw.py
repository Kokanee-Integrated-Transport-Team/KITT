# python -I numbers_pw.py : every calculated figure of the power and incident pages, from named inputs
R = {20: .0333, 18: .0210, 16: .0132, 14: .0083, 12: .0052}   # ohm/m copper, 20 C (16 and 14: full-size-phase1-system 3.4; others: standard AWG area, 0.0172 ohm mm2/m)
def drop(awg, L, I): return 2*L*R[awg]*I
if __name__ == '__main__':
    print('-- mains')
    out = {'2 x 15 V': 15*(3.40+4.15), '4 machines 24 V': 24*(2.0+3.0+1.6+2.2), '2 hatches 24 V, no motor': 24*1.2, 'huts 12 V': 12*2.68, 'hatch controllers 12 V': 12*1.2, 'zone A, B 12 V': 12*3.4, 'stop loops': 24*.34, 'hut 0': 9*.10, 'charger': 13.6*.3, 'computer': 5.1*5}
    s = 0
    for k, v in out.items(): s += v; print(f'{k:28s}{v:7.1f} W out {v/.85:7.1f} W in {v/.85/120:5.2f} A')
    print('sum', round(s, 1), 'W out', round(s/.85), 'W in', round(s/.85/120, 2), 'A')
    pl = 2*75+4*40+4*100+2*72+24+27+9+4; print('plates', pl, 'W out', round(pl/.85), 'in', round(pl/.85/120, 2), 'A')
    pf = 40/.85/115/1.0; print('PF from GST40A 1.0 A at 115 V', round(pf, 2), 'bound', round(s/.85/pf/120, 1), 'A')
    print('leak 120 V each', .75/2, '4:', 4*.375, '11:', 11*.375, 'inrush 4:', 4*35, '11:', 11*35)
    print('-- 15 V'); print('sup1', 3+.25+.15, (3.4/5), 'sup2', 4.15, 4.15/5, 'as shipped', 5+.25+.15, 10.15)
    print('KT two contacts', .2*3.4, .2*4.15, 'lead 1 m', drop(16, 1, 4.15))
    for I in (2, 3): print('A at', I, [round(x, 3) for x in (drop(16, .5, I), drop(14, 10, I), drop(16, 2, I), drop(20, .3, I))], 'sum', round(drop(16, .5, I)+drop(14, 10, I)+drop(16, 2, I)+drop(20, .3, I), 3), 'eight contacts', 8*.1*I)
    rw = (drop(16, .5, 1)+drop(14, 10, 1)+drop(16, 2, 1)+drop(20, .3, 1)); print('loop wires', rw, '+contacts', rw+.8, '+driver', rw+1.05, 'prospective A', 15/(rw+.8), 15/(rw+1.05))
    print('RailSync', (15-1.6)/2800*1000, (15-.4)/2800*1000, 'tap', (15-1.45)/1020*1000, (15-.7)/1020*1000, 'axle', 15/3300*1000)
    print('standing', 12*.014, 28*15/3300, 40*.014, 152*15/3300)
    print('driver heat', [I*I*.2*1.25 for I in (2, 3)])
    print('-- 24 V')
    for n, L, I in (('fridge', 8, 2.0), ('loading lift', 8, 3.0), ('unloader', 8, 1.6), ('wall lift', 8, 2.2)):
        c = drop(16, L+.5, I); print(n, 'cable', round(c, 2), round(c/24*100, 1), '% contacts', .2*I, 'at block', round(24-c-.2*I, 2), round((c+.2*I)/24*100, 1), '%')
    c = 12*R[18]*.6; print('hatch 12 m there and back', c, c/24*100)
    for a in (18, 16, 14, 12): print('AWG', a, 'max m at 3 A: 5 %', round(1.2/(2*R[a]*3), 1), '8 %', round(1.92/(2*R[a]*3), 1), 'R/m', R[a])
    for a, L in ((16, 12), (14, 20), (12, 30)): print(a, L, round(drop(a, L, 3), 2), round(drop(a, L, 3)/24*100, 1))
    lp = 2*8.5*R[16]+.2; print('short at machine: loop', lp, 'ohm', 24/lp, 'A;  60 C factor', 1+.00393*40, 'loss 60C', drop(16, 8.5, 3)*(1+.00393*40)/24*100)
    print('-- 12 V'); d = .61+1.502+.543; print('5 V sum', d, d*5, d*5/.85, d*5/.85+.5, (d*5/.85+.5)/12); t = .39+.34+.25; print('typ', t, t*5/.85, t*5/.85/12)
    for a, L in ((18, 12), (18, 17), (16, 27), (14, 43)): print(a, L, round(drop(a, L, 1.34), 2), round(drop(a, L, 1.34)/12*100, 1), 'hut sees', round(12-drop(a, L, 1.34)-.4, 2))
    print('zone 7 m 1.7 A', drop(18, 7, 1.7), drop(18, 7, 1.7)/12*100, 'fuse share', 1.34/2, 1.7/2, 'hiccup', 3.34*1.05, 3.34*1.5)
    print('short at hut 12 m', 2*12*R[18], 12/(2*12*R[18]))
    print('-- incident'); print('peak', 120*2**.5, 'ratio to 37 V', 120*2**.5/37, 'to 15', 120*2**.5/15)
    print('tap at 120', 120/1020*1000, 'W each', (120/1020)**2*510, 'with 262 ohm fuse', 120/1282*1000, (120/1282)**2*510, 'railsync', 120/2800*1000, (120/2800)**2*1800, (120/2800)**2*1000, 'axle 3.3k at 120', 120/3300*1000, 120**2/3300, 'half wave cap', .5*330e-6*(120*2**.5)**2)
