# Draft follow-up to BD-FLOW on PR #147 (hardware frog path, D-397), 2026-12-21

Not posted. It posts under the owner's login, and D-398's standing permission covers only assignment notices, so it waits for the owner's yes.

Follows the 02:10 UTC note (issuecomment-7899326313), which asked BD-FLOW to switch the frog from the sensed point position. D-397 (owner, 02:10 UTC 2026-12-21, Q-115) then added that the route relay follows the point contacts directly in hardware, not through the MCP23017. PR #147's `docs/om/installation.md` (lines 81 and 111) drives each frog relay from an MCP23017 output (`SET(T1_RELAY_PIN)`). Basis: `review/nano-node-lamps-i2c-can-2026-12-21.md`, section 3 and adversarial check item 10; D-328 (a mismatched pair cannot short).

## Draft (to post on the owner's yes)

One more point on the frog relays, BD-FLOW, following my note above. The owner has since approved an addition to the turnout design (D-397): the frog route relay should be switched by the point contacts directly in hardware, rather than through an MCP23017 output as in installation.md.

The reason is the I2C bus. If it hangs, an MCP23017 output can stay where it was while the points move, so a frog could be left set against its points and short. Wired straight from the end-of-travel contact, the relay always follows the points, whatever the controller is doing. The MCP23017 can still read the same contacts to report the position.

Could you consider showing that wiring in the frog relay section? Please let me know if I have misread how the relay module is driven.
