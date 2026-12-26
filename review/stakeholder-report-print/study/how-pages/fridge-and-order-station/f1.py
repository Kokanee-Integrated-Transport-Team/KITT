"""Pair 1: store and cold."""
from scene import *
def a():
    s = S(462, 588); K, X0, Y0 = .432, 158, 116; px = lambda x: X0 + x*K; py = lambda y: Y0 + y*K
    s.add(f'<g transform="translate({X0} {Y0}) scale({K})">' + scene(CANS, 0, flap(14.5)) + f'<rect x="0" y="-250" width="285" height="246" fill="#fff" stroke="{BL}" stroke-width="3" stroke-dasharray="14 9"/></g>')
    s.t(px(142), py(-165), 'small fridge', 12.5, BL, 600, 'middle'); s.t(px(142), py(-128), 'not selected', 12, BL, 400, 'middle')
    # air: down one port, up the other
    for x, y1, y2 in ((62, -78, 62), (222, 62, -78)): s.ar(px(x), py(y1), px(x), py(y2), BL, 2)
    s.t(px(142), py(-18), 'fan, 2 ports', 12, BL, 400, 'middle')
    def L(y, k, head, sub, tx, ty): s.n(9, y - 4, k); s.t(24, y, head, 12.5, INK, 600); s.tt(0, y + 17, sub, 12, dy=14.5, head=0); s.lead(24 + len(head)*6.6 + 4, y - 4, tx, ty)
    L(24, 5, 'Cold source', ['complete small fridge,', '250 high allowed'], px(6), py(-205))
    L(116, 3, 'Foam', ['25 at the sides,', '50 at top, bottom', 'and back'], px(14), py(25))
    L(206, 1, 'Nine ramps', ['4\u00b0, 24 cans of', '355 mL, 9.4 kg'], px(150), py(LEFT[1][1] + 7))
    L(290, 2, 'Kicker', ['30\u00b0 wedge at each', 'turn'], px(46), py(LEFT[2][1] - 17))
    L(372, 6, 'Temperature', ['sensor in the box,', 'place not fixed'], px(40), py(620)); s.c(px(42), py(620), 3.6, BL, BL, 0)
    L(462, 7, 'Barrel', ['one pocket, lets out', 'one can at a time'], px(190), py(930))
    xr = 344; s.n(xr + 9, 126, 4); s.t(xr + 24, 130, 'Clear door', 12.5, INK, 600); s.tt(xr, 147, ['whole front, taken', 'off in this view;', 'opened to refill'], 12, head=0)
    s.t(xr, 240, 'Shaft of the', 12, INK); s.t(xr, 254, 'loading lift', 12, INK); s.lead(xr - 3, 244, px(350), py(300))
    s.t(xr, 440, 'Flap', 12.5, INK, 600); s.tt(xr, 455, ['11 g, closes by its', 'own weight'], 12, head=0); s.lead(xr - 3, 437, px(258), py(915))
    s.t(xr, 517, 'Cart of the lift', 12.5, INK, 600); s.lead(xr - 3, 514, px(385), py(955))
    # dimensions
    y = py(1018) + 17; s.dim(px(0), y, px(285), y, '285', ty=y + 14); s.t(px(300), y + 14, 'mm', 12, GR)
    x = px(285) + 56; s.l(px(285) + 3, py(0), px(285) + 6, py(0), GR); s.ar(px(-9), py(0), px(-9), py(1018), INK, .9, 1); s.t(px(-15), py(800), '1018', 12.5, INK, 400, 'middle', rot=-90)
    T = table(['', 'Part', 'How it works', 'Value'], [
     ['1', '<b>Ramps</b>', 'Each can rolls down by its own weight and rests against the can below it. No drive, no shelf to push. The lowest can always leaves first, so the oldest is served first.', '0.27 N pull per can'],
     ['2', '<b>Kickers</b>', 'Turn the can round onto the next ramp. Without them the cans jammed in the computer model.', '30\u00b0'],
     ['3', '<b>Foam box</b>', 'XPS foam between a 3 mm outer sheet and a printed PETG lining, which stands water.', '32 W leak in, all sides'],
     ['4', '<b>Clear door</b>', 'Two 3 mm acrylic panes with air between, held by a magnetic gasket. Largest heat leak. A switch on the door stops the barrel.', 'half of the leak'],
     ['5', '<b>Cold source</b>', 'A complete compressor fridge stands on top. A fan blows its cold air down one port; warmed air returns through the other. No refrigerant line is cut.', '32 W or more, all the time'],
     ['6', '<b>Temperature</b>', 'A resistor that changes with temperature reports to the board of the fridge. A reading no real box can have counts as a fault.', '4 \u00b0C (39 \u00b0F), to be confirmed'],
     ['7', '<b>Outlet</b>', 'Barrel and flap: the flap keeps damp room air out. How they work: next pair of pages.', '2 to 3 W']], (20, 84, 285, 91))
    B = ul(['<b>Refilling:</b> the open door blocks the barrel. Cans are laid on the free upper ramps and roll down to the others. Who refills, and how the cans are counted, is open.',
            '<b>Why cold matters for the machine:</b> room air at 22 \u00b0C and 50 % humidity gives off water on everything below 11 \u00b0C. Every litre of air kept out is water kept off the cans, the barrel and the track.',
            '<b>Why the door is in front:</b> the back is out of reach once the box stands beside the lift. All service is done through the door.',
            '<b class="rd">Too wide for its place:</b> the box needs 285 mm (11 1/4 in) between wall and lift; about 248 mm (9 3/4 in) is left there (estimate, to be measured).',
            '<b class="rd">Emergency stop:</b> the barrel stops, the 120 V of the fridge stays on. Unplug it before reaching in.'])
    return page('How does the fridge store 24 cans and keep them cold?', 'The cans roll down nine ramps by their own weight. Cold air from a small fridge on top is blown past them, and 25 to 50 mm of foam keeps it in.',
        s.at(0, 48) + box(480, 50, 480, T) + box(480, 424, 480, B), NEXT + 'Front view, door taken off, to scale, mm. Design figures of the fridge designer, not constructed or tested. Heat and dew point: calculated on the next page. Not selected: small fridge, fan, temperature sensor.')
