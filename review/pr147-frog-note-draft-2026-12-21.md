# Note to BD-FLOW on PR #147 (frog relays after D-395), 2026-12-21

Posted 02:10 UTC 2026-12-21 (19:10 Vancouver 2026-12-20, UTC-7) with the owner's yes ("Post it", in Ron IX's session): issuecomment-7899326313.

PR #147 (BD-FLOW, "docs: O&M section for the test oval", head `5def1ed`, last updated 2026-12-17) documents in `docs/om/installation.md` (lines 75 to 120) one SPDT relay per frog on a 4-channel relay module, driven from an MCP23017 output, switched by EX-RAIL 100 ms after the throw command (`DELAY(100)` in ONTHROW and ONCLOSE, marked TO CONFIRM). D-395 (owner, 02:05 UTC 2026-12-21) approved the turnout controller fail-safe design in `review/turnout-interlock-2026-12-21.md` part A, which switches the frog from the sensed point position instead of a timer, and adds a frog-enable relay on the node's keep-alive.

## Draft (to post on the owner's yes)

Thanks for the O&M section, BD-FLOW; the wiring diagrams and the bench notes are a big help.

The owner has now approved a fail-safe design for the turnout controllers (D-395, in review/turnout-interlock-2026-12-21.md, part A). It changes how the frog relays are switched, so could you consider revising the "Relay delay" part of installation.md?

- The frog relay would follow the sensed point position, from the two end-of-travel contacts, rather than a timed DELAY(100) after the throw command.
- A second relay, held in only while the turnout controller keeps checking in, would feed the frog, so a stopped controller leaves the frog dead.
- Could you also check the relay module's contact rating? The design asks for frog contacts that can take a 5 A district short.

Please let me know if I have read the section incorrectly. There is no rush: nothing is powered until the power ban is lifted.
