# Sources, page 106 Reversing Sections: Wye Polarity (redrawn 27 December: actual wye, polarity change drawn)

| Fact | Source |
|---|---|
| Wye and kitchen-loop track geometry | layout-map/index.html line 202 (NB, NA, WYE, WTOP, WJ, WC, WLOW, S1, ARRS, N1) |
| Rail sides: offset from the direction each map path is written; the kitchen loop paths are written in one consistent sense, so side a is one rail all round; WYE arrives at WY.S against that sense (its side a meets the stem's side b) | calc for this page (g1map.View.rails) |
| Gaps P-G1 (568, 296), P-G2 (563, 312), P-G3 (556, 472) | [TD] lines 70 to 77; sample p43 |
| Settings: P-G1 and P-G3 M, P-G2 and P-G4 Y; U3 enters over P-G2 with Y, leaves over P-G3 with M, flip | [TD] section 3.3 (U3, U4, U7, U8) |
| Port Line reversing section 30.2 m gap to gap; 25.1 m free for the 20-car freight | [TD] section 1 and proof by length table |
| Output in MAIN_AUTO flips at the first check; output with fault and overcurrent switches off after about 5 ms; the flip must come first | [TD] section 4.3; fact sheet A F-02, F-26 |
| Decoders keep direction through the flip | [TD] section 4.3 |
| Auto-reverse beta in release notes; test T3; third output not chosen | [TD] section 4.2; fact sheet A H-14 |
| Short third side 1.45 m (triangle), 1.7 m (wye) | D-770; G-155 |
| Phase table (rail cuts, outputs, trains change direction) | [TD] section 2.3 |
| Wellness reversing section 11.4 m, W-G1 to W-G4, both hatches inside | [TD] lines 25, 70 to 77; G-152, G-153 |
