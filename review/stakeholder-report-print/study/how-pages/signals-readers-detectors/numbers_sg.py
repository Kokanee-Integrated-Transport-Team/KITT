"""python -I numbers_sg.py : every calculated number of the signal, reader and detector pages, with its inputs. Writes numbers.json."""
import io, json, math, os
N = {}
def put(k, v, how): N[k] = [v, how]; return v
# --- lights
R, RON = 470, 3.25
for c, vf in (('red', 2.0), ('yellow', 2.4), ('green', 3.2)):
    put('I_' + c, round((5.0 - vf)/(R + RON)*1e3, 2), f'(5.0 - {vf}) / (470 + 3.25) ohm, mA'); put('I_%s_low' % c, round((4.8 - vf)/(R*1.05 + RON)*1e3, 2), '4.8 V, resistor +5 %'); put('I_%s_high' % c, round((5.2 - vf)/(R*.95 + RON)*1e3, 2), '5.2 V, resistor -5 %')
r, y, g = (N['I_' + c][0] for c in ('red', 'yellow', 'green'))
put('all12', round(4*(r + y + g), 1), 'all 12 signal lights, mA'); put('four_red', round(4*r, 1), 'four reds: all signals at Stop, mA'); put('block_fix', round(2*g + r + y, 1), 'block light P, 2, 3, 4, mA')
put('fault_all', round(N['all12'][0] + 2*N['block_fix'][0], 1), 'everything lit, two blocks, mA')
W28, W30, W24 = .213, .339, .0842        # ohm/m, handbook
wire = 2*.5*W28
for f, rf in (('0.25', 3.0), ('0.5', 1.17)): put('bridge_' + f, round(5/(RON + rf + wire), 2), f'+5 V on a light conductor, driver on: 5 V / (3.25 driver + {rf} fuse + {wire:.2f} cable), A'); put('short_' + f, round(5/(rf + wire), 2), '+5 V to 0 V at the mast foot, A')
put('P_res', round(r**2*R/1e3, 1), 'heat in the resistor of a red light, mW')
put('timer', round(.45*220e3*1e-6*1e3), '0.45 x 220 kohm x 1 uF, ms')
put('burst', round(4*9.17, 1), '4 copies x 9.17 ms, longest aspect packet, ms'); put('all48', round(48*.0367, 2), '48 signals once, s')
put('progress', round(.1 + .1 + .5 + .0367, 2), 'report 0.1 + main computer 0.1 + next repeat 0.5 + packet 0.037 s'); put('progress_mm', round(N['progress'][0]*154), 'mm at 154 mm/s')
# --- mast
for d, lab in ((2.0, '2m'), (1.0, '1m')):
    sl = (2.3 + .055 - 1.65)/d; put('car_hides_' + lab, round(55 + sl*(40 + 18)), 'eye 1.65 m, shelf 2.3 m, car 55 mm high and 36 mm wide, mast 40 mm from the track centre, mm'); put('edge_hides_' + lab, round((2.3 - 1.65)/d*100), 'mast 100 mm behind the shelf edge, no lip, mm')