def b():
    # plan section
    s = S(340, 330); K = .86; X0, Y0 = 34, 40; px = lambda x: X0 + x*K; py = lambda y: Y0 + y*K       # y: 0 front, 246 back
    s.r(px(0), py(0), 285*K, 246*K, FOAM, GR, 1.4); s.r(px(30), py(18), 225*K, (246 - 53 - 18)*K, AIR, GR, 1)
    s.r(px(0), py(0), 285*K, 18*K, '#fff', GR, 1); s.r(px(0), py(0), 285*K, 3*K, '#bcd', INK, .8); s.r(px(0), py(15), 285*K, 3*K, '#bcd', INK, .8)
    cy = 28 + 72; s.r(px(BX - 38), py(28), 76*K, 144*K, '#8a8d97', INK, 1.1); s.r(px(BX - 33), py(cy - 61), 66*K, 122*K, AM, AMD, 1.4, 5); s.t(px(BX), py(cy) + 4, 'can', 12.5, INK, 600, 'middle', 0)
    s.r(px(48), py(cy - 61), 66*K, 122*K, PALE, AMD, 1.4, 5); s.t(px(81), py(cy) + 4, 'can', 12.5, INK, 400, 'middle', 0)
    s.r(px(BX - 3), py(172), 6*K, 90*K, '#fff', INK, 1); s.r(px(BX - 9), py(246), 18*K, 14*K, GR, INK, 1); s.r(px(BX - 21), py(260), 42*K, 49*K, INK, INK, 1, 2); s.t(px(BX), py(286) + 4, 'motor', 12, '#fff', 600, 'middle', 0)
    s.dim(px(0), 24, px(285), 24, '285, wall to lift'); s.ar(18, py(0), 18, py(246), INK, .9, 1); s.t(12, py(123), '246', 12.5, INK, 400, 'middle', rot=-90); s.ar(18, py(246), 18, py(309), INK, .9, 1); s.t(12, py(278), '63', 12.5, INK, 400, 'middle', rot=-90)
    s.t(px(15), py(140), '25', 12, INK, 400, 'middle', 0); s.t(px(270), py(140), '25', 12, INK, 400, 'middle', 0); s.t(px(120), py(224) + 4, 'back, 50 foam', 12, INK, 400, 'middle', 0)
    s.t(px(8), py(262) + 6, 'shaft 5, stainless,', 12); s.t(px(8), py(262) + 21, 'flexible coupling', 12); s.lead(px(8) + 103, py(262) + 2, px(BX - 2), py(238))
    H = table(['Face', 'Area', 'Build-up', 'U', 'Leak'], [
      ['Clear door', '0.29 m\u00b2', '2 acrylic panes, air gap', '2.8', '14.6 W'], ['Wall and lift side', '0.50 m\u00b2', '25 mm foam', '1.08', '9.7 W'], ['Back', '0.29 m\u00b2', '50 mm foam', '0.59', '3.1 W'], ['Top and bottom', '0.14 m\u00b2', '50 mm foam', '0.59', '1.5 W'],
      ['Outlet flap', '', 'figure of the designer', '', '2 to 3 W'], ['<b>Sum</b>', '', 'the designer states 32 W', '', '<b>31 to 32 W</b>']], (104, 52, 146, 36, 72), (4,))
    C = table(['Refill of 24 warm cans, 22 to 4 \u00b0C', 'Extra', 'Total'], [['cold again in 24 h', '7 W', '39 W'], ['cold again in 12 h', '15 W', '47 W'], ['cold again in 6 h', '30 W', '62 W']], (236, 50, 50), (1, 2))
    # thermistor
    g = S(300, 196); x0, y0, W_, H_ = 36, 14, 252, 146; fx = lambda T: x0 + (T + 40)/100*W_; fy = lambda v: y0 + (3.3 - v)/3.3*H_
    f = lambda T: (lambda r: 3.3*r/(r + 10))(10*math.exp(3950*(1/(T + 273.15) - 1/298.15)))
    g.r(x0, fy(3.3), W_, fy(f(-30)) - fy(3.3), '#fbe3e6'); g.r(x0, fy(f(50)), W_, fy(0) - fy(f(50)), '#fbe3e6')
    for v in (0, 1, 2, 3): g.l(x0, fy(v), x0 + W_, fy(v), LG, .8); g.t(x0 - 5, fy(v) + (7 if v == 3 else 4), str(v), 12, GR, 400, 'end')
    for T in (-40, -20, 0, 20, 40, 60): g.t(fx(T), y0 + H_ + 15, str(T).replace('-', '\u2212'), 12, GR, 400, 'middle')
    g.p('M' + 'L'.join(f'{fx(T):.1f} {fy(f(T)):.1f}' for T in range(-40, 61, 2)), BL, 2.2); g.c(fx(4), fy(f(4)), 4, BL, '#fff', 1.3); g.t(fx(4) + 8, fy(f(4)) - 3, '4 \u00b0C: 2.41 V', 12.5, INK, 600)
    g.t(fx(24), fy(3.2) + 8, 'open wire 3.3 V: fault', 12, RD, 600, 'middle'); g.t(fx(-37), fy(.36), 'shorted wire 0 V: fault', 12, RD, 600); g.t(fx(60), y0 + H_ + 30, 'temperature, \u00b0C', 12, GR, 400, 'end'); g.t(x0 - 5, fy(3.3) + 1, 'V', 12, GR, 400, 'end')
    F = table(['What fails', 'What would happen', 'What prevents it'], [
     ['Sensor wire shorted', 'reads \u201cvery hot\u201d: cooling never stops, cans freeze and split', 'below 0.87 V (warmer than 50 \u00b0C) = fault: cooling off, message, a person clears it'],
     ['Sensor wire cut', 'reads \u201cvery cold\u201d: beer gets warm', 'above 3.14 V (colder than \u221230 \u00b0C) = fault, message. Several readings in a row are needed'],
     ['Compressor starts too soon', 'it stalls against its own pressure', 'minimum off time after every stop and every start of the board; length: from the data sheet of the fridge'],
     ['Refrigerant leaks', 'R600a, usual in this size, burns', 'type read from the rating plate first; relay box, fan and switches that spark stay outside the cold space'],
     ['Port cut into a cooling line', 'fridge destroyed, gas escapes', 'ports only where the walls of the chosen model hold no tubing'],
     ['Fridge itself fails', 'beer gets warm', 'temperature shown on the screen; limit for the message not set yet']], (134, 190, 270))
    N = ul(['<b>Two ways to control the cold, not decided:</b> (a) the fridge keeps its own thermostat and the board only measures; (b) the board switches the fridge through a plug-in relay box that is off without its 5 V signal. The faults in the table count for (b). In (a) they only give a message.',
            '<b>Air flow:</b> 32 W carried with 5 K difference needs 18 m\u00b3/h (11 cfm) through each port; with 3 K, 30 m\u00b3/h (18 cfm).',
            '<b>To fit 248 mm:</b> every ramp becomes 37 mm shorter. Over nine ramps this costs the room of about 5 of the 24 cans, or the box becomes taller.'])
    N2 = '<h2>Tests</h2>' + ul(['<b>Before purchase:</b> refrigerant, tubing, output at 4 \u00b0C.', '<b>Empty box</b> for 24 h, power measured: leak in W.', '<b>24 warm cans:</b> hours until the last one has 4 \u00b0C.', '<b>Sensor wire</b> cut, then shorted: cooling off, message.'])
    return page('How does the fridge store 24 cans and keep them cold? In detail', 'The heat balance decides which small fridge is large enough: 32 W to hold the temperature, 39 W or more to cool a full refill within a day.',
        box(0, 50, 340, '<h2>Plan section through the barrel <span>mm</span></h2>') + s.at(0, 62) + box(352, 50, 420, '<h2>Heat that leaks in <span>room 22 \u00b0C, box 4 \u00b0C</span></h2>' + H) + box(352, 222, 336, C) +
        box(700, 214, 260, '<h2>What the board reads <span>volts</span></h2>') + g.at(668, 230) + box(352, 316, 306, N2) + box(790, 50, 170, '<h2>How it is calculated</h2>Leak = area x U x 18 K<br>1/U = foam / 0.033 + 0.17<br>One can: 0.355 kg x 4.18 x 18 K = 27 kJ<br>U in W/m\u00b2K. Foam, films, door and beer (as water): textbook values') +
        box(0, 424, 612, F) + box(632, 436, 328, N), 'Plan to scale; gap between the panes not recorded, drawn as 12. Box sizes, foam and 32 W: fridge designer. Curve and limits in volts: 10 k\u03a9 sensor, B = 3950, as an example, with 10 k\u03a9 to 3.3 V; not selected. Fault limits: condition of the design approval. Nothing is constructed or measured.')
