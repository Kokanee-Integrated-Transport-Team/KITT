"""Sums behind waiting-with-can.md. Paper model: every input is an estimate or a setting read from a file, nothing is measured.
mm, s, kg, N, W. Run: python -I waiting_model.py
Speeds and ramps: firmware/beer_elevator/main.py (PR 189): 150 mm/s, 25 mm/s for the last 100 mm, 250 mm/s2.
Heights: 0 = top of rail, cart = top of the cart floor. Floor to rail 2300, cart floor 92 above the room floor at the bottom (drawing of page 23)."""
import math
FAST, SLOW, ACC = 150.0, 25.0, 250.0
BOT, WAIT, Z2, Z1, TOP = -2300 + 92, -150, -110, -100, 24
CAN, PART, HOP, RAILTOL, SWTOL, RUNON = 66, 4, 2, 5, 4, 15


def trip(d, slow=100.0, stop=True):
    x = t = 0.0; v = 5.0; dt = 1e-4
    while x < d:
        goal = SLOW if stop and x >= d - slow else FAST
        v = min(goal, v + ACC*dt) if v < goal else max(goal, v - ACC*dt)
        x += v*dt; t += dt
    return t


print('1. CLEARANCE, highest point of cart and can against the top of the rail, worst case')
print(f'  waiting at {WAIT}: can top {WAIT + CAN}; worst {WAIT + CAN + PART + 10 + SWTOL + RAILTOL + HOP}  (window 10, bracket 4, rail height 5, part above the can 4, hop 2)')
print(f'  runaway cut at Z1 {Z1}: can top {Z1 + CAN}; worst after the run-on of {RUNON}: {Z1 + CAN + PART + SWTOL + RUNON + HOP + RAILTOL}')
print(f'  cams: Z1 pressed over {TOP - Z1} travel, Z2 over {TOP - Z2}; with 10 reserve {TOP - Z1 + 10} and {TOP - Z2 + 10}')
r = 40/(2*math.pi)/1000; g = 9.81
print('\n2. BRAKE 0.5 Nm on the belt pulley, radius %.2f mm' % (r*1000))
for can, cart in ((.372, .4), (.5, .4), (.372, 1.0), (.5, 1.0)):
    m = can + cart
    print(f'  can {can}, cart {cart} kg: {m*g:.1f} N, {m*g*r:.3f} Nm, margin {0.5/(m*g*r):.1f}; fall from the waiting place {(WAIT - BOT)/1000:.2f} m: {m*g*(WAIT - BOT)/1000:.0f} J, {math.sqrt(2*g*(WAIT - BOT)/1000):.1f} m/s')
m = .772; eff = m + 8e-6/r**2
for d in (.05, .1):
    fall = .5*g*m/eff*d*d*1000
    print(f'  motor and brake lose power together, brake grips after {d*1000:.0f} ms: standing cart drops {fall:.0f} mm; rising cart at 150 mm/s runs on under {150*d + 0.2:.0f} mm, one going down {150*d + fall + 0.5*((.15 + g*m/eff*d)**2)/((.5/r - m*g)/eff)*1000:.0f} mm')
print('\n3. CAN GETS WARM, 355 mL, 4 C at the start')
area = math.pi*.066*.123 + 2*math.pi*.033**2; C = .355*4190 + 15
for h, room in ((10, 22), (14, 24)):
    print(f'  {h} W/m2K, room {room} C:', ', '.join(f'{x} min {room - (room - 4)*math.exp(-h*area/C*60*x):.1f} C' for x in (1, 5, 10, 15, 20, 30)))
print('\n4. MOTOR THAT HOLDS WITHOUT A BRAKE, both windings, copper loss only')
for i, w in ((1.0, 1.5), (1.2, 1.5), (1.2, 2.8)): p = 2*i*i*w; print(f'  {i} A, {w} ohm: {p:.1f} W, about {p*7:.0f} K above the room at 7 K/W')
print('\n5. TIMES with the speeds of the program')
up, tw, wt = trip(TOP - BOT), trip(WAIT - BOT), trip(TOP - WAIT)
print(f'  bottom to top {up:.1f}; bottom to waiting place {tw:.1f}; waiting place to top, or back, {wt:.1f} (slow part 60 mm: {trip(TOP - WAIT, 60):.1f}); top past Z2 without a stop {trip(TOP - Z2, stop=False):.1f}')
# changed by the checker: wake = feed back 0.3, motor on 0.1, brake off 0.1; grip = brake on before the motor goes off; mid = 10 mm into the window at 25 mm/s;
# msg = both clear lines seen, DONE, CS off, RELEASE on its way. All (E).
chk, can, pause, relay, wake, off, mid, grip, msg = 2.0, 8.0, .7, .5, .5, .2, .4, .2, .6
rest = can + pause + off + grip + msg + relay
print(f'  not in the first version: wake {wake}, brake off {off}, middle of the window {mid}, brake on {grip}, messages {msg}')
for n, a, b in (('old', off + up, up), ('new', wake + wt, up), ('further', wake + wt, wt + mid)):
    print(f'  {n:<8} check {chk} + up {a:.1f} + can {can} + pause {pause} + down {off + b:.1f} + brake {grip} + messages {msg} + relay test {relay} = {chk + a + b + rest:.1f} s')
w6, u6 = trip(TOP - WAIT, 60), trip(TOP - BOT, 60)
print(f'  new, slow part 60 mm: {chk + wake + w6 + u6 + rest:.1f} s; further, slow part 60 mm: {chk + wake + 2*w6 + mid + rest:.1f} s')
f, conf, pr = 10.0, 1.3, 2.0
aw = pause + f + conf + off + tw + mid + .3 + pr
print(f'  order to fridge until AT WAIT: {aw:.1f} s; needed 36 s before the car is at its mark (RELEASE), so at the latest {aw + 36:.0f} s before it')
print(f'  train already standing at A, order to departure: {pause + f + conf + off + up + up + rest:.0f} s; with the return to the waiting place {pause + f + conf + off + up + wt + mid + rest:.0f} s')
gone = 20.6
print(f'  after a departure, next can AT WAIT: cart was at the bottom {max(gone, pause + f + conf) + off + tw + mid + .3 + pr:.0f} s, cart was at the waiting place {gone + wake + tw + aw:.0f} s')
print('\n5b. PROGRAM RUNS THE MOTOR TOO FAST, cut after 0.1 s; can top against the rail, worst case (shaft wall 55 mm from the track centre, floor tips only at +24)')
for v in (150, 300, 450): print(f'  {v} mm/s: cut at Z2 {Z2 + CAN + PART + SWTOL + HOP + RAILTOL + .1*v:+.0f}, cut at Z1 {Z1 + CAN + PART + SWTOL + HOP + RAILTOL + .1*v:+.0f} mm; cart floor {Z1 + SWTOL + RAILTOL + .1*v:+.0f}')
print('\n5c. FORCE OF THE CART ON A HAND, up, pulley 6.37 mm, less 7.6 N of weight')
for t in (.3, .45): print(f'  motor {t} Nm: {t/r - 7.6:.0f} N')
print('\n5d. BRAKE LET GO BY A SHORTED TRANSISTOR, motor off for 0.3 s, brake opens after 0.05 s: drop %.0f mm, speed %.1f m/s' % (.5*g*m/eff*.25**2*1000, g*m/eff*.25))
print('\n6. UNLOADING AT B: 2 + 8 + 10 + 6 = 26 s, relay tests 0.8 = 26.8 s, messages 0.6 = 27.4 s; wall lift down 45, tray 5, up 45, tests 1.4 = %.0f s' % (96.4))
