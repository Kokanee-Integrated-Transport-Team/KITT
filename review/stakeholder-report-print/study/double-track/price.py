"""price.py: track, turnouts and price of the three layouts (calc only). Unit prices and the piece rule are those of
study/layout-study/prices.json ("rule", "unit_prices", "pieces", "base_per_phase"); the flex track alternative is the host's
invoice figure of $8.97 per metre (rev100/pages/980-prices/sources.md line 44). Canadian dollars, before tax and shipping.
Piece rule (prices.json pieces, for example siding_kitchen_south): per turnout one turnout, one hut, one hut box, one fuse;
per metre of the piece flex track, shelf and cable; per block one detector and one reader."""
import os, sys, json
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import geom
PJ = json.load(open(os.path.join(H, '..', 'layout-study', 'prices.json')))
UP = PJ['unit_prices']; PC = PJ['pieces']; BASE = PJ['base_per_phase']
lo = lambda k: UP[k]['low']; hi = lambda k: UP[k]['high']
TURN = (lo('turnout') + lo('hut') + lo('hut_box') + lo('fuse'), hi('turnout') + hi('hut') + hi('hut_box') + hi('fuse'))
PER_M = (lo('flex') + lo('shelf') + lo('cable'), hi('flex') + hi('shelf') + hi('cable'))
PER_M_INV = (8.97 + lo('shelf') + lo('cable'), 8.97 + hi('shelf') + hi('cable'))
BLOCK = (lo('detector') + lo('reader'), hi('detector') + hi('reader'))
def mid(a): return (a[0] + a[1]) / 2
def fmt(a): return f'${a[0]:,.0f} to ${a[1]:,.0f} (middle ${mid(a):,.0f})'
def piece(n_turn, metres, blocks, per_m=PER_M):
    return tuple(n_turn * TURN[i] + metres * per_m[i] + blocks * BLOCK[i] for i in (0, 1))
def tot(p): return (p['total']['low'], p['total']['high'])

if __name__ == '__main__':
    L = geom.layout('DT'); AD = geom.layout('AD'); m = lambda d: geom.metres(d)
    new_m = m(L['B1']) + m(L['B2']) + m(L['B3']) + m(L['XD1']) + m(L['XD2'])
    p2 = lambda n: geom.track_table(n)[0][2]
    gone_m = new_m - (p2('DT') - p2('AD')) - m(AD['WB'])          # WLOW, the shorter WC and the redrawn corner of A; WB is in the double_C credit
    print(f'DT new track: B {m(L["B1"]) + m(L["B2"]) + m(L["B3"]):.2f} m + X1 {m(L["XD1"]):.2f} m + X2 {m(L["XD2"]):.2f} m = {new_m:.2f} m; track that goes besides WB: {gone_m:.2f} m (WLOW {m(AD["WLOW"]):.2f} m, WC shorter by {m(AD["WC"]) - m(L["WC"]):.2f} m, the rest from the redrawn corner of A)')
    print(f'unit rule: per turnout {fmt(TURN)}; per metre {PER_M[0]:.2f} to {PER_M[1]:.2f} (flex at the invoice figure: {PER_M_INV[0]:.2f} to {PER_M_INV[1]:.2f}); per block {BLOCK[0]:.2f}')
    dt = piece(5, new_m, 6); dt_inv = piece(5, new_m, 6, PER_M_INV)
    ts_credit = TURN; trk_credit = (gone_m * PER_M[0], gone_m * PER_M[1]); wb = tot(PC['double_C'])
    print('DT piece (5 turnouts T2, X1 x2, X2 x2; track as above; 6 blocks):', fmt(dt), '| with flex at $8.97/m:', fmt(dt_inv))
    print('credits: west siding piece double_C (in the report):', fmt(wb), '; turnout TS with its hut (calc, same unit rule; the report row has no breakdown):', fmt(ts_credit), '; track', f'{gone_m:.2f} m:', fmt(trk_credit))
    for ph in ('2', '3'):
        b = BASE[ph]['report_total']; base = (b['low'], b['high'])
        d = tuple(base[i] + dt[i] - wb[i] - ts_credit[i] - trk_credit[i] for i in (0, 1))
        sl = tuple(base[i] + tot(PC['turn_TB'])[i] + (tot(PC['turn_TS'])[i] if ph == '3' else 0) for i in (0, 1))
        print(f'Phase {ph}: as drawn {fmt(base)} | two short links {fmt(sl)} | double track {fmt(d)}')
