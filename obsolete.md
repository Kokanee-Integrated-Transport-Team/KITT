# Obsolete items (Phase 4)

Candidates only. Each needs evidence (what references it, whether live code depends on it) and then a
`refactor-proposal` issue and a majority vote of core users before anything is removed. Nothing here
has been checked by Ron yet (2026-12-18).

| Candidate | Starting evidence (from the brief) | Live dependency to clear first | Status |
|---|---|---|---|
| JMRI and WebThrottle references | D-004: being removed; `CLAUDE.md` port table (line 35) still names both | DecoderPro detection in `link_monitor.py` is legitimate and stays | not checked |
| Old `webapp/` HTML dashboard (`dashboard_stub.html`) | superseded by KITT LINK | KITT LINK reads `webapp/backend/data/` (`kitt_users.py`, `link_stats.py`, `link_monitor.py --webapp-data`); that data must move first | not checked |
| MQTT scaffolds and everything that names MQTT | Checked 2026-12-19 at `247f7bf`: no code imports an MQTT client. MQTT appears in 41 files: firmware stubs for the lift, fridge, elevator and RFID reader ("MQTT gateway via UART placeholder"); Pi scaffolds `train_orchestrator`, `sensor_gateway`, `display_dashboard`, `loadcell_monitor`; `services/utils/mqtt_topics.py` and `tests/unit/test_mqtt_topics.py`; systemd units (`kitt-mqtt`, `kitt-orchestrator`, `kitt-health`, `kitt-camera`); `webapp/backend/api.py`; 11 docs. D-207 (CAN turnout nodes) and the Mom-era transports (USB serial for hut 0, RS-485 for huts and the lift) leave no planned MQTT user on the track side | The beer-chain controllers: MQTT is obsolete only if the fridge, elevator, lift and BOS-1 also use CAN, RS-485 or USB. Phase 1 checks `BD-FLOW`'s proposals and `riley316`'s BOS-1 branches for their transport | candidate, likely; owner asked 2026-12-19 |
| `firmware/arduino/mega_io`, `rfid_reader_mega` | superseded by `kitt_mega` | `mega_feed` and `link_firmware` still recognise them | not checked |
| `firmware/rfid_reader` stub | unused | verify | not checked |
| README, `docs/ARCHITECTURE.md`, firmware docs describing ESP32 over MQTT | doc drift (README lines 47-68 say ESP32 and MQTT) | none | not checked |
| `docs/MQTT_TOPICS.md` named authoritative in `docs/README.md` | follows from the MQTT row | none | not checked |
