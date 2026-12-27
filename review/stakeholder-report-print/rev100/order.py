"""Page order of the revised report (D-824): (contents group, folder under pages/, title in the footer and the contents).
P = portrait written page, L = landscape diagram page (the comment after each line; the page.py decides by using port() or land()).
Writer groups: A track power, B turnouts, C signals, D detection and stopping, E loading lift and fridge, F unloader and
order station, G layout, hatch arrangements and wall hatches, H stop chain, control and software, Z front and back."""
STAMP = 'KITT stakeholder report, revision of 28 December 2026'
ORDER = [
    ('', '000-cover', 'Cover'),                                                                   # P  Z
    ('', 'CONTENTS', 'Contents'),                                                                 # P
    ('System', '010-status', 'Status of Each Subsystem'),                                         # P  Z
    ('System', '011-system-diagram', 'System: Hardware, Power and Logic'),                        # L  Z
    ('System', '012-beer-sequence', 'Beer Delivery Sequence'),                                    # L  Z
    # G: layout and options
    ('Layout and Options', '100-layout-map', 'Layout Plan by Phase'),                              # L  G
    ('Layout and Options', '101-phases', 'Phases: What Each Phase Adds'),                          # P  G
    ('Layout and Options', '102-layout-options', 'Layout Options: Price and Beer Delivery Time'),   # L  G
    ('Layout and Options', '103-hatch2-arrangements', 'Hatch 2: Track Arrangements Through the Wall'),  # L  G
    ('Layout and Options', '104-hatch2-moves', 'Hatch 2: What Moves With Each Arrangement'),       # L  G
    ('Layout and Options', '105-hatch2-triangle', 'Hatch 2: Triangle Option'),                     # L  G (held: the host confirms which triangle)
    ('Layout and Options', '106-reversing', 'Reversing Sections: Wye and Triangle'),               # L  G
    ('Layout and Options', '107-supports', 'Track Supports'),                                      # L  G
    # A: track power
    ('Track Power', '200-power-intro', 'Track Power and DCC'),                                     # P  A
    ('Track Power', '201-power-hardware', 'Track Power: Hardware, Power and Logic'),                # L  A
    ('Track Power', '202-power-distribution', 'Power Distribution From the Wall'),                 # L  A
    ('Track Power', '203-power-outputs', 'Track Outputs, Feeders and Rail Cuts'),              # L  A
    ('Track Power', '204-power-24v', '24 V Supplies to the Beer-Handling Equipment'),              # L  A
    ('Track Power', '205-power-sequence', 'Track Power: Trip, Stop and Return'),                   # P  A
    ('Track Power', '206-power-open', 'Track Power: Failures, Conflicts, Not Known'),              # P  A
    # H: stop chain
    ('Stops and Safety', '300-stop-intro', 'Stop Chain'),                                          # P  H
    ('Stops and Safety', '301-stop-hardware', 'Stop Chain: Hardware, Power and Logic'),            # L  H
    ('Stops and Safety', '302-stop-ladder', 'Stop Chain: Contacts and Relays'),                    # L  H
    ('Stops and Safety', '303-stop-timing', 'Stop Chain: What Each Stop Removes, and How Fast'),   # P  H
    ('Stops and Safety', '304-stop-return', 'Return After a Stop'),                                # P  H
    ('Stops and Safety', '305-stop-open', 'Stop Chain: Failures, Conflicts, Not Known'),           # P  H
    # H: control and communications
    ('Control and Communications', '310-control-intro', 'Control Hardware and Communications'),   # P  H
    ('Control and Communications', '311-control-hardware', 'Control: Hardware, Power and Logic'),  # L  H
    ('Control and Communications', '312-control-links', 'Links: Serial, CAN, USB and Sockets'),    # L  H
    ('Control and Communications', '313-control-hut0', 'Hut 0 and the Control Enclosure'),         # L  H
    ('Control and Communications', '314-control-open', 'Control: Failures, Conflicts, Not Known'), # P  H
    # B: turnouts
    ('Turnouts', '400-turnout-intro', 'Turnout Assembly'),                                         # P  B
    ('Turnouts', '401-turnout-overview', 'Turnout: Parts at the Track'),                           # L  B
    ('Turnouts', '402-turnout-hardware', 'Turnout Hut: Hardware, Power and Logic'),                # L  B
    ('Turnouts', '403-turnout-hut', 'Turnout Hut: Inside'),                                        # L  B
    ('Turnouts', '404-turnout-wiring', 'Turnout to Hut: Wiring'),                                  # L  B
    ('Turnouts', '405-turnout-move', 'Turnout Move: Steps and Checks'),                            # L  B
    ('Turnouts', '406-turnout-frog', 'Frog Relays and Points Proving'),                            # L  B
    ('Turnouts', '407-turnout-failures', 'Turnout: Controller, Cable and Supply Failures'),         # P  B
    ('Turnouts', '408-turnout-two', 'One Controller for Two Turnouts'),                            # P  B
    ('Turnouts', '409-turnout-open', 'Turnout: Conflicts and Not Known'),                          # P  B
    # C: signals and block lights
    ('Signals and Block Lights', '500-signal-intro', 'Turnout Signals'),                           # P  C
    ('Signals and Block Lights', '501-signal-places', 'Signals: Where They Stand'),                # L  C
    ('Signals and Block Lights', '502-signal-aspects', 'Signals: Aspects'),                        # L  C
    ('Signals and Block Lights', '503-signal-hardware', 'Signals: Hardware, Power and Logic'),     # L  C
    ('Signals and Block Lights', '504-signal-wiring', 'Signal Wiring: Mast to Hut'),               # L  C
    ('Signals and Block Lights', '505-block-lights', 'Block Lights: Hardware, Power and Logic'),   # L  C
    ('Signals and Block Lights', '506-signal-open', 'Signals: Failures, Conflicts, Not Known'),    # P  C
    # D: detection, RFID, stopping at the lifts
    ('Detection and Stopping', '600-detect-intro', 'Occupancy Detection and Train Identification'),  # P  D
    ('Detection and Stopping', '601-detect-hardware', 'Occupancy Detection: Hardware, Power and Logic'),  # L  D
    ('Detection and Stopping', '602-rfid-hardware', 'Tag Readers: Hardware, Power and Logic'),      # L  D
    ('Detection and Stopping', '603-rfid-places', 'Tag Readers and Detectors: Where They Sit'),     # L  D
    ('Detection and Stopping', '604-stopping', 'Stopping the Beer Car at Its Mark'),                # L  D
    ('Detection and Stopping', '605-stopping-rails', 'Dead Rails and Run-On at A and B'),           # L  D
    ('Detection and Stopping', '606-barrier-arms', 'Barrier Arms at the Lifts'),                    # L  D
    ('Detection and Stopping', '607-detect-open', 'Detection and Stopping: Failures, Conflicts, Not Known'),  # P  D
    # E: loading lift and fridge
    ('Loading Lift and Fridge', '700-lift-intro', 'Loading Lift at A'),                             # P  E
    ('Loading Lift and Fridge', '701-lift-hardware', 'Loading Lift: Hardware, Power and Logic'),    # L  E
    ('Loading Lift and Fridge', '702-revh-board', 'Lift Control Board Rev H'),                      # L  E
    ('Loading Lift and Fridge', '703-lift-rails', 'Rails at A and the Lift Lock'),                  # L  E
    ('Loading Lift and Fridge', '704-lift-sequence', 'Loading Lift: Sequence'),                     # L  E
    ('Loading Lift and Fridge', '705-lift-open', 'Loading Lift: Failures, Conflicts, Not Known'),   # P  E
    ('Loading Lift and Fridge', '710-fridge', 'Fridge: Hardware, Power and Logic'),                  # L  E
    ('Loading Lift and Fridge', '711-fridge-open', 'Fridge: Release, Failures, Not Known'),          # P  E
    # F: unloader, wall lift, order station
    ('Unloader and Order Station', '800-unload-intro', 'Unloader and Wall Lift at B'),              # P  F
    ('Unloader and Order Station', '801-unload-hardware', 'Unloader and Wall Lift: Hardware, Power and Logic'),  # L  F
    ('Unloader and Order Station', '802-unload-mech', 'Unloader: Plates, Fingers and Catch Tray'),   # L  F
    ('Unloader and Order Station', '803-wall-lift', 'Wall Lift: Drive, Hold and Drop'),              # L  F
    ('Unloader and Order Station', '804-unload-sequence', 'Unloader and Wall Lift: Sequence'),       # L  F
    ('Unloader and Order Station', '805-unload-open', 'Unloader and Wall Lift: Failures, Conflicts, Not Known'),  # P  F
    ('Unloader and Order Station', '810-order-hardware', 'Order Station: Hardware, Power and Logic'),  # L  F
    ('Unloader and Order Station', '811-order-open', 'Order Station: Card Tap to Train, Not Known'),    # P  F
    # G: wall hatches
    ('Wall Hatches', '900-hatch-intro', 'Wall Hatches'),                                            # P  G
    ('Wall Hatches', '901-hatch-hardware', 'Wall Hatch: Hardware, Power and Logic'),                 # L  G
    ('Wall Hatches', '902-hatch-track', 'Wall Hatch: Track Interlock'),                              # L  G
    ('Wall Hatches', '903-hatch-sequence', 'Wall Hatch: Open, Close and Power Loss'),                # L  G
    ('Wall Hatches', '904-hatch-open', 'Wall Hatch: Failures, Conflicts, Not Known'),                # P  G
    # H: software
    ('Software', '950-software', 'Software: What Runs Where'),                                       # L  H
    ('Software', '951-dispatcher', 'Dispatcher and Traffic Planner'),                                # P  H
    ('Software', '952-kitt-link', 'KITT LINK Operator Screen'),                                      # P  H
    ('Software', '953-software-open', 'Software: Status, Conflicts, Not Known'),                     # P  H
    # Z: back
    ('Prices and Decisions', '980-prices', 'Prices With a Source'),                                  # P  Z
    ('Prices and Decisions', '981-decisions', 'Decisions Required'),                                 # P  Z
    ('Prices and Decisions', '982-decisions2', 'Decisions Required, Continued'),                     # P  Z
    ('Prices and Decisions', '983-not-known', 'Not Known: Who Finds Out'),                           # P  Z
    ('Prices and Decisions', '990-terms', 'Terms and Abbreviations'),                                # P  Z
]
