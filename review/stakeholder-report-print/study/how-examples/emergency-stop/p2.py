# page: station stop at A, the whole circuit
from kit import *
def make():
    s = S(); t, l = s.t, s.l
    # ---------------- left: button and safety relay
    s.r(122, 74, 128, 250, BG, INK, 1.6, 4); t(186, 91, 'Safety relay', 13, INK, 600, 'middle', 0); t(186, 106, 'of the loading lift', 12, GR, 400, 'middle', 0)
    s.mush(62, 82, 16); l('M62 82V262', RD, 1.2, '4 3')
    t(0, 66, '**Stop button at A**, latching', 12.5, RD)
    def loop(y, term, nm, yy=20):
        l(f'M122 {y}H14V{y+yy}H51', BL); s.nc(62, y+yy, BL); l(f'M73 {y+yy}H122', BL); s.ter(122, y, BL); s.ter(122, y+yy, BL)
        t(129, y+4, term[0], 12, GR, halo=0); t(129, y+yy+4, term[1], 12, GR, halo=0)
    loop(122, ('S11', 'S12'), ''); loop(176, ('S21', 'S22'), '')
    t(0, 116, 'channel 1', 12, BL); t(0, 170, 'channel 2', 12, BL)
    l('M150 142H196', BL); s.coil(204, 142, BL); l('M212 142H232V152', BL); s.zero(232, 152, BL); t(182, 136, 'KA', 12.5, INK, 600, 'middle', 0)
    l('M150 196H196', BL); s.coil(204, 196, BL); l('M212 196H232V206', BL); s.zero(232, 206, BL); t(182, 190, 'KB', 12.5, INK, 600, 'middle', 0)
    for y in (228, 250): l(f'M34 {y}H51', BL); s.nc(62, y, BL); l(f'M73 {y}H77', BL)
    t(80, 226, 'to the', 12, GR)
    s.tt(78, 241, ['fridge\'s'], 12, GR); t(80, 256, 'relay', 12, GR)
    # reset loop
    l('M122 278H14V304H34', BL); s.no(45, 304, BL); l('M56 304H86', BL); s.nc(97, 304, BL); l('M108 304H122', BL); s.ter(122, 278, BL); s.ter(122, 304, BL)
    l('M45 299V290M38 290H52', BL, 1.4); t(129, 282, 'start', 12, GR, halo=0); t(129, 308, 'path', 12, GR, halo=0)
    t(14, 272, 'RESET A', 12.5, BL, 600); t(97, 322, 'K-RUN', 12, INK, 600, 'middle'); t(97, 336, 'rest contact', 12, GR, 400, 'middle')
    s.tt(168, 262, ['24 V, 0.05 A', 'per loop', '(allowance)'], 12, GR, halo=0)
    # ---------------- contact band
    s.r(338, 52, 104, 268, '#fbfbff', BL, 1, 4, '4 3'); 
    
    l('M250 142H290V326H368V276M250 196H282V334H412V276', INK, 1.1, '5 3'); 
    for y0, y1 in ((60, 270),): l(f'M368 {y0+10}V{y1+6}M412 {y0+10}V{y1+6}', INK, 1.1, '5 3')
    t(368, 65, 'KA', 12.5, INK, 600, 'middle'); t(412, 65, 'KB', 12.5, INK, 600, 'middle')
    # ---------------- rows
    Y = (96, 160, 222, 276)
    M, B, C1, C2 = Y
    s.row(M, 300, 884, [('ter', 300), ('fuse', 322), ('no', 368), ('no', 412), ('no', 486), ('no', 546), ('dio', 600), ('res', 660), ('ter', 712)], INK, 2.2)
    t(294, M-24, '24 V', 13, INK, 600); t(294, M-10, 'F1, 3 A', 12, GR)
    t(486, M-15, 'K-P', 12.5, INK, 600, 'middle'); t(546, M-15, 'K-RUN', 12.5, INK, 600, 'middle'); t(600, M-12, '3 A', 12, GR, 400, 'middle')
    l(f'M634 {M}V{M-22}H649M671 {M-22}H688V{M}', INK, 1.4); s.no(660, M-22, INK, 1.4); t(660, M+19, '22 Ω', 12, INK, 600, 'middle'); s.dot(634, M); s.dot(688, M)
    t(660, M-36, 'bypass after 0.1 s', 12, GR, 400, 'middle')
    t(712, M-12, 'J2', 12, GR, 400, 'middle'); s.dot(746, M); l(f'M746 {M}V{M+12}M735 {M+12}H757M735 {M+17}H757M746 {M+17}V{M+26}', INK, 1.6); s.zero(746, M+26); t(730, M+30, '470 µF', 12, INK, 600, 'end')
    s.r(790, M-20, 66, 40, '#fff', INK, 1.5, 3); s.tt(823, M-4, ['motor driver', 'TMC2209'], 12, INK, 400, 'middle', 14, 0); s.c(902, M, 18, '#fff', INK, 1.8); t(902, M+5, 'M', 15, INK, 600, 'middle', 0); l(f'M856 {M-5}H886M856 {M+5}H886', INK, 1.6)
    t(960, M+34, 'lift motor, 1.0 A', 12.5, INK, 600, 'end')
    s.row(B, 300, 820, [('ter', 300), ('fuse', 322), ('no', 368), ('no', 412), ('no', 486), ('no', 546), ('coil', 684)], INK, 2.2)
    t(294, B-10, '24 V, 1 A', 12, GR); t(486, B-15, 'K-P', 12.5, INK, 600, 'middle'); t(546, B-15, 'K-RUN', 12.5, INK, 600, 'middle')
    l(f'M652 {B}V{B+24}H666M690 {B+24}H716V{B}', INK, 1.3); s.dot(652, B); s.dot(716, B); s.dio(660, B+24) if 0 else None
    s.a(f'<path d="M684 {B+18}L672 {B+24}L684 {B+30}zM672 {B+18}V{B+30}" fill="#fff" stroke="{INK}" stroke-width="1.3"/><path d="M694 {B+18}L706 {B+24}L694 {B+30}zM706 {B+30}V{B+18}l3 -3" fill="#fff" stroke="{INK}" stroke-width="1.3"/>'); l(f'M652 {B+24}H672M684 {B+24}H694M706 {B+24}H716', INK, 1.3)
    t(724, B+28, 'diode and 24 V zener', 12, GR); t(684, B-17, 'brake coil, 0.5 A', 12.5, INK, 600, 'middle')
    l(f'M820 {B-9}V{B+9}M826 {B-9}V{B+9}M826 {B}H852', INK, 1.6); s.zero(852, B); t(823, B-15, 'transistor, set by the lift board', 12, GR, 400, 'middle')
    for y, k, sw in ((C1, 1, 'S-CLR1'), (C2, 2, 'S-CLR2')):
        s.row(y, 300, 790, [('ter', 300), ('no', 368), ('no', 412), ('no', 530), ('no', 654), ('coil', 726)], BL, 1.6)
        t(294, y-10, '12 V', 12.5, BL, 600); t(452, y-15, ('cart at bottom or waiting place' if k == 1 else 'cart below the stop line'), 12, INK); t(654, y-15, f'K-H, pole {k}', 12.5, INK, 600, 'middle'); t(740, y-9, f'K-R{k}', 12.5, INK, 600); t(740, y+16, '30 mA', 12, GR); s.zero(790, y, BL)
    t(806, C1+6, 'K-R1 and K-R2: rail relays', 12, INK); s.tt(806, C1+22, ['K-H: hold relay of the', 'zone controller at A,', 'opened by its program'], 12, GR)
    # stop report, tapped behind output 2
    s.dot(458, B); l(f'M458 {B}V{B+22}H474', INK, 1.3); s.res(486, B+22); l(f'M498 {B+22}H512', INK, 1.3); s.dio(518, B+22); l(f'M524 {B+22}H538', INK, 1.3); s.zero(538, B+22); t(486, B+15, '4.7 kΩ', 12, GR, 400, 'middle') if 0 else None
    l(f'M519 {B+14}l5 -6M525 {B+15}l5 -6', RD, 1.2); t(552, B+20, 'opto-isolator to', 12, INK); t(552, B+33, 'input J6: “stop”', 12, INK); s.n(474, B+37, 7) if 0 else None
    # ---------------- rails
    R1, R2 = 344, 366
    s.row(R1, 560, 960, [('no', 646), ('no', 726)], GN, 3); s.row(R2, 560, 960, [('no', 646), ('no', 726)], GN, 3)
    t(554, R1+6, 'command station,', 12.5, INK, 600, 'end'); t(554, R1+21, '15 V DCC, both rails', 12, GR, 400, 'end')
    t(646, R1-14, 'K-R1', 12.5, INK, 600, 'middle'); t(726, R1-14, 'K-R2', 12.5, INK, 600, 'middle'); l(f'M646 {R1-9}V{R2-6}M726 {R1-9}V{R2-6}', INK, 1.1, '5 3')
    t(860, R1-8, 'track at the loading lift', 12.5, INK, 600, 'middle')
    # step numbers, as in the table
    for i, y in enumerate(Y): t(390, y+(17 if i else 17), f'output {i+1}', 12, BL, 400, 'middle')
    for x, y, k in ((22, 88, 1), (232, 124, 2), (726, C1-23, 3), (726, C2-23, 3), (696, C1-14, 4), (696, C2-14, 4), (454, M-16, 5), (454, B-16, 6), (770, R1-12, 3), (22, 326, 7)): s.n(x, y, k)
    svg = s.svg(0, 46, 960, 336)
    rows = [
     ['1', '0', 'The mushroom head pushes the bridges of four rest contacts off their seats directly, with no spring in between, and latches. Two contacts serve this relay, two the relay of the fridge.', 'One contact stuck: the other channel opens. <i>Head jammed or contacts fallen off: no stop; only a test press finds it.</i>'],
     ['2', '20 ms', 'KA and KB lose their coil current; their springs open all four outputs. Each output is a contact of KA in series with one of KB.', 'KA or KB welded: the other one opens the same four circuits.'],
     ['3', '30 to 70 ms', 'Outputs 3 and 4 open the two “lift clear” lines, 12 V, 30 mA each. K-R1 and K-R2 drop in 10 to 50 ms, depending on their coil protection, and open both rails, two contacts in series in each.', 'One rail relay welded: the other cuts. Its rest contact stays open, so the lift gets no permission for the next move.'],
     ['4', '20 to 40 ms', 'The zone controller at A reads both lines as open and drops K-H within 20 ms. RESET does not close K-H again, so the track stays dead.', '<i>An error in this program could let RESET A restart the train. A wired latch is recommended.</i>'],
     ['5', '25 to 63 ms', 'Output 1 opens lead J2, the supply of the motor driver only. The 470 µF still hold 0.13 J above 4.75 V, the least the driver accepts: used up in 5 ms at 24 W (full load), in 43 ms at 3 W (motor standing).', 'Frozen program, or K-P or K-RUN welded: no effect, output 1 lies ahead of them.'],
     ['6', '70 ms', 'Output 2 opens the brake circuit. The coil current dies against the 24 V zener, then springs press the disc shut (50 ms allowed): 0.5 Nm or more, against 0.048 Nm from cart and can, 10 times.', 'Brake transistor shorted: no effect, output 2 still cuts. <i>Brake worn out: the cart falls to the foam foot.</i>'],
     ['7', '0.14 to 0.2 s', 'The opto-isolator goes dark. The lift program reads J6 every 1 ms, needs three equal readings, then ends step and alive pulses. K-RUN drops 0.1 s later; its rest contact closes the start path.', 'K-RUN welded: rest contact open, RESET A refused.']]
    return page('How does the stop button at A stop a lift and the track beside it?', 'It opens two separate 24 V loops. A safety relay then opens the motor supply, the brake circuit and the rail relays, all by contacts.',
        svg + box(0, 388, 960, table(['', 'Time', 'What acts on what', 'If this step fails'], rows, (22, 80, 530, 328))),
        'Drawn at rest: relays without power, button released. K-P: permission relay, on only while the lift may move. K-RUN: alive relay, held by pulses of the running program. F1: fuse on the lift board. K-P, K-RUN, K-R: Omron G7SA. Designed on paper. Times from the press; their basis is on the page of times. Not selected yet: safety relay, button, brake.')
