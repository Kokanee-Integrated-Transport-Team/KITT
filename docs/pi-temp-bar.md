# Pi temperature LED bar

A line of LEDs on the Arduino Mega that shows how hot the Raspberry Pi is. More LEDs light as the Pi gets
hotter, coolest colour first, and the top one blinks when it is very very hot.

## Owner decisions (2026-12-11)

- **Placement: on the Mega**, per the standing rule "ONLY ONE MEGA FOR NOW. ALL SENSOR AND LIGHT STUFF MUST
  LIVE ON MEGA". The Pi reads its own temperature; `mega_feed` (the Mega's only port owner) sends the bar
  level; `kitt_mega` version 2 lights the LEDs.
- **LEDs, in order along the line:** 2 blue, 2 green, 3 yellow, 3 red (10).
- **Thresholds:** as below, tied to the Pi 5's own fan steps (50, 60, 67.5, 75 °C) and throttle points
  (it slows itself at 80 °C and throttles hard at 85 °C).
- **When the Pi goes quiet** (no bar update for 5 s), and at power-up: all off, LED 1 slow-blinking
  ("unknown"), never a stale temperature.

| LED | colour | lights at |
|---|---|---|
| 1 | blue | always, while the bar is running (shows it's alive) |
| 2 | blue | 45 °C |
| 3 | green | 50 °C (fan starts) |
| 4 | green | 55 °C |
| 5 | yellow | 60 °C (fan medium) |
| 6 | yellow | 65 °C |
| 7 | yellow | 70 °C |
| 8 | red | 75 °C (fan full) |
| 9 | red | 78 °C |
| 10 | red | 80 °C (Pi starts slowing itself) |
| 10 blinks | red | 85 °C and above (Pi throttles hard) |

An LED goes dark again only 1 °C below its value (hysteresis), so the bar doesn't flicker at a boundary.

## Where things live

- **Data file:** `kitt/pi_temp_bar.toml`. One `[[band]]` per colour; the number of LEDs of a colour is the
  length of its `on_at_c` list. Change counts and thresholds here; no firmware change is needed while the
  total stays within the firmware's bar pins (12 reserved).
- **Logic:** `services/pi_services/pi_temp_bar.py`. Reads `/sys/class/thermal/thermal_zone0/temp`, works out
  the level, and encodes it as one letter. It never opens a port. Check it any time:

  ```bash
  python3 -m services.pi_services.pi_temp_bar
  python3 -m services.pi_services.pi_temp_bar --table
  python3 -m services.pi_services.pi_temp_bar --temp 86
  ```

- **What mega_feed calls:** `source = pi_temp_bar.BarSource()` once, then
  `source.next_letter(pi_temp_bar.parse_bar_pins(ready_line))` for each letter. It never raises. It returns None
  only when the firmware has no bar, and `z` (unknown) when the data file, the pin count or the temperature is
  wrong; `source.problem` says why. An edited data file is picked up without a restart.
- **Sending:** `mega_feed` (on top of PR 64 / PR 83), about once a second, right after a line arrives from the
  Mega (never on a free-running timer), with the same holds as the lamp letters:
  nothing before the Mega's READY line, nothing while it recovers a stuck bootloader, and only to firmware
  whose READY line lists bar pins.
- **Firmware:** `firmware/arduino/kitt_mega`, version 2. Every kitt_mega 1 line stays the same, so the
  current KITT-LINK Stable keeps working with it.

## Mega protocol (kitt_mega 2)

One byte per command, lowercase so it never collides with the lamp letters `G B R F Y O` or `?`:

| Pi → Mega | meaning |
|---|---|
| `a` … `m` | 0 … 12 LEDs lit, steady (`a` = none, `g` = 6, `k` = 10) |
| `n` … `y` | 1 … 12 LEDs lit, the top lit LED blinking (`w` = 10, top blinking) |
| `z` | unknown (the Pi can't read its temperature): all off, LED 1 slow-blinking |

Blink rates: the top lit LED blinks 0.5 s on / 0.5 s off (like the lamp); unknown blinks LED 1 slowly, 1 s on / 1 s off.

| Mega → Pi | meaning |
|---|---|
| `OK bar <n>` / `OK bar <n> blink` / `OK bar unknown` | reply to a bar letter |
| `WATCHDOG bar` | 5 s with no bar letter: the bar shows unknown |
| `READY kitt_mega 2 … bar 0,1,…,11 bar_board 0x43 bar_oe 5` | the bar's positions, LED 1 first (pins or PCA9685 channels; anything else, such as the I2C address, comes in a separate token after the list) |
| `FAULT bar i2c 0x43 <reason>` / `OK bar i2c 0x43` | the bar's PCA9685 stopped answering (its OE is let go: bar dark; retried each second) / answers again |

## Pins, board and current

**Hut-0 pin map (approved by the owner, 2026-12-12):** the test table's Mega uses the same pin map as every
full-size hut, so the bar is off the Mega's own pins (D2 takes the hut's DCC input). The bar runs from its
own PCA9685 LED driver on the back of the central control enclosure's status face:

| LED | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 (spare) | 12 (spare) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| colour | blue | blue | green | green | yellow | yellow | yellow | red | red | red (blinks) | – | – |
| PCA9685 0x43 channel | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |

- **I2C address 0x43** on the Mega's I2C (D20/D21); 0x40/0x41 are signal/light boards and 0x42 is the turnout servo board.
- **OE on Mega D5**, the bar's own (not shared with the turnout or block lights), with a pull-up to OFF on the face
  board. What the bar shows when things go wrong:
  - Mega reset or power loss: OE is released, the pull-up wins, the bar is dark.
  - 0x43 stops answering, or the I2C bus locks up (kitt_mega uses `Wire.setWireTimeout`): kitt_mega lets OE go
    (bar dark), prints `FAULT bar i2c 0x43 <reason>`, retries each second, and prints `OK bar i2c 0x43` when it answers.
  - kitt_mega's firmware stalls (hangs) with the board still powered: D5 stays LOW and the bar FREEZES on its last
    picture, a stale temperature. While mega_feed runs it resets a silent Mega after 3 s (DTR pulse, PR 83), which
    then blanks the bar; with mega_feed stopped the stale picture stays. There is no AVR hardware watchdog (old Mega
    bootloaders can loop after one; that's an owner question with the Mega Firmware session).
  Check: ready-made PCA9685 breakouts may pull OE low on the board, so the pull-up must
  win (about 1 kΩ, or remove the on-board pull-down); measure OE above 3.5 V with D5 released.
- **Wiring: sourcing**, channel → 470 Ω–1 kΩ → LED → GND. At power-up and whenever OE is high the chip drives
  every output LOW (NXP PCA9685 Rev. 4, Tables 6, 7 and 11), so a sourcing bar is dark when nothing drives it.
  Wired the other way (sinking), an unconfigured or released board would light the whole bar and read "very hot".
- **Current:** a PCA9685 output sources 10 mA at 5 V, so don't use the 220 Ω that suits direct Mega pins. At 470 Ω
  a LED draws about 4 mA (blue) to 6.4 mA (red); all 10 lit is about 56 mA, from the board's 5 V.
- **Placement:** its own cell of the central control enclosure's one square status panel, separated from the
  power lamp, block and EPICAC/WOPR lights by 3D-printed divisions. All lights on the panel are the same size; no
  thermometer shape (owner, 2026-12-12: "the thermostat looking thing is not wanted. all lights are the same size
  and should occupy one square with 3D printed littled divisions"). The cell layout belongs to the Central
  Control Enclosure session; LED 1 to LED 10 stay in order along the line (drawn as a vertical line up the cell, LED 1 at the bottom). A keyed 2x5 ribbon goes to the
  enclosure Mega: 1 5 V, 2 SDA, 3 GND, 4 SCL, 5 GND, 6 OE, 7 lamp G, 8 lamp R, 9 lamp Y, 10 spare (the LIVE TEST light if the owner confirms PR 135) (SDA and SCL
  each beside a GND). Address 0x43 = A0 and A1 bridged. The OE fix waits for the breakout model (owner question).
- Inventory: `hardware/wiring/inventory.toml` (Pin Map session, PR 132): `pi_temp_board` at 0x43 and `pi_temp_led_1` … `pi_temp_led_10` on CH0–CH9 (spares 11–12 on CH10–11), stage planned.

**The LEDs:** the owner's own kit (Amazon ASIN B073QMYKDM), which comes with resistors (owner, 2026-12-11: "we
have resistors"). The kit's resistor value and the LED size (3 mm or 5 mm) aren't recorded yet. Use 470 Ω–1 kΩ
on the PCA9685 whatever the kit includes.

## Not done yet

- **kitt_mega 2 and the mega_feed hook:** PR 109 (Mega Firmware & Power Lamp session), with the bar on the PCA9685
  at 0x43 and OE on D5. `mega_feed --no-bar` turns the bar off.
- Wiring and flashing: both need the owner's yes, in the session that does them. Not done.
- The LED size (3 mm or 5 mm) of the owner's kit isn't recorded; the enclosure session needs it for the holes.
- A temperature readout in KITT LINK beyond the decoded Mega lines (view only): not started.
