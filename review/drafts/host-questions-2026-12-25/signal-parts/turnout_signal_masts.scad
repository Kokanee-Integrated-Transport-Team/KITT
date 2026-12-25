// KITT turnout signal masts, second draft (host, 2026-12-25): one mast per signal, only the lights it needs,
// lights follow CROR. entry = high mast, two sets; main = high mast, one set, A plate; siding = short mast, one set.
// Starts from hardware/3d/turnout-signal/turnout_signal.scad (led_size = 5). DRAFT: not printed, not tested.
// Export one part:  openscad -D 'part="housing2"' -o housing2.stl turnout_signal_masts.scad
// Parts: housing1 housing2 cover1 cover2 mast_high mast_low foot base a_plate   (print orientation)
//        led board resistors resistors3 a_paint   (pictures only)     check = overlaps in the assembled masts (must be empty)
// Shelf: drill a 12 mm hole under each foot, so the cable tie sits inside it. Print the masts with a 5 mm brim.
// Units: mm.
part = "housing2";
$fn = 64; eps = 0.01;

// one 5 mm LED: common size, MEASURE ONE FIRST
led_d = 5.0; led_rim_d = 5.8; led_rim_t = 1.0; led_len = 8.6;

wall = 1.2; t_face = 2.5; cav = 4.5; pitch = led_rim_d + 0.9;
head_w = led_rim_d + 0.4 + 2 * wall;      // 8.6
sock_h = 5.5;                             // block that takes the mast
set_h = 3 * pitch; set_gap = 5; top_t = 1.2;
shell_d = cav + t_face;                   // 7.0
cover_t = 1.2;
lens_out = led_len - led_rim_t - t_face;  visor = lens_out + 0.3;
function head_h(n) = sock_h + n * set_h + (n - 1) * set_gap + top_t;
function lens_z(s, i) = sock_h + s * (set_h + set_gap) + pitch * (i + 0.5);

mast_od = 4.0; mast_bore = 2.6; mast_y = shell_d / 2; mast_in = 3.5; foot_in = 4.0;
expo_high = 45; expo_low = 15;            // mast you can see
foot_l = 22; foot_w = 16; foot_h = 15; foot_top = 5; base_t = 2; base_l = 38; lip_h = 3; fit = 0.2;

module rbox(w, l, h, r) { translate([0, 0, 0]) linear_extrude(h) offset(r) square([w - 2 * r, l - 2 * r], center = true); }

module housing(n) {                       // assembled: x across, y = 0 back to shell_d face, z up
    difference() {
        translate([-head_w / 2, 0, 0]) cube([head_w, shell_d, head_h(n)]);
        for (s = [0 : n - 1]) translate([-head_w / 2 + wall, -eps, lens_z(s, 0) - pitch / 2]) cube([head_w - 2 * wall, cav + eps, set_h]);
        if (n > 1) translate([-1.6, -eps, sock_h + set_h - 1]) cube([3.2, 3, set_gap + 2]);
        for (s = [0 : n - 1], i = [0 : 2]) translate([0, cav - 1, lens_z(s, i)]) rotate([-90, 0, 0]) cylinder(d = led_d + 0.25, h = t_face + 2);
        translate([0, mast_y, -eps]) cylinder(d = mast_od + 0.25, h = mast_in + eps);
        translate([0, mast_y - 0.6, 0]) cylinder(d = mast_bore, h = sock_h + 1);
    }
    for (s = [0 : n - 1], i = [0 : 2]) translate([0, shell_d - eps, lens_z(s, i)]) rotate([-90, 0, 0]) intersection() {
        difference() { cylinder(d = led_d + 2.3, h = visor); translate([0, 0, -1]) cylinder(d = led_d + 0.7, h = visor + 2); }
        translate([-6, -6, -1]) cube([12, 7, visor + 2]);
    }
}
module cover(n) {                         // assembled: y from -cover_t to 0, lip goes into the housing
    translate([-head_w / 2, -cover_t, 0]) cube([head_w, cover_t, head_h(n)]);
    for (s = [0 : n - 1]) translate([-head_w / 2 + wall + 0.15, -eps, lens_z(s, 0) - pitch / 2 + 0.15]) cube([head_w - 2 * wall - 0.3, 0.9, set_h - 0.3]);
}
module mast(e) { difference() { cylinder(d = mast_od, h = e + mast_in + foot_in); translate([0, 0, -1]) cylinder(d = mast_bore, h = e + mast_in + foot_in + 2); } }
module foot() {
    difference() {
        rbox(foot_w, foot_l, foot_h, 1);
        translate([0, 0, -eps]) rbox(foot_w - 2 * wall, foot_l - 2 * wall, foot_h - foot_top, 0.4);
        translate([0, 0, foot_h - foot_in]) cylinder(d = mast_od + 0.25, h = foot_in + 1);
        cylinder(d = mast_bore + 0.4, h = foot_h);
    }
}
module base() {
    lw = foot_w - 2 * wall - 2 * fit; ll = foot_l - 2 * wall - 2 * fit;
    difference() {
        union() { rbox(foot_w, base_l, base_t, 2); rbox(lw, ll, base_t + lip_h, 0.4); }
        translate([0, 0, base_t]) rbox(lw - 2.4, ll - 2.4, lip_h + 1, 0.3);
        for (s = [-1, 1]) translate([0, s * (base_l / 2 - 4), -1]) cylinder(d = 3.4, h = 5);     // two M3 screws
        translate([0, 0, -1]) cylinder(d = 5.2, h = 5);                                          // wires, down through the shelf
        for (s = [-1, 1]) translate([-2.5, s * 5 - 0.8, -1]) cube([5, 1.6, 5]);                   // cable tie, so a pull does not reach the joints
    }
}
module a_plate() {                        // flat plate with a raised A and a clip for the mast behind it
    difference() {
        union() { translate([-4.3, -4.3, 0]) cube([8.6, 8.6, 1.2]); translate([-3.2, -4.3, 0]) cube([6.4, 8.6, 4.2]); }
        translate([0, 5, 1.2 + mast_od / 2 + 0.1]) rotate([90, 0, 0]) cylinder(d = mast_od + 0.1, h = 10);
        translate([-1.7, -5, 3]) cube([3.4, 10, 3]);
        translate([0, 0, -eps]) mirror([1, 0, 0]) linear_extrude(0.5) text("A", size = 6, halign = "center", valign = "center", font = "Arial:style=Bold");
    }
}
module led() { cylinder(d = led_rim_d, h = led_rim_t); cylinder(d = led_d, h = led_len - led_d / 2); translate([0, 0, led_len - led_d / 2]) sphere(d = led_d); }
module board() { difference() { translate([-6.2, -9.2, 0]) cube([12.4, 18.4, 1.2]); for (s = [-1, 1]) translate([0, s * 8.4, -1]) cylinder(d = 1.2, h = 4); translate([-6.3, -3.5, -1]) cube([1.9, 7, 4]); } }   // rests on the lip of the base; notch for the wires
module resistors(n = 6) { for (i = [0 : n - 1]) translate([0, (i - (n - 1) / 2) * 2.54, 2.4]) rotate([0, 90, 0]) { cylinder(d = 2.2, h = 6, center = true); cylinder(d = 0.6, h = 9, center = true); } }

