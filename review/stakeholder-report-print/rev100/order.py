"""Page order of the revised report (D-824, D-825): (contents group, folder under pages/, title in the footer and the contents).
P = portrait written page, L = landscape diagram page (comment after each line; the page.py decides with port() or land()).
Order after the host's marks: summary and basis first, the test table before its expansion, beer-handling equipment first.
Writer groups: Z front and back, A test table and track power, B turnouts, C signals, D detection and stopping, E loading lift and
fridge, F unloader and order station, G1 layout, G2 wall hatches, H1 stops, control and enclosure, H2 software.
Folders written but no longer listed (content folded into other pages): 101-phases, 206-power-open, 314-control-open,
409-turnout-open, 953-software-open."""
STAMP = 'KITT stakeholder report, revision of 28 December 2026'
ORDER = [
    ('', '000-cover', 'Cover'),                                                                     # P  Z
    ('', 'CONTENTS', 'Contents'),                                                                   # P
    ('Overview', '001-summary', 'Executive Summary'),                                               # P  Z new
    ('Overview', '002-basis', 'Basis of Design'),                                                   # P  Z new
    ('Overview', '012a-beer-steps', 'Beer Delivery Sequence'),                                      # P  Z new
    ('Overview', '012-beer-sequence', 'Beer Delivery Sequence: Elevation'),                         # L  Z
    ('Overview', '011-system-diagram', 'System: Hardware, Power and Logic'),                        # L  Z
    ('Overview', '010-status', 'Status of Each Subsystem'),                                         # P  Z
    ('Overview', '004-outstanding', 'Outstanding Design Items'),                                    # P  Z new
    ('Test Table', '020-test-table', 'Test Table: The Oval as It Stands'),                                        # L  A new
    ('Test Table', '021-test-table-l', 'Proposed Second Test Layout: L-Shaped'),                  # L  A new
    ('Beer-Handling Equipment', '810-order-hardware', 'Order Station: Hardware, Power and Logic'),  # L  F
    ('Beer-Handling Equipment', '811-order-open', 'Order Station: Card Tap to Train'),               # P  F
    ('Beer-Handling Equipment', '712-fridge-release', 'Fridge: One Can per Order'),                       # L  E new
    ('Beer-Handling Equipment', '710-fridge', 'Fridge: Hardware, Power and Logic'),                 # L  E
    ('Beer-Handling Equipment', '711-fridge-open', 'Fridge: Cold Box, Barrel Drive, Open Items'),              # P  E
    ('Beer-Handling Equipment', '700-lift-intro', 'Loading Lift at A'),                             # P  E
    ('Beer-Handling Equipment', '701-lift-hardware', 'Loading Lift: Hardware, Power and Logic'),    # L  E
    ('Beer-Handling Equipment', '702-revh-board', 'Lift Control Board Rev H'),                      # L  E
    ('Beer-Handling Equipment', '703-lift-rails', 'Rails at A and the Lift Lock'),                  # L  E
    ('Beer-Handling Equipment', '704-lift-sequence', 'Loading Lift: Sequence and Proofs'),          # L  E
    ('Beer-Handling Equipment', '705-lift-open', 'Loading Lift: Failures, Conflicts, Not Known'),   # P  E
    ('Beer-Handling Equipment', '800-unload-intro', 'Unloader and Wall Lift at B'),                 # P  F
    ('Beer-Handling Equipment', '801-unload-hardware', 'Unloader and Wall Lift: Hardware, Power and Logic'),  # L  F
    ('Beer-Handling Equipment', '802-unload-mech', 'Unloader: Plates, Fingers and Catch Tray'),     # L  F
    ('Beer-Handling Equipment', '803-wall-lift', 'Wall Lift: Drive, Hold and Drop'),                # L  F
    ('Beer-Handling Equipment', '804-unload-sequence', 'Unloader and Wall Lift: Sequence'),         # L  F
    ('Beer-Handling Equipment', '805-unload-open', 'Unloader and Wall Lift: Failures, Conflicts, Not Known'),  # P  F
    ('Beer-Handling Equipment', '806-unload-print', 'Unloader and Wall Lift: Printed Parts'),  # L  F new
    ('Beer-Handling Equipment', '606-barrier-arms', 'Barrier Arms at the Lifts'),                   # L  D
    ('Beer-Handling Equipment', '604-stopping', 'Stopping the Beer Car at Its Mark'),               # L  D
    ('Beer-Handling Equipment', '605-stopping-rails', 'Dead Rails and Run-On at A and B'),          # L  D
    ('Beer-Handling Equipment', '315-brewery', 'Control Enclosure: Columbia Brewery'),              # L  H1 new
    ('Turnouts', '400-turnout-intro', 'Turnout Assembly'),                                          # P  B
    ('Turnouts', '401-turnout-overview', 'Turnout: Parts at the Track'),                            # L  B
    ('Turnouts', '410-turnout-polarity', 'Turnout and Frog Polarity'),                              # L  B new
    ('Turnouts', '402-turnout-hardware', 'Turnout Hut: Hardware, Power and Logic'),                 # L  B
    ('Turnouts', '403-turnout-hut', 'Turnout Hut: Inside'),                                         # L  B
    ('Turnouts', '411-hut-print', 'Turnout Hut: Printed Parts'),                                    # L  B new
    ('Turnouts', '404-turnout-wiring', 'Turnout to Hut: Wiring'),                                   # L  B
    ('Turnouts', '405-turnout-move', 'Turnout Move: Steps and Checks'),                             # L  B
    ('Turnouts', '406-turnout-frog', 'Frog Relays and Points Proving'),                             # L  B
    ('Turnouts', '407-turnout-failures', 'Turnout: Failures, Conflicts, Not Known'),                # P  B
    ('Turnouts', '408-turnout-two', 'One Controller for Two Turnouts'),                             # P  B
    ('Signals and Block Lights', '500-signal-intro', 'Turnout Signals'),                            # P  C
    ('Signals and Block Lights', '501-signal-places', 'Signals: Where They Stand'),                 # L  C
    ('Signals and Block Lights', '502-signal-aspects', 'Signals: Aspects'),                         # L  C
    ('Signals and Block Lights', '507-signal-junctions', 'Signals at the Triangles, the Wye and Kitchen Sidings'),  # L  C new
    ('Signals and Block Lights', '503-signal-hardware', 'Signals: Hardware, Power and Logic'),      # L  C
    ('Signals and Block Lights', '504-signal-wiring', 'Signal Wiring: Mast to Hut'),                # L  C
    ('Signals and Block Lights', '505-block-lights', 'Block Lights: Hardware, Power and Logic'),    # L  C
    ('Signals and Block Lights', '508-signal-print', 'Signals and Block Lights: Printed Parts'),    # L  C new
    ('Signals and Block Lights', '506-signal-open', 'Signals: Failures, Conflicts, Not Known'),     # P  C
    ('Detection and Identification', '600-detect-intro', 'Occupancy Detection and Train Identification'),  # P  D
    ('Detection and Identification', '601-detect-hardware', 'Occupancy Detection: Hardware, Power and Logic'),  # L  D
    ('Detection and Identification', '602-rfid-hardware', 'Tag Readers: Hardware, Power and Logic'),  # L  D
    ('Detection and Identification', '603-rfid-places', 'Tag Readers and Detectors: Where They Sit'),  # L  D
    ('Detection and Identification', '608-reader-print', 'Tag Reader Cover: Print Bed and Parts'),         # L  D new
    ('Detection and Identification', '607-detect-open', 'Detection and Stopping: Failures, Conflicts, Not Known'),  # P  D
    ('Layout and Options', '100-layout-map', 'Layout Plan by Phase'),                               # L  G1
    ('Layout and Options', '109-single-track', 'Layout Without Double Track'),                      # L  G1 new
    ('Layout and Options', '102-layout-options', 'Design Limitations: Beer Delivery Time'),    # L  G1
    ('Layout and Options', '103-hatch2-arrangements', 'Hatch 2: Track Arrangements Through the Wall'),  # L  G1
    ('Layout and Options', '104-hatch2-moves', 'Hatch 2: What Moves With Each Arrangement'),        # L  G1
    ('Layout and Options', '105-hatch2-triangle', 'Hatch 2: Triangle Option'),                      # L  G1
    ('Layout and Options', '108-south-triangle', 'South Triangle Aligned With the Fort Langley Wye'),  # L  G1 new
    ('Layout and Options', '106-reversing', 'Reversing Sections: Wye Polarity'),                    # L  G1
    ('Layout and Options', '110-paths', 'Paths Through the Triangles and the Wye'),                 # L  G1 new
    ('Layout and Options', '107-supports', 'Track Supports'),                                       # L  G1
    ('Wall Hatches', '900-hatch-intro', 'Wall Hatches'),                                            # P  G2
    ('Wall Hatches', '901-hatch-hardware', 'Wall Hatch: Hardware, Power and Logic'),                 # L  G2
    ('Wall Hatches', '902-hatch-track', 'Wall Hatch: Track Interlock'),                              # L  G2
    ('Wall Hatches', '903-hatch-sequence', 'Wall Hatch: Open, Close and Power Loss'),                # L  G2
    ('Wall Hatches', '904-hatch-open', 'Wall Hatch: Failures, Conflicts, Not Known'),                # P  G2
    ('Track Power', '200-power-intro', 'Track Power and DCC'),                                      # P  A
    ('Track Power', '201-power-hardware', 'Track Power: Hardware, Power and Logic'),                 # L  A
    ('Track Power', '202-power-distribution', 'Power Distribution From the Wall'),                  # L  A
    ('Track Power', '203-power-outputs', 'Track Outputs, Rail Cuts and the Polarity Change'),                   # L  A
    ('Track Power', '204-power-24v', '24 V Main Supply to the Beer-Handling Equipment and Huts'),                       # L  A
    ('Track Power', '205-power-sequence', 'Track Power: Trip, Stop and Return'),        # P  A
    ('Stops and Safety', '300-stop-intro', 'Stop Chain'),                                           # P  H1
    ('Stops and Safety', '301-stop-hardware', 'Stop Chain: Hardware, Power and Logic'),             # L  H1
    ('Stops and Safety', '302-stop-ladder', 'Stop Chain: Contacts and Relays'),                     # L  H1
    ('Stops and Safety', '303-stop-timing', 'Stop Chain: What Each Stop Removes, and How Fast'),    # P  H1
    ('Stops and Safety', '304-stop-return', 'Return After a Stop'),                                 # P  H1
    ('Stops and Safety', '306-failure-modes', 'Failure Modes and Responses'),                       # P  H1 new
    ('Stops and Safety', '305-stop-open', 'Stop Chain: Conflicts and Not Known'),                   # P  H1
    ('Control and Communications', '310-control-intro', 'Control Hardware and Communications'),    # P  H1
    ('Control and Communications', '311-control-hardware', 'Control: Hardware, Power and Logic'),   # L  H1
    ('Control and Communications', '312-control-links', 'Links: Serial, CAN, USB and Sockets'),     # L  H1
    ('Control and Communications', '313-control-hut0', 'Hut 0 and Its Inputs'),                     # L  H1
    ('Software', '950-software', 'Software: What Runs Where'),                                       # L  H2
    ('Software', '951-dispatcher', 'Dispatcher, Pre-Ordering and Traffic'),                          # P  H2
    ('Software', '111-edge-cases', 'Edge Cases: Many Orders at Once'),                               # L  H2 new
    ('Software', '952-kitt-link', 'KITT LINK Operator Screen'),                                      # P  H2
    ('Prices and Decisions', '980-prices', 'Prices With a Source'),                                  # P  Z
    ('Prices and Decisions', '981-decisions', 'Decisions Required'),                                 # P  Z
    ('Prices and Decisions', '982-decisions2', 'Decisions Required, Continued'),                     # P  Z
    ('Prices and Decisions', '983-not-known', 'Not Known: Who Finds Out'),                           # P  Z
    ('Prices and Decisions', '990-terms', 'Terms and Abbreviations'),                                # P  Z
]