# --- tag
V = 30*.44704/87.1*1e3; put('v30', round(V, 1), '30 mph / 87.1, mm/s')
for m in (10, 20, 30): v = m*.44704/87.1*1e3; put(f't_zone_{m}', round(35/v*1e3), f'35 mm zone at {m} mph scale ({v:.0f} mm/s), ms')
t30 = N['t_zone_30'][0]
for n in (1, 2, 3): put(f'attempt_{n}', math.floor(t30/(2*n + 1)), f'longest attempt so that two complete ones fit into {t30} ms with {n} readers taking turns: t / (2 x {n} + 1), ms')
put('loco', [round(5 + 2 + 2.54 + 2 + 1.5, 1), round(5 + 2 + 2.54 + 4 + 3, 1)], 'cork 5 + tie 2 + rail 2.54 + tag 2 to 4 + cover 1.5 to 3, mm'); put('car', [round(5 + 2 + 2.54 + 8 + 1.5, 1), round(5 + 2 + 2.54 + 12 + 3, 1)], 'the same with tag 8 to 12, mm')
b = lambda n: round(n*10/115200*1e3, 2); put('ser4', b(11 + 6 + 19), 'command 11 + acknowledge 6 + answer 19 bytes, ms'); put('ser7', b(11 + 6 + 22), 'the same, 7-byte number, ms')
# --- serial cable
bit = 1e6/115200; put('bit', round(bit, 2), 'us'); tau = 4700*110e-12*1e6; rise = tau*math.log(5/(5 - 3)); put('rise', round(rise, 2), 'us per metre until the input reads high (3.0 V): 4.7 kohm x 110 pF/m x ln(5/2)')
left = .5 - .021*9.5 - .125; put('left', round(left, 3), 'bit: 0.5 - 2.1 % x 9.5 bits - 1/8 sampling'); put('reach', round(left/(rise/bit), 1), 'm of cable that use up what is left')
for a, o, ar in ((22, .0530, .33), (24, .0842, .20), (26, .134, .13), (28, .213, .08)): put(f'drop{a}', [ar, round(2*o*.181*1e3), round(2*o*.181/5*100, 1)], 'mm2, mV, % at 1 m and 0.181 A')
put('can', [round(111/125, 2), round(135/125, 2)], '8-byte frame at 125 kbit/s without and with the most stuffing bits, ms'); put('can_load', round(16*10*135/125000*100), '% : 16 huts x 10 frames/s')
# --- detector
trip = {1: 8, 2: 4, 3: 2.5, 4: 1.9, 5: 1.5}; ax = 15/3300*1e3; put('axle', round(ax, 2), '15 V / 3.3 kohm, mA')
for t in (1, 2, 3, 4): put(f'x{t}', [round(k*ax/trip[t], 1) for k in (1, 2, 4)], f'axle, truck, car against {trip[t]} mA ({t} turns)')
put('R_max4', round(15/1.9, 1), 'kohm: largest resistance that reaches 1.9 mA at 15 V'); put('R_max1', round(15/8, 2), 'kohm at one turn')
put('heat', round(15**2/3300*1e3), 'mW per chip at 15 V'); put('heat22', round(22**2/3300*1e3), 'mW at 22 V'); put('fleet', round(152*ax/1e3, 2), 'A: 38 cars x 4 axles')
for v in (12, 14, 16): put(f'truck{v}', [round(2*v/3.3, 2), round(2*v/3.3/1.9, 1), round(2*v/3.3/8, 2)], 'mA, against 1.9 and 8 mA')
put('self', [round(5/330*1e3, 1), round(5/330*1e3/2*4, 1), round(5/330*1e3/2*4/8, 2)], 'mA pulse; mA-turns alternating with 4 turns; times the 8 mA-turns')
put('filter', round(10e3*.47e-6*1e3, 1), 'ms'); put('W_left', round(100 - 20 - 4.7, 1), 'ms left for the release time of the detector')
# --- blocks, map version 42
import sys; sys.path.insert(0, 'C:/Users/Matthew/Ron/out-2026-12-24/how-examples/dispatcher'); sys.dont_write_bytecode = True
from geo import P, PT, length
RD = {1: [(814, 296), (776, 147.8), (851.8, 161.1), (836, 147.5), (891.4, 212)], 2: [(707, 296), (891.4, 282), (604, 469.8), (568, 380), (549, 377.4)], 3: [(470, 386.2), (302, 386.2), (203.7, 368), (166.1, 297.2), (439, 296), (439.2, 314)]}
B = []
for ph, l in RD.items():
    for q in l:
        s = min(P, key=lambda s: min(math.dist(q, a) for a in PT[s])); p = PT[s]; i = min(range(len(p)), key=lambda i: math.dist(q, p[i])); d = sum(math.dist(a, c) for a, c in zip(p[:i], p[1:i + 1]))/36.1; L = length(s)/36.1
        if s == 'WE': L += length('WX')/36.1; d += length('WX')/36.1
        B.append([ph, s, round(L, 1), round(min(d, L - d), 2), q])
N['blocks'] = [B, 'phase, map section, length m, reader from the nearer end m, map point; map version 42, 36.1 units per metre']
json.dump(N, io.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numbers.json'), 'w', encoding='utf-8'), indent=0)
for k, v in N.items():
    if k != 'blocks': print(k, *v)
for x in B: print(x)
