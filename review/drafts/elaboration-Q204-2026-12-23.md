Q-204 asks two things about the four turnout nodes on the test oval: which 12 V supply feeds them (JQ-1), and what stops a node's Mega from misbehaving when its supply sags (JQ-3).

**JQ-1, the 12 V supply.**

The load:
- Each node (Mega, servo, frog relay, lamps, three RFID readers) draws about 5 W typical and about 14.7 W worst case at 12 V (every servo stalled, every lamp lit, every reader field on).
- Four nodes: about **20 W typical, about 58.7 W worst**.

The risk:
- The supply on the BOM and order list is one MEAN WELL **GST40A12, 40 W**. At the worst case it runs at 147 %, inside its overload "hiccup" band (105 to 150 %): it cuts out and restarts over and over, and all four nodes brown out together.
- Every option fails safe (the turnouts hold on the Peco spring, D-579, and nothing moves without power); the question is whether the nodes stay up under load.

The options:
- **(a) One GST60A12 (60 W)**: about 98 % at the worst case, just under its 63 W hiccup start, so no margin. Only if a bench measurement shows the real worst case is under about 48 W.
- **(b) Two GST40A12, two nodes each**: about 73 % each at the worst case. Margin, and one supply failing takes down two nodes, not four.
- **(c) One supply per node**: most margin, most parts and outlets.

Ron advises (b), or (a) if the bench measurement is under about 48 W. The barrel-to-screw adapter must then be rated at least 3.34 A (GST40A12) or 5 A (GST60A12); no rating is on any list yet (UNVERIFIED).

**JQ-3, brown-out.**

The risk:
- The Mega is specified only from **4.5 to 5.5 V**. Its factory brown-out reset trips at **2.7 V**. The node's 5 V regulator (OKI-78SR) has no stated undervoltage cut-off (UNVERIFIED), so when the 12 V sags (supply hiccup, a mains dip longer than the 15 ms hold-up) the Mega's 5 V falls slowly through the 4.5 to 2.7 V window.
- In that window the Mega can run wrong code while the servo and lamp rails, on their own regulator, are still live: a servo pulse or a relay change nobody asked for (J-2, SAFETY).

The options:
- **(a) Brown-out set to 4.3 V by fuse** at the bench (one ISP write per Mega, no part to buy): the Mega resets before it leaves its specified range.
- **(b) A supervisor chip per node**: a separate reset chip; a new part per node.
- **(c) Both.**

Ron advises (a): it closes the window with no new part. The item J action also gives the keep-alive timer its own undervoltage cut-off, and a bench test ramps the 12 V down and up slowly with a servo attached: the relay must open before the logic rail leaves 4.5 V and the servo must not move.

**What it settles.** The node supply order (what to buy) and the node drawing (supply, fusing, the fuse setting in the bench procedure).

Basis: system-review.md item J (J-2, J-10, the J-10 power table); D-204, D-329, D-397, D-540, D-579.
