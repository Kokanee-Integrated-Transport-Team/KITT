// KITT track supports, simple 3D models. Sizes in mm, estimates only. Not for construction.
// part: "H" beam hanger, "R" cross rail, "S" straight deck, "C" corner deck, "bay" one bay
part = "bay";
rail = 2300; deck_top = rail - 15; deck_t = 18; car_h = 82; st = 41;
beam = 2591; beam_w = 710; pitch = 3050; lip_h = 100; lip_t = 12;
deck_b = deck_top - deck_t; car_b = deck_b - car_h; trap_b = car_b - st;

module strut(l, h = st) { difference() { cube([l, st, h]); translate([-1, 2.7, 2.7]) cube([l + 2, st - 5.4, h]); } }
module post(z0, z1) { translate([-st / 2, -st / 2, z0]) cube([st, st, z1 - z0]); }

// track runs along x
module carriers(l, half) { for (s = [-1, 1]) translate([0, s * half - st / 2, car_b]) strut(l, car_h); }
module deck(l, w) {
  translate([0, -w / 2, deck_b]) cube([l, w, deck_t]);
  for (s = [-1, 1]) translate([0, s * (w / 2 + lip_t / 2) - lip_t / 2, deck_b]) cube([l, lip_t, deck_t + lip_h]);
}
module hanger() {
  for (x = [-250, 250]) {
    for (y = [-170, 170]) translate([x, y, 0]) {
      post(trap_b, beam);
      translate([-40, -75, beam - 8]) cube([80, 150, 8]);
    }
    translate([x + st / 2, -230, trap_b]) rotate([0, 0, 90]) strut(460);
  }
}
// spans along y, from beam 8 (y = 0) to beam 9
module cross_rail(z = 2800, span = 2340, wall_gap = 530) {
  translate([st / 2, 0, z]) rotate([0, 0, 90]) strut(span, car_h);
  for (s = [-1, 1]) translate([0, span - wall_gap + s * 290, 0]) post(trap_b, z);
  translate([st / 2, span - wall_gap - 340, trap_b]) rotate([0, 0, 90]) strut(680);
}
// quarter turn from the x leg to the y leg, centre of the curve at (r, r)
module corner(r = 559, w = 250) {
  translate([0, 0, deck_b]) linear_extrude(deck_t) intersection() {
    translate([-w / 2, -w / 2]) square(750 + w / 2);
    difference() {
      translate([-w / 2, -w / 2]) square(750 + w / 2);
      translate([r, r]) circle(r = r - w / 2, $fn = 96);
      translate([r, w / 2]) square([750, 750]);
      translate([w / 2, r]) square([750, 750]);
    }
  }
}

if (part == "H") hanger();
if (part == "R") cross_rail();
if (part == "S") deck(1525, 250);
if (part == "C") corner();
if (part == "bay") {
  color("gainsboro") for (x = [0, pitch]) translate([x - beam_w / 2, -600, beam]) cube([beam_w, 1200, 200]);
  color("slategray") { for (x = [0, pitch]) translate([x, 0, 0]) hanger(); carriers(pitch, 105); }
  color("tan") for (i = [0, 1]) translate([i * 1525 + 1, 0, 0]) deck(1523, 250);
}
