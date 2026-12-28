# Sources, page 106 Reversing Sections: Wye Polarity (redrawn 27 December: actual wye, polarity change drawn)

| Fact | Source |
|---|---|
| Wye and kitchen-loop track geometry | layout-map/index.html line 202 (NB, NA, WYE, WTOP, WJ, WC, WLOW, S1, ARRS, N1) |
| Rail sides: offset from the direction each map path is written; the kitchen loop paths are written in one consistent sense, so side a is one rail all round; WYE arrives at WY.S against that sense (its side a meets the stem's side b) | calc for this page (g1map.View.rails) |
| Gaps P-G1 (568, 296), P-G2 (563, 312), P-G3 (556, 472) | [TD] lines 70 to 77; sample p43 |
| Settings: P-G1 and P-G3 M, P-G2 and P-G4 Y; U3 enters over P-G2 with Y, leaves over P-G3 with M, flip | [TD] section 3.3 (U3, U4, U7, U8) |
| Port Line reversing section 29.7 m gap to gap as drawn (P-G3 at 556, 472, no south triangle), 24.6 m free for the 5.1 m train; 30.2 m and 25.1 m with the arrival leg drawn for the south triangle | [TD] lines 47 to 48 ("the ways are 29.7 m and 11.4 m. With the arrival leg drawn for TS the first becomes 30.2 m") and line 79 (P-G3 without TS at 556, 472); calc 29.7 - 5.1 |
| Labels moved off the rails: Nelson Line above the rails, P-G3 with a leader, section set to the bottom right | drawing fix (Fable check 27 December) |
| Why it matters (table): cuts made when the track is laid; cutting laid track at 2.3 m avoided; cuts marked on the shelf before the track is laid | [TD] section 2.2 ("Mark them on the real shelf after measuring, before the track is laid") and 2.3; host mark p50 |
| Output in MAIN_AUTO flips at the first check; output with fault and overcurrent switches off after about 5 ms; the flip must come first | [TD] section 4.3; fact sheet A F-02, F-26 |
| Decoders keep direction through the flip | [TD] section 4.3 |
| Auto-reverse beta in release notes; test T3; third output not chosen | [TD] section 4.2; fact sheet A H-14 |
| Short third side 1.45 m (triangle), 1.7 m (wye) | D-770; G-155 |
| Phase table (rail cuts, outputs, trains change direction) | [TD] section 2.3 |
| Wellness reversing section 11.4 m, W-G1 to W-G4, both hatches inside | [TD] lines 25, 70 to 77; G-152, G-153 |
