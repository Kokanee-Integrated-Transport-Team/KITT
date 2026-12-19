# Obsolete items (Phase 4)

Candidates only. Each needs evidence (what references it, whether live code depends on it) and then a
`refactor-proposal` issue and a majority vote of core users before anything is removed. Nothing here
has been checked by Ron yet (2026-12-18).

| Candidate | Starting evidence (from the brief) | Live dependency to clear first | Status |
|---|---|---|---|
| JMRI and WebThrottle references | D-004: being removed; `CLAUDE.md` port table (line 35) still names both | DecoderPro detection in `link_monitor.py` is legitimate and stays | not checked |
| Old `webapp/` HTML dashboard (`dashboard_stub.html`) | superseded by KITT LINK | KITT LINK reads `webapp/backend/data/` (`kitt_users.py`, `link_stats.py`, `link_monitor.py --webapp-data`); that data must move first | not checked |
| MQTT scaffolds (`train_orchestrator`, `sensor_gateway`, `display_dashboard`, `loadcell_monitor`) and systemd units pointing at missing modules | nothing on `main` uses an MQTT client | none expected; verify | not checked |
| `firmware/arduino/mega_io`, `rfid_reader_mega` | superseded by `kitt_mega` | `mega_feed` and `link_firmware` still recognise them | not checked |
| `firmware/rfid_reader` stub | unused | verify | not checked |
| README, `docs/ARCHITECTURE.md`, firmware docs describing ESP32 over MQTT | doc drift (README lines 47-68 say ESP32 and MQTT) | none | not checked |
| `docs/MQTT_TOPICS.md` named authoritative in `docs/README.md` | follows from the MQTT row | none | not checked |