module leds(n) { for (s = [0 : n - 1], i = [0 : 2]) translate([0, cav - led_rim_t, lens_z(s, i)]) rotate([-90, 0, 0]) led(); }
module mast_check(n, e) {                 // any solid left here = two parts want the same space
    z0 = base_t; zm = z0 + foot_h - foot_in; zh = zm + foot_in + e;
    intersection() { base(); translate([0, 0, z0]) foot(); }
    intersection() { translate([0, 0, zm]) mast(e); translate([0, 0, z0]) foot(); }
    intersection() { translate([0, 0, zm]) mast(e); translate([0, -mast_y, zh]) housing(n); }
    intersection() { housing(n); cover(n); }
    intersection() { housing(n); leds(n); }
    intersection() { cover(n); leds(n); }
    intersection() { translate([0, 0, z0 + lip_h]) { board(); resistors(); } translate([0, 0, z0]) foot(); }
    intersection() { translate([0, 0, z0 + lip_h]) { board(); resistors(); } base(); }
}
if (part == "housing1") rotate([90, 0, 0]) housing(1);
if (part == "housing2") rotate([90, 0, 0]) housing(2);
if (part == "cover1") translate([0, 0, cover_t]) rotate([90, 0, 0]) cover(1);
if (part == "cover2") translate([0, 0, cover_t]) rotate([90, 0, 0]) cover(2);
if (part == "mast_high") mast(expo_high);
if (part == "mast_low") mast(expo_low);
if (part == "foot") translate([0, 0, foot_h]) rotate([180, 0, 0]) foot();
if (part == "base") base();
if (part == "a_plate") a_plate();
if (part == "led") led();
if (part == "board") board();
// cutaway for the wiring picture, in assembled position: everything behind the middle (y < 0) is taken off
module back_off(h) { difference() { children(); translate([-60, -60, -1]) cube([120, 60, h]); } }
if (part == "cut_housing2") difference() { housing(2); translate([-2.1, -1, -1]) cube([4.2, 1 + mast_y - 0.3, sock_h + 1.01]); }
if (part == "cut_mast") back_off(80) mast(expo_high);
if (part == "cut_foot") back_off(40) foot();
if (part == "cut_base") back_off(40) base();
if (part == "cut_shelf") back_off(40) difference() { translate([-26, -30, 0]) cube([52, 60, 9]); translate([0, 0, -1]) cylinder(d = 12, h = 12); }
if (part == "resistors") resistors();
if (part == "resistors3") resistors(3);
if (part == "a_paint") mirror([1, 0, 0]) translate([0, 0, 0.1]) linear_extrude(0.5) text("A", size = 5.9, halign = "center", valign = "center", font = "Arial:style=Bold");  // the letter, painted black
if (part == "check") { mast_check(2, expo_high); translate([40, 0, 0]) mast_check(1, expo_low); }
echo(head_w = head_w, h1 = head_h(1), h2 = head_h(2), depth = shell_d + visor + cover_t, mast_high = expo_high + mast_in + foot_in, mast_low = expo_low + mast_in + foot_in,
     tall_entry = base_t + foot_h + expo_high + head_h(2), tall_main = base_t + foot_h + expo_high + head_h(1), tall_siding = base_t + foot_h + expo_low + head_h(1));
