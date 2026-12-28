// KITT tag reader cover: a tray and a lid for one PN532 V3 board, in a pocket under the track.
// DRAFT, nothing printed yet. Measure one real board first and change the two lines below.
board = [42.7, 40.4, 4.0];   // maker's guide, UNVERIFIED
gap   = 0.5;                 // free space on every side
wall  = 1.6; floor_t = 1.0; lid_t = 1.0; cable_w = 8;
part  = "both";              // "tray", "lid" or "both"
// Print in plain PETG or PLA. No carbon-filled or metal-filled filament, no screws: metal weakens the reading.
in_ = [board[0] + 2*gap, board[1] + 2*gap];  out = [in_[0] + 2*wall, in_[1] + 2*wall];
h_in = board[2] + gap;                       // so the whole box is floor + h_in + lid = 6.5 mm
$fn = 40;
module rr(s, h, r=2) { linear_extrude(h) offset(r) square([s[0]-2*r, s[1]-2*r], center=true); }
module tray() difference() {
  rr(out, floor_t + h_in);
  translate([0, 0, floor_t]) rr(in_, h_in + 1, 1);
  translate([in_[0]/4, -out[1]/2, floor_t + h_in/2 + 1]) cube([cable_w, 3*wall, h_in + 2], center=true);   // way out for the cable
  for (s = [-1, 1]) translate([s*in_[0]/2, 0, floor_t + h_in - 1.2]) rotate([90, 0, 0]) cylinder(d=1.2, h=12, center=true);  // the lid clicks in here
}
module lid() { rr(out, lid_t);
  for (s = [-1, 1]) translate([s*(in_[0]/2 - 0.7), 0, lid_t]) { translate([0, 0, 0.8]) cube([1.0, 11, 1.6], center=true);
    translate([s*0.45, 0, 1.2]) rotate([90, 0, 0]) cylinder(d=0.9, h=11, center=true); } }
if (part != "lid") tray();
if (part != "tray") translate([part == "both" ? out[0] + 6 : 0, 0, 0]) lid();
