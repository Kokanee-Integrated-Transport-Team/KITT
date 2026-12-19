# System review (Phase 5)

Not started (2026-12-18). Order of work:

1. **Power and protection**, first, after the 120 V fault: supplies, grounding, GFCI, isolation between CSB1, Pi and Mega, fusing, the track power stop, what is certified. Inputs: H2, Q-010 to Q-012, PR #147.
2. **Communications**: USB, I2C, RS-485, the CAN proposals (Q-024), DCC.
3. **The beer chain**: order (RFID, KITT LINK), fridge, elevator, train, lift, delivery.
4. **The full-size layout** (about 170 ft): wiring, inventory, ordering, power districts, detection, huts.
5. **KITT LINK** as the tool for development, testing, operation and design, with Cirkitt.

Method: run Cirkitt's build, checks and ERC entry points (`cirkitt_build`, `cirkitt_checks`,
`cirkitt_erc`) headless against the wiring model, raise findings with the Cirkitt contributor, and
write each consideration here with its reason, cost and the decision needed.
