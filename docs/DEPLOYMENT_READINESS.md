# Deployment Readiness — KITT (Raspberry Pi 5)

This document is the deployment readiness guide for the KITT codebase. It is intended for
engineers commissioning a **fresh Raspberry Pi 5** (Raspberry Pi OS) and deploying all
runtime services (Python orchestration, MQTT, and supporting hardware interfaces).

**Power ban (D-215 as amended by D-451).** No power returns to the layout, the test oval or any
replacement EX-CSB1 (command station or booster) until all of these are true: (1) the USB isolators
are bought and fitted in line, so that every USB link between an EX-CSB1 and the Pi, and the link
between the Pi and the Mega, goes through a fitted isolator, with no bare USB link from either
EX-CSB1 to the Pi, and each supply's 0 V is confirmed floating (D-451, D-327 item 2); (2) the H6
check of each thing that was connected during the 2026-12-15 fault and is powered again has passed
and is recorded (D-215, D-451); (3) `main` has passed the audit of D-660; (4) Ron has recorded in
`decisions.md` that 1 to 3 are met. Before power returns to the full layout, GFCI protection also
covers the layout's mains supply and the outlet that mains tools use (D-327 item 1, D-331, D-451),
and Ron records in `decisions.md` that it is fitted and tested. None of this is met today (see
`CLAUDE.md`, "No power after the fault"). The feeder rule also holds at all times: the track feeders
are unplugged at every EX-CSB1 before the track is cleaned or any mains tool touches it, and
everything is unplugged for vacuuming (D-208, D-436; `docs/SAFETY.md`, "Cleaning and power-off
procedure"). Each power-on also needs the yes of the owner or the person at the hardware in that
session. Every smoke test below that connects the CSB1, throws a turnout or moves a train is a live
step and waits for both. Lifting the ban allows power, not a live run: a step that moves a train
also waits for the holds on live runs in `CLAUDE.md` ("Named test-oval exceptions"; D-441, D-440,
D-481, D-400, D-670), starting with a latching TRACK POWER STOP fitted and proven on the bench. None
of them is met today. Until the ban is lifted, commission the Pi only with the layout, the test oval
and the CSB1 unpowered and disconnected.

---

## 1) Architecture Overview

- **High-level description**: KITT coordinates a DCC‑controlled model railroad and
  mechanical subsystems (fridge, elevator, lift, sensors, RFID, load cells, cameras)
  to execute a delivery workflow.
- **Runs on the Raspberry Pi**:
  - Python orchestration services (train orchestrator, sensor gateway, load cell monitor)
  - KITT LINK, the supervised lap, prog_reader and the dispatcher (dry run by default)
  - MQTT broker (optional local Mosquitto)
  - systemd for service supervision
- **Control/communication boundaries**:
  - **EX‑CSB1 / EX‑RAIL**: Real‑time DCC control and rail motion. This is authoritative
    for train movement.
  - **DecoderPro**: DecoderPro on the Pi is used only for programming decoders. It is not
    a command path and no KITT service depends on it.
  - **Python services**: High‑level orchestration, sequencing, safety checks, and sensor
    normalization. Services issue intents through MQTT and KITT's dispatcher but do **not** directly
    control motors.
  - **Hardware subsystems (MCUs)**: Local actuator control, limit switch enforcement,
    safety interlocks. They accept high‑level commands and enforce physical safety.
- **Data flow (summary)**:
  - KITT LINK → order service → Orchestrator → dispatcher (not built yet; dry run by default) → EX‑RAIL
  - Sensors/MCUs → MQTT → Sensor gateway/Orchestrator (state confirmation)

---

## 2) Outstanding Information to Be Confirmed (Checklist)

**Confirm before deployment:**

- [ ] Raspberry Pi hostname, static IP (if required), and network interface mapping
- [ ] MQTT broker host/port/credentials (local vs external broker)
- [ ] EX‑CSB1 connection type (USB serial vs Wi‑Fi) and exact device path
- [ ] Serial device paths and persistent udev symlinks (e.g., `/dev/kitt/csb1-serial`)
- [ ] GPIO pin assignments for sensors, relays, and any direct Pi IO
- [ ] Sensor naming conventions (MQTT topic IDs)
- [ ] Turnout and block identifiers (EX‑RAIL IDs)
- [ ] RFID reader interface type and device path
- [ ] Load cell ADC interface type and device path
- [ ] Camera device IDs (`/dev/video*`) or CSI camera config
- [ ] Power budget, wiring diagram, and emergency stop circuit specs
- [ ] Safe operating limits (lift travel, motor current limits, speed caps)
- [ ] Service user/group permissions (dialout, video, gpio, i2c, spi)

---

## 3) Outstanding Tasks Before Deployment

- **Software**
  - [ ] Finalize environment variables for all services (`/etc/kitt/kitt.env`)
  - [ ] Fill MQTT topic schemas and sensor/turnout mapping tables
  - [ ] Implement/verify `ExecStart` commands in systemd unit files
  - [ ] Ensure logging locations and retention policy are defined
  - [ ] Confirm Python entry points for orchestrator and service modules
- **Configuration**
  - [ ] Populate udev rules in `deploy/udev/99-kitt-devices.rules`
  - [ ] Validate Mosquitto configuration if running local broker
  - [ ] Confirm network firewall rules (ports for MQTT/Web)
- **Hardware validation**
  - [ ] Verify each sensor reports stable, calibrated values
  - [ ] Verify limit switches and safety interlocks for each actuator
  - [ ] Validate emergency stop wiring
- **Safety checks**
  - [ ] Dry‑run workflow (no beverage) with full sensor validation
  - [ ] Two‑person rule for live motion tests on the full-size layout (the test track needs one person)
  - [ ] Confirm safe shutdown procedure for all subsystems
- **Test plans**
  - [ ] Execute unit tests and integration simulation tests
  - [ ] Execute hardware‑in‑the‑loop checklist (see `docs/TEST_PLAN.md`)
- **Fallback / recovery**
  - [ ] Define manual override procedure for each subsystem
  - [ ] Backup MQTT configs and env files before go‑live

---

## 4) Fresh Raspberry Pi Setup

**Assumes Raspberry Pi OS Lite or Desktop, fresh install.**

1. **Enable SSH**
   - If using Raspberry Pi Imager: enable SSH in advanced settings.
   - Or create an empty file named `ssh` in the boot partition before first boot.
2. **Boot and log in**
   - `ssh pi@<pi-ip>` (or attach keyboard/monitor for first login).
3. **Update OS**
   - `sudo apt update`
   - `sudo apt -y full-upgrade`
   - `sudo reboot`
4. **Install required system packages**
   - `sudo apt -y install git curl jq python3 python3-venv python3-pip`
   - `sudo apt -y install openjdk-17-jre` (only for DecoderPro, see section 6)
   - `sudo apt -y install mosquitto mosquitto-clients` (if running local MQTT)
   - `sudo apt -y install sqlite3` (optional CLI tooling for order database inspection)
5. **Verify Python version**
   - `python3 --version` (expect 3.11 or newer per CI workflow)
6. **Optional: enable interfaces**
   - Use `sudo raspi-config` → Interface Options (I2C/SPI/Serial) as required.

---

## 5) Codebase Installation

1. **Clone the repository**
   - `git clone https://github.com/Kokanee-Integrated-Transport-Team/KITT.git /opt/kitt`
2. **Directory layout expectation**
   - `/opt/kitt` holds the repo (`deploy/`, `services/`, etc.)
   - See `deploy/paths/kitt-layout.example` for the target filesystem layout.
3. **Create a Python virtual environment**
   - `cd /opt/kitt`
   - `python3 -m venv .venv`
   - `source .venv/bin/activate`
4. **Install Python dependencies**
   - Install runtime Python dependencies from the repository root:
     - `pip install -r requirements.txt`
   - Current services only use the standard library; the file is still provided
     to keep deployments consistent and future additions explicit.
5. **Environment files**
   - Create `/etc/kitt/kitt.env` and define:
     - MQTT host/port/credentials
     - Device paths (serial, RFID, load cells, camera)
   - Ensure `/etc/kitt/` is owned and readable by the service user (`pi`).

---

## 6) EX‑CSB1 Port and DecoderPro

1. **EX‑CSB1 port**
   - KITT's own transport talks to the EX‑CSB1 over USB serial (`/dev/ttyUSB0`, or a
     udev symlink such as `/dev/kitt/csb1-serial`). Only one program may hold it at a time.
