# What has to go into the KITT code

The host, 2026-12-24: "everything we're adding tonight once finalized needs to be in the code." Today all of this lives only in the map page (`review/drafts/host-questions-2026-12-25/train-paths/index.html`), which is a demonstration, and in the report pages. This list says what must be built in the KITT repository, where, and what still has to be final first. Nothing here is started. Every item goes through a normal pull request, with the safety review where marked.

| # | What | Where in KITT | Wait for | Safety review |
|---|---|---|---|---|
| 1 | Order a beer to a chosen place: one button for each unloading place that is on, several orders at once, oldest first | KITT LINK, the order desk on the Pi | final list of places | no |
| 2 | A switch for every loading and unloading place, with its elevator tag: ELEV-LOAD-01 (A), ELEV-LOAD-02 (Creston), ELEV-UNLOAD-01 (B), -02 (D), -03 (C), -04 (Nelson). The last unloading place cannot be switched off, and none while an order needs it | KITT LINK, equipment tag rules | host confirms the numbers | no |
| 3 | A clock for every order: layout time large, 1:87 time small below it with the distance in real kilometres | KITT LINK | nothing | no |
| 4 | Cancel button for every order. After loading, the can has to go somewhere | KITT LINK, order desk, lift programs | how a can gets back to the fridge | yes, if a lift moves |
| 5 | All-time distance for each train and for all, on the layout and at 1:87. It must be stored on the Pi and survive a restart | Pi service, KITT LINK | how the distance is measured (speed and time, or blocks passed) | no |
| 6 | Phases and trains: Phase 1 with BEER-01 and FREIGHT-01 (6 box cars), BEER-02 from Phase 2, PASS-01 from Phase 3 | layout and roster files | measuring on site | no |
| 7 | The full-size track plan: 16 blocks (5, 10, 16), 16 turnouts (6, 12, 16), the bypass at the fridge, the siding at C | layout files | measuring on site, wye and triangle design | yes |
| 8 | A waiting beer train stands at A, the others take the bypass | train logic on the Pi and in the command station | item 7 | yes |
| 9 | At most two trains on the wellness loop; a third waits before the triangle. Found in the model: with one block for each place, three trains can lock each other in | train logic | item 7 | yes |
| 10 | One tag reader for each block, close to a hut, and at each lift under the beer car. Accept tags with 8 and 14 digits (today only 10) | hut program, Pi tag service | host says yes to the reader pages, bench test | yes |
| 11 | A beer train on a delivery speeds up and brakes at 2 scale mph per second, top speed 30 scale mph | locomotive settings, train logic | braking test of each locomotive | yes |
| 12 | Faster loading: the can waits below the track, the train leaves when the lift is proven clear, the can waits for the person at the wall lift | lift programs, train logic | train release decided (D-744); the rest of the loading page and the switches in the lift design | yes |
| 13 | Turnout hut program: signals, block lights with the power light, street lamps, light beams | hut program | hut design approved | yes |
| 14 | The reader cable and the hut wiring as Cirkitt files, so the checks run by themselves | `hardware/wiring/` | hut design approved | no |
| 15 | The train model as an automatic test: random orders, cancelling and switching, no contact, no red signal passed, every beer delivered | test suite | item 7 | no |
| 16 | Unattended deliveries after acceptance (D-750): a commissioning mode with a person present and a normal mode without; normal mode is locked until each acceptance test is recorded and an owner has signed. Rule text in `CLAUDE.md` and docs/SAFETY.md | train logic, KITT LINK, safety docs | hand detection, lift zone interlocks, detection of a can on the track (not designed), acceptance tests | yes |
| 17 | cirKITT Designer: the new way to write the name in every text on the screens and in the documents (D-757); file and module names stay | KITT LINK, docs | none | no |
| 18 | Barrier arms in Phase 1 (D-758): movement, proof of position, signal at each arm, zone node, and the arms on the map page | zone node, train logic, map | arms design, reviewed | yes |
| 19 | **Later, do not forget (D-768):** a physical throttle, 3D-printed or custom, modular, four consists at once for Phase 3, Bluetooth allowed | new hardware, throttle program, train logic | after Phase 1 is designed; its own design first | yes |

Order that makes sense: 3, 1, 2 and 5 first, because they need no hardware; then 6, 7 and 15; then the items with a safety review.
