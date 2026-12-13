// Prototypical service entrances for the block hut's real wiring.
// Owner, 2026-12-12 (relayed by Mom): "have the liitle bloick structures make the wiring enter the
// building in way that looks like a real building (outside PMT)".
// PMT = pad-mounted transformer outside the building (owner confirmed 2026-12-12: "Yes, pad-mounted transformer").
//
// Each back-wall cable notch gets a removable printed cover. The real cables run inside the cover,
// so it hides the bundle and works as a strain relief. Each cover stands on its own concrete pad
// (part of the base plate) and is held by two pegs in the pad, so it lifts off for service.
//   link  (12 V + RS-485/Cat5e): pad-mounted transformer box, a conduit riser to a meter base on the
//         wall, a ground rod, and a small comms entrance box. The cable leaves through the box's
//         end, toward the hut's end wall (Test Table Wiring's route for the hut link).
//   track (DCC tap + feeder): a signal-cable pull box with two conduits dropping to grade; the
//         cables leave through its back face, toward the track.
//   local (servo, IR, switch, lights): a junction box with conduit to grade; out through its back face.
// The notch positions keep DCC 75 mm edge to edge from the low-voltage leads (Test Table Wiring).
//
// Local axes for every cover: x along the wall, y = 0 at the wall's outer face (y grows away from
// the hut), z = 0 at the base plate's top. Units mm. HO 1:87.

SE_WALL = 1.2;      // printed wall of every cover
SE_PEG  = 1.8;      // peg diameter (pad holes are SE_PEG + 0.4)
SE_PEG_H = 2.5;

// [name, notch index into `notches`, cover outside w, d, h, exit side]
//   exit side: "end" = out through the +x end face, "back" = out through the face away from the wall
SE_COVERS = [
    ["track", 0, 22, 12, 14, "back"],
    ["link",  1, 18, 15, 15, "end"],
    ["local", 2, 28, 11, 12, "back"],
];

function se_cover(name) = [for (c = SE_COVERS) if (c[0] == name) c][0];
function se_pegs(w, d) = [[2.2, d - 2.2], [w - 2.2, d - 2.2]];

// Hollow cover: open on the wall side (lined up with the notch) and on its exit side, closed on top.
module se_shell(w, d, h, notch_w, notch_h, exit) {
    difference() {
        cube([w, d, h]);
        // cavity
        translate([SE_WALL, -0.01, -0.01]) cube([w - 2 * SE_WALL, d - SE_WALL + 0.01, h - SE_WALL + 0.01]);
        // exit opening
        if (exit == "end")  translate([w - SE_WALL - 0.1, SE_WALL, -0.01]) cube([SE_WALL + 0.2, d - 2 * SE_WALL, notch_h + 1]);
        if (exit == "back") translate([(w - notch_w) / 2, d - SE_WALL - 0.1, -0.01]) cube([notch_w, SE_WALL + 0.2, notch_h]);
    }
    // peg blocks in the back corners, with pegs down into the pad
    for (p = se_pegs(w, d)) translate([p[0], p[1], 0]) {
        translate([-2, -2, 0]) cube([4, 4, h - SE_WALL]);
        translate([0, 0, -SE_PEG_H]) cylinder(h = SE_PEG_H + 0.01, d = SE_PEG, $fn = 16);
    }
}

// Pad-mounted transformer, conduit riser, meter base, ground rod and comms box (link).
module se_link(notch_w, notch_h, wall_h) {
    c = se_cover("link"); w = c[2]; d = c[3]; h = c[4];
    // transformer cabinet: the hollow cover itself, with a hinged-door seam and a padlock hasp
    se_shell(w, d, h, notch_w, notch_h, c[5]);
    translate([w / 2 - 0.2, d - 0.01, 1]) cube([0.4, 0.3, h - 2]);            // door seam
    translate([w / 2 + 1, d - 0.01, h * 0.55]) cube([1.2, 0.6, 1.6]);         // hasp
    // conduit riser from the cabinet top up the wall to the meter base (1.6 mm, prints upright)
    translate([3, 1.2, h - 0.01]) cylinder(h = 0.38 * wall_h - h + 0.02, d = 1.6, $fn = 16);
    // meter base / disconnect on the wall (6 x 1.6 x 8), meter glass on its face
    translate([0, 0, 0.38 * wall_h]) {
        cube([6, 1.6, 8]);
        translate([3, 1.6, 4.5]) rotate([-90, 0, 0]) cylinder(h = 0.8, d = 3.6, $fn = 24);
    }
    // comms entrance box (telephone/RS-485 demarc), small, with a conduit up from the cabinet
    translate([w - 6, 0, 0.4 * wall_h]) cube([5, 1.4, 6]);
    translate([w - 3.5, 0.7, h - 0.01]) cylinder(h = 0.4 * wall_h - h + 0.02, d = 1.2, $fn = 12);
    // ground rod and clamp beside the cabinet, on a small foot joined to it (so it prints as one part)
    translate([-2.6, d - 4, 0]) cube([2.61, 3, 0.6]);
    translate([-1.6, d - 2.5, 0]) { cylinder(h = 3, d = 0.9, $fn = 12); translate([0, 0, 2]) cylinder(h = 0.8, d = 1.6, $fn = 12); }
}

// A conduit that rises from a box top and elbows into the wall face (y = 0).
module se_conduit_into_wall(x, top, rise, dia) {
    translate([x, 2.4, top - 0.01]) cylinder(h = rise, d = dia, $fn = 16);
    translate([x, 2.4, top + rise - dia / 2]) sphere(d = dia, $fn = 16);
    translate([x, 2.4, top + rise - dia / 2]) rotate([90, 0, 0]) cylinder(h = 2.41, d = dia, $fn = 16);
}

// Signal-cable pull box with two conduits dropping into it from the wall (track).
module se_track(notch_w, notch_h) {
    c = se_cover("track"); w = c[2]; d = c[3]; h = c[4];
    se_shell(w, d, h, notch_w, notch_h, c[5]);
    translate([1, d - 0.01, h - 3]) cube([w - 2, 0.4, 1.2]);                   // lid lip
    for (x = [w * 0.3, w * 0.7]) se_conduit_into_wall(x, h, 5, 1.8);
}

// Junction box with one conduit up the wall (local leads).
module se_local(notch_w, notch_h) {
    c = se_cover("local"); w = c[2]; d = c[3]; h = c[4];
    se_shell(w, d, h, notch_w, notch_h, c[5]);
    for (x = [3, w - 3]) translate([x, d - 0.01, h / 2]) rotate([-90, 0, 0]) cylinder(h = 0.5, d = 1.4, $fn = 12);  // cover screws
    se_conduit_into_wall(w / 2, h, 4, 1.6);
}