2. **DecoderPro (programming only)**
   - DecoderPro on the Pi is used only for programming decoders. It is installed by hand,
     has no systemd unit, and no KITT service starts it or talks to it.
   - While DecoderPro holds the CSB1 port, KITT does not share it: KITT LINK names the
     holder ("DecoderPro (java) pid N: traffic not visible") and will not start a lap.
   - Close DecoderPro's connection to the CSB1 when programming is done.

---

## 7) systemd Services

**Expected units (from `deploy/systemd/system/`):**

- `kitt.target`
  - **Purpose**: Aggregate target to start/stop all KITT services.
  - **Healthy**: `systemctl is-active kitt.target` → `active`.
- `kitt-mqtt.service`
  - **Purpose**: Optional local Mosquitto broker.
  - **Runs**: `mosquitto -c /etc/mosquitto/mosquitto.conf` (see `deploy/mosquitto`).
  - **Dependencies**: network‑online.
  - **Healthy**: broker listens on configured port; `mosquitto_sub` can connect.
- `kitt-orchestrator.service`
  - **Purpose**: Python orchestration layer.
  - **Runs**: Python entry point under `/opt/kitt/src/orchestrator` (to be set).
  - **Dependencies**: `kitt-mqtt.service`.
  - **Healthy**: heartbeat topics emitted, no restart loops.
- `kitt-health.service`
  - **Purpose**: Health/heartbeat publisher.
  - **Runs**: Python health module (to be set).
  - **Dependencies**: `kitt-orchestrator.service`.
  - **Healthy**: retained health payload published at interval.
- `kitt-camera.service`
  - **Purpose**: Optional camera streaming process.
  - **Runs**: Camera streamer module (to be set).
  - **Dependencies**: network‑online.
  - **Healthy**: stream reachable or MQTT status online.

**Common service commands:**

- Enable all: `sudo systemctl enable kitt.target`
- Start all: `sudo systemctl start kitt.target`
- Stop all: `sudo systemctl stop kitt.target`
- Status: `systemctl --no-pager --full status <service>`
- Logs: `journalctl -u <service> -f`

---

## 8) Running the System

- **“Running” means**:
  - systemd services are active (MQTT, orchestrator, health)
  - MQTT topics show live telemetry and commands
  - The command station is connected (KITT LINK shows the CSB1 port and who holds it)
- **Auto‑start at boot**:
  - `kitt.target` is enabled; it pulls in dependent units.
- **Manual execution (debugging)**:
  - Activate venv: `source /opt/kitt/.venv/bin/activate`
  - Run directly:
    - `python services/pi_services/train_orchestrator.py`
    - `python services/pi_services/sensor_gateway.py`
    - `python services/pi_services/loadcell_monitor.py`
- **Debug vs production**
  - Use env flags in `/etc/kitt/kitt.env` (e.g., `KITT_ENV=dev|prod`).
  - In dev mode, allow stdout logging and reduced safety interlocks only in a
    non‑live environment.

---

## 9) Validation & Smoke Tests

**Checklist after install:**

- [ ] `systemctl is-active kitt.target` is `active`
- [ ] MQTT broker reachable (`mosquitto_sub -t kitt/# -v`)
- [ ] Orchestrator emits heartbeat topics (verify via MQTT)
- [ ] EX‑CSB1 connected and KITT LINK shows its port and holder (live step: only after the D-215 ban is lifted and with the yes for this power-on)
- [ ] Turnout commands issued from EX‑RAIL move hardware as expected, and each throw is refused unless that turnout's IR foul check reports clear (unknown counts as fouled)
- [ ] Sensors publish stable state updates to `kitt/sensor/<id>/state`
- [ ] Load cells report readings and calibration is confirmed
- [ ] Train can be dispatched in a controlled loop with emergency stop ready, and moves through a turnout only after a positive "lined" confirmation for that turnout (D-249); no confirmation means the train waits

---

## 10) Failure Modes & Recovery

- **Service crash**: systemd restarts the service per unit policy (`Restart=...`).
- **CSB1 port held by another program** (e.g., DecoderPro left connected):
  - KITT refuses to share the port and names the holder; close that program's connection.
- **MQTT broker down**:
  - Services will fail to connect; recover broker first.
  - If using local broker: `sudo systemctl restart kitt-mqtt.service`
- **Sensor uncertainty**:
  - Default to STOP; block new actions until state is confirmed.
- **Safe stop**:
  - Use the e-stop and the stop sequence in `CLAUDE.md` (the sequence is listed in `docs/lap-test.md`,
    "Stopping"). Cutting track power and actuator power is required, not optional.
  - `sudo systemctl stop kitt.target` does not stop a train. The processes that can drive the CSB1
    (the supervised lap and the Throttle window started from KITT LINK, the dispatcher, `prog_reader`)
    are not under that target.
  - KITT LINK is not a safety device. Never use it to decide that power is off.
- **Recover without reboot**:
  - Restart specific services in dependency order:
    - `sudo systemctl restart kitt-mqtt.service`
    - `sudo systemctl restart kitt-orchestrator.service`
    - `sudo systemctl restart kitt-health.service`

**Risks / Assumptions**:
- This guide assumes all hardware is wired to safety specifications and that
  microcontrollers enforce local limits. Any missing interlocks are a deployment blocker.
