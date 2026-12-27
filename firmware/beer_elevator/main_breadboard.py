# Beer Elevator (MicroPython for ESP32-S3)
#
# The Raspberry Pi runs the whole system over the wired link (J5). One delivery:
# 1. Pi sees the train in position and sends GO. The elevator arms (waits for a can).
# 2. Pi starts the fridge. The can lands on the cart; the beer switch holds for 1 second.
# 3. Elevator drives up to the top switch; the can rolls onto the train.
# 4. Sensor 4 (IN4) sees the beer on the train: the elevator sends LOADED and the Pi restarts the train.
# 5. Elevator drives down to the bottom and sends DONE.
# The Pi can stop the elevator at any time (STOP wire or STOP message) and clear it with RESET.
# START_MODE = "local" runs without the Pi: a beer on the cart starts the trip, as before.
# Message list: see PI_PROTOCOL.md next to this file.
#
# Smarter speed: the first full trip runs at a steady medium speed and measures
# the shaft. After that, trips speed up to full speed mid-shaft and slow down
# before each switch, so the cart arrives gently. The measured distance is saved
# on the board (travel.txt). Hold the reset button while powering up to re-measure.
#
# Lights: WS2812 LEDs (logo backlight + status), plus shaft strips that light
# only beside the cart while it moves (follow light), with an LED power cap.
# Reset button: hold 1 second during a fault to restart.
#
# BREADBOARD VERSION: 30-pin ESP32-WROOM-32 DevKit (classic ESP32) on a breadboard, right-side pins, no Pi, no sensor 4.
# Differences from main.py: pin numbers, START_MODE = "local", LED cap 300 mA for USB power.
# Save this file on the board as main.py so it runs at power-up.

from machine import Pin, PWM, UART, reset
from neopixel import NeoPixel
import time

# ---------------- Settings ----------------

# Pins
# Breadboard pins: right-side header of a 30-pin ESP32-WROOM-32 DevKit (top to bottom: 23, 22, TX, RX, 21,
# 19, 18, 5, 17, 16, 4, 2, 15, GND, 3V3). Switches go between the pin and GND; the code turns on the ESP32's
# internal pull-ups. GPIO 5, 2 and 15 are boot strapping pins: 5 and 15 are safe for switches to GND,
# GPIO2 is only assigned to sensor 4 (not fitted). Sensor 4, the Pi UART and the STOP wire are not connected.
STEP_PIN = 23
DIR_PIN = 22
EN_PIN = 21             # driver EN, active low
TOP_LIMIT_PIN = 19      # cart at top
BOTTOM_LIMIT_PIN = 18   # cart at bottom
BEER_PIN = 5            # beer on cart
RESET_BUTTON_PIN = 15   # reset button (optional)
BEER_ON_TRAIN_PIN = 2   # sensor 4, not fitted (not read in local mode)
LED_PIN = 4             # LED strip data in (DIN)

# Raspberry Pi link (board J5): pin 1 GND, pin 2 TX (GPIO1), pin 3 RX (GPIO2), pin 4 STOP (GPIO44)
# UART1 is used because the ESP32 prints boot messages on GPIO43/44 (UART0) at every reset.
PI_TX_PIN = 17          # breadboard: GPIO1/3 are the USB serial, so UART1 moves to 17/16
PI_RX_PIN = 16
PI_BAUD = 115200
STOP_PIN = 0            # Pi pulls low to stop (internal pull-up); BOOT button pin, not wired
STOP_WIRE_USED = False  # False = ignore the STOP wire (STOP message still works)

START_MODE = "local"     # "pi" = trips start only after GO from the Pi; "local" = beer on the cart starts a trip

# Switch wiring (each switch between its pin and GND)
# Normally closed (NC) switch: reads 1 when pressed  -> set to 1
# Normally open (NO) switch:   reads 0 when pressed  -> set to 0
LIMIT_PRESSED_VALUE = 1   # cart-at-top and cart-at-bottom switches (NC recommended)
BEER_PRESSED_VALUE = 0    # beer-on-cart switch (NO recommended)
BEER_ON_TRAIN_PRESSED_VALUE = 0   # sensor 4, beer on train (NO switch assumed)
RESET_PRESSED_VALUE = 0   # reset pushbutton (NO)

# Lights: one WS2812 chain in this order:
#   logo backlight -> bottom status -> shaft strip A (runs bottom to top)
#   -> top status -> shaft strip B (runs top to bottom)
NUM_LOGO_LEDS = 6         # LEDs behind the 3D printed logo
NUM_BOTTOM_STATUS = 8     # status LEDs at the bottom
NUM_TOP_STATUS = 8        # status LEDs at the top
BRIGHTNESS = 0.3          # status LEDs, 0.0 to 1.0
LOGO_COLOR = (255, 160, 80)   # warm white
LOGO_BRIGHTNESS = 0.5         # 0.0 to 1.0
LOGO_FOLLOWS_STATUS = False   # True = logo changes colour with the status lights

# Shaft follow light: only the LEDs beside the cart are lit, and only while it moves.
NUM_SHAFT_STRIPS = 2      # 0 = no shaft strips, 1 = strip A only, 2 = strips A and B
SHAFT_STRIP_LEDS = 90     # LEDs per strip (3 m at 30 LED/m)
LED_SPACING_MM = 1000 / 30    # 30 LED/m
STRIP_BOTTOM_MM = 0       # height of the lowest LED above the middle of the cart when it sits at the
                          # bottom (negative if the strip starts below it). Both strips start at this height.
FOLLOW_COLOR = (0, 0, 255)    # blue
FOLLOW_BRIGHTNESS = 1.0   # 0.0 to 1.0
FOLLOW_HALF_WIDTH_MM = 150    # lit for this far above and below the cart middle (edges fade)
FOLLOW_ON_UP = True       # light follows the cart going up
FOLLOW_ON_DOWN = False    # light follows the cart going down (needs the shaft measured)

# LED power cap: the board's 5 V buck (3.2 A total, J8 and J9) also runs the ESP32. Before every update the
# code estimates the LED current and dims everything to stay under this limit.
LED_LIMIT_MA = 300      # USB power through the dev board
LED_MA_PER_CHANNEL = 20   # approx. current of one colour channel at full brightness
LED_IDLE_MA = 1           # approx. current of each LED when off

# Mechanics
GEAR_RATIO = 1          # 1:1 drive
MICROSTEPS = 16         # TMC2209 (or A4988) set to 1/16 on the board (80 steps/mm, 150 mm/s = 12 kHz)
STEPS_PER_MM = 200 * MICROSTEPS * GEAR_RATIO / (20 * 2)   # 20 tooth GT2 pulley, 2 mm pitch
UP_IS_FORWARD = True    # change to False if the cart goes the wrong way

# Speed profile (mm/s and mm/s per second)
SPEED_FAST_MM_S = 150   # mid-shaft speed once the shaft has been measured
SPEED_SLOW_MM_S = 25    # approach speed for the last part of each trip
SPEED_LEARN_MM_S = 50   # steady speed for the measuring trip and for homing
SPEED_START_MM_S = 5    # speed the motor starts from
ACCEL_MM_S2 = 250       # how quickly speed changes
SLOW_ZONE_MM = 100      # start the slow approach this far before the switch
OVERRUN_MM = 50         # fault if the cart goes this far past the measured distance (keep below the top clearance)
MIN_TRAVEL_MM = 500     # a measured shaft shorter than this is rejected as an error
TRAVEL_FILE = "travel.txt"
STATS_FILE = "stats.txt"    # trip counter: beers delivered, faults, and travel since the last belt check
BELT_CHECK_KM = 50          # print a reminder to check belt tension after this much travel

# Timing
BEER_CONFIRM_MS = 1000  # beer switch must stay closed this long
CONFIRM_SHOW_MS = 300   # solid blue for this long before moving, so you see it was accepted
TOP_WAIT_MS = 2000      # local mode: wait at the top for the beer to discharge
ARM_TIMEOUT_MS = 30000  # after GO, give up if no can arrives in this time (sends NOBEER)
ON_TRAIN_CONFIRM_MS = 300    # sensor 4 must stay on this long
ON_TRAIN_TIMEOUT_MS = 10000  # fault if sensor 4 does not see the beer on the train in this time
HEARTBEAT_MS = 1000     # "HB" to the Pi this often
POS_EVERY_MS = 250      # "POS" to the Pi this often while moving
MAX_TRAVEL_MM = 3500    # longest possible trip, used before the shaft is measured
LEAVE_SWITCH_MS = 1500  # starting switch must release within this time
RESET_HOLD_MS = 1000    # hold the reset button this long to restart
TIMEOUT_MARGIN_MS = 3000

# ---------------- Hardware ----------------

step = PWM(Pin(STEP_PIN), freq=1000, duty_u16=0)   # PWM makes the step pulses
direction = Pin(DIR_PIN, Pin.OUT)
enable = Pin(EN_PIN, Pin.OUT, value=0)             # 0 = driver on (motor holds position)

top_limit = Pin(TOP_LIMIT_PIN, Pin.IN, Pin.PULL_UP)
bottom_limit = Pin(BOTTOM_LIMIT_PIN, Pin.IN, Pin.PULL_UP)
beer_switch = Pin(BEER_PIN, Pin.IN, Pin.PULL_UP)
reset_button = Pin(RESET_BUTTON_PIN, Pin.IN, Pin.PULL_UP)
beer_on_train_switch = Pin(BEER_ON_TRAIN_PIN, Pin.IN, Pin.PULL_UP)
stop_line = Pin(STOP_PIN, Pin.IN, Pin.PULL_UP)
pi = UART(1, baudrate=PI_BAUD, tx=PI_TX_PIN, rx=PI_RX_PIN)

# Chain positions (first LED of each section)
BOTTOM_STATUS_AT = NUM_LOGO_LEDS
STRIP_A_AT = BOTTOM_STATUS_AT + NUM_BOTTOM_STATUS
STRIP_A_LEDS = SHAFT_STRIP_LEDS if NUM_SHAFT_STRIPS >= 1 else 0
TOP_STATUS_AT = STRIP_A_AT + STRIP_A_LEDS
STRIP_B_AT = TOP_STATUS_AT + NUM_TOP_STATUS
STRIP_B_LEDS = SHAFT_STRIP_LEDS if NUM_SHAFT_STRIPS >= 2 else 0
NUM_LEDS = STRIP_B_AT + STRIP_B_LEDS

leds = NeoPixel(Pin(LED_PIN), NUM_LEDS)


# ---------------- Lights ----------------

OFF = (0, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
WHITE = (255, 255, 255)
RED = (255, 0, 0)

status_color = None       # colour of the status lights
cart_mm = None            # cart height for the follow light (None = shaft strips off)
shown = None              # what the LEDs are currently showing
last_write = 0
FOLLOW_STEP_MM = 5        # follow light moves in 5 mm steps
FOLLOW_EVERY_MS = 40      # and updates at most this often

def scale(color, brightness):
    r, g, b = color
    return (int(r * brightness), int(g * brightness), int(b * brightness))

def ma(color, count=1):
    # Estimated current (mA) of LEDs showing this colour
    return count * (sum(color) * LED_MA_PER_CHANNEL / 255)

def shaft_levels():
    # Returns [(led number on the strip, brightness 0 to 1)] for the LEDs beside the cart.
    # LED 0 is the bottom LED. Only the few lit LEDs are listed.
    if cart_mm is None or STRIP_A_LEDS == 0:
        return []
    out = []
    first = int((cart_mm - FOLLOW_HALF_WIDTH_MM - STRIP_BOTTOM_MM) / LED_SPACING_MM)
    last = int((cart_mm + FOLLOW_HALF_WIDTH_MM - STRIP_BOTTOM_MM) / LED_SPACING_MM) + 1
    for k in range(max(first, 0), min(last, SHAFT_STRIP_LEDS - 1) + 1):
        d = abs(STRIP_BOTTOM_MM + k * LED_SPACING_MM - cart_mm)
        if d < FOLLOW_HALF_WIDTH_MM:
            # full brightness in the middle half, fading to off at the edges
            out.append((k, min(1.0, (FOLLOW_HALF_WIDTH_MM - d) / (FOLLOW_HALF_WIDTH_MM / 2))))
    return out

def show():
    global shown, last_write
    color = status_color or OFF
    if LOGO_FOLLOWS_STATUS:
        logo = scale(color, LOGO_BRIGHTNESS)
    else:
        logo = scale(LOGO_COLOR, LOGO_BRIGHTNESS)   # logo stays on, steady
    status = scale(color, BRIGHTNESS)
    lit = [(k, scale(FOLLOW_COLOR, FOLLOW_BRIGHTNESS * b)) for k, b in shaft_levels()]

    # Power cap: dim everything together if the estimate is over the limit
    total = (NUM_LEDS * LED_IDLE_MA + ma(logo, NUM_LOGO_LEDS)
             + ma(status, NUM_BOTTOM_STATUS + NUM_TOP_STATUS)
             + sum(ma(c) for k, c in lit) * NUM_SHAFT_STRIPS)
    limit = LED_LIMIT_MA - NUM_LEDS * LED_IDLE_MA
    if total - NUM_LEDS * LED_IDLE_MA > limit:
        f = limit / (total - NUM_LEDS * LED_IDLE_MA)
        logo, status = scale(logo, f), scale(status, f)
        lit = [(k, scale(c, f)) for k, c in lit]

    leds.fill(OFF)
    for i in range(NUM_LOGO_LEDS):
        leds[i] = logo
    for i in range(BOTTOM_STATUS_AT, BOTTOM_STATUS_AT + NUM_BOTTOM_STATUS):
        leds[i] = status
    for i in range(TOP_STATUS_AT, TOP_STATUS_AT + NUM_TOP_STATUS):
        leds[i] = status
    for k, c in lit:
        leds[STRIP_A_AT + k] = c                            # strip A: bottom LED first
        if STRIP_B_LEDS:
            leds[STRIP_B_AT + SHAFT_STRIP_LEDS - 1 - k] = c  # strip B: top LED first
    leds.write()
    shown = (status_color, cart_mm)
    last_write = time.ticks_ms()

def lights(color):
    # Set the status colour. Only writes to the LEDs when something changed.
    global status_color
    status_color = color
    if shown is None or shown[0] != color:
        show()

def follow(mm):
    # Set the cart height for the follow light (None = off). Updates at most every 40 ms.
    global cart_mm
    new = None if mm is None else int(mm / FOLLOW_STEP_MM) * FOLLOW_STEP_MM
    if new == cart_mm:
        return
    cart_mm = new
    if new is None or time.ticks_diff(time.ticks_ms(), last_write) >= FOLLOW_EVERY_MS:
        show()

def flash(color, period_ms):
    # Call repeatedly: alternates between color and off
    on = (time.ticks_ms() // period_ms) % 2 == 0
    lights(color if on else OFF)


# ---------------- Switches ----------------
# Cart at bottom, beer on cart (both at the bottom), and cart at top.

def is_on(pin, on_value):
    # Read three times so a single noise spike is ignored
    for _ in range(3):
        if pin.value() != on_value:
            return False
        time.sleep_us(200)
    return True

def at_top():
    return is_on(top_limit, LIMIT_PRESSED_VALUE)

def at_bottom():
    return is_on(bottom_limit, LIMIT_PRESSED_VALUE)

def beer_on_cart():
    return is_on(beer_switch, BEER_PRESSED_VALUE)

def reset_pressed():
    return is_on(reset_button, RESET_PRESSED_VALUE)

def beer_on_train():
    return is_on(beer_on_train_switch, BEER_ON_TRAIN_PRESSED_VALUE)

def stop_wire():
    # True while the Pi holds the STOP wire low
    return STOP_WIRE_USED and is_on(stop_line, 0)


# ---------------- Raspberry Pi link ----------------
# Text lines ending in a newline, 115200 baud. See PI_PROTOCOL.md.

state = None
travel_mm = None
rx_buf = b""
go_requested = False
reset_requested = False
stop_requested = False
last_hb = 0
last_beer = None

def send(line):
    pi.write((line + "\n").encode())

def set_state(s):
    global state
    if s != state:
        state = s
        send("STATE " + s)

def status_line():
    return "STATUS {} beer={} on_train={} beers={} faults={} travel={}".format(
        state, int(beer_on_cart()), int(beer_on_train()), stats["beers"], stats["faults"],
        int(travel_mm) if travel_mm else 0)

def handle(cmd):
    global go_requested, reset_requested, stop_requested
    word = cmd.split(" ")[0].upper() if cmd else ""
    if word == "GO":
        if START_MODE != "pi":
            send("NAK GO LOCAL_MODE")
        elif state != "BOTTOM":
            send("NAK GO NOT_READY " + str(state))
        else:
            go_requested = True
            send("ACK GO")
    elif word == "STOP":
        stop_requested = True
        send("ACK STOP")
    elif word == "RESET":
        if stop_wire():
            send("NAK RESET STOP_WIRE_LOW")
        else:
            reset_requested = True
            send("ACK RESET")
    elif word == "STATUS":
        send(status_line())
    elif word == "PING":
        send("PONG")
    elif word:
        send("NAK " + word + " UNKNOWN")

def poll_pi():
    # Read whatever has arrived from the Pi and act on complete lines. Never waits.
    global rx_buf, last_hb
    n = pi.any()
    if n:
        rx_buf += pi.read(n)
        while b"\n" in rx_buf:
            line, rx_buf = rx_buf.split(b"\n", 1)
            handle(line.decode().strip())
        if len(rx_buf) > 200:
            rx_buf = b""          # junk with no newline
    now = time.ticks_ms()
    if time.ticks_diff(now, last_hb) >= HEARTBEAT_MS:
        last_hb = now
        send("HB")

def service():
    # Call often, moving or idle: reads the Pi, stops on STOP, reports beer-switch changes.
    global last_beer
    poll_pi()
    if stop_requested or stop_wire():
        halt("STOPPED", "stop from the Pi")
    b = beer_on_cart()
    if b != last_beer:
        last_beer = b
        send("BEER " + str(int(b)))


# ---------------- Fault and stop ----------------

def fault(message):
    halt("FAULT", message)

def halt(kind, message):
    # Stops the motor and waits. Restart with RESET from the Pi or by holding the reset button
    # for 1 second (only once the STOP wire is released). The restart homes the cart down.
    motor_stop()
    follow(None)
    if kind == "FAULT":
        stats["faults"] += 1
        save_stats()
        send("FAULT " + message)
    set_state(kind)
    print(kind + ":", message)
    print("Fix the problem, then hold the reset button for 1 second (or RESET from the Pi).")
    held_since = None
    while True:
        flash(RED, 500)    # flashing red until reset
        poll_pi()
        if reset_requested:
            restart()
        if reset_pressed() and not stop_wire():
            if held_since is None:
                held_since = time.ticks_ms()
            elif time.ticks_diff(time.ticks_ms(), held_since) >= RESET_HOLD_MS:
                restart()
        else:
            held_since = None
        time.sleep_ms(10)

def restart():
    lights(OFF)
    print("Restarting")
    send("RESTARTING")
    time.sleep_ms(200)
    reset()            # restarts the program, which homes the cart down


# ---------------- Measured shaft distance ----------------

def load_travel():
    # Returns the saved shaft distance in mm, or None if not measured yet.
    # The value is only used if it was measured with the same steps per mm.
    try:
        with open(TRAVEL_FILE) as f:
            spm, mm = f.read().split(",")
        if abs(float(spm) - STEPS_PER_MM) < 0.01:
            return float(mm)
    except (OSError, ValueError):
        pass
    return None

def save_travel(mm):
    with open(TRAVEL_FILE, "w") as f:
        f.write("{},{}".format(STEPS_PER_MM, mm))

def forget_travel():
    try:
        import os
        os.remove(TRAVEL_FILE)
    except OSError:
        pass


# ---------------- Trip counter ----------------
# Saved on the board in stats.txt so the totals survive power cuts.
# To start the counter again, delete stats.txt from the board in Thonny.

stats = {"beers": 0, "faults": 0, "belt_mm": 0.0}

def load_stats():
    try:
        with open(STATS_FILE) as f:
            beers, faults, belt_mm = f.read().split(",")
        stats["beers"], stats["faults"], stats["belt_mm"] = int(beers), int(faults), float(belt_mm)
    except (OSError, ValueError):
        pass

def save_stats():
    try:
        with open(STATS_FILE, "w") as f:
            f.write("{},{},{}".format(stats["beers"], stats["faults"], int(stats["belt_mm"])))
    except OSError:
        pass

def belt_checked():
    # After checking the belt, stop the program in Thonny and type:  belt_checked()
    stats["belt_mm"] = 0
    save_stats()
    print("Belt check recorded")


# ---------------- Motor ----------------

current_hz = 0

def motor_stop():
    global current_hz
    step.duty_u16(0)
    current_hz = 0

def motor_hz(hz):
    global current_hz
    hz = max(int(hz), 50)
    step.freq(hz)
    step.duty_u16(32768)   # 50% duty = one step per cycle
    current_hz = hz

def move(up, cruise_mm_s, slow_at_mm, max_mm, timeout_ms, light_from=None, pos_from=None):
    # Drives until the target switch is hit and returns the distance travelled (mm).
    # Distance is counted from the step rate sent to the driver over time.
    #   cruise_mm_s: top speed for this trip
    #   slow_at_mm:  start slowing to SPEED_SLOW_MM_S here (None = no slow zone)
    #   max_mm:      fault if the cart goes further than this without a switch
    #   light_from:  cart height at the start, for the follow light (None = no follow light)
    #   pos_from:    cart height at the start, for POS messages to the Pi (None = unknown, sends -1)
    if up:
        target, start_switch, name = at_top, at_bottom, "TOP"
    else:
        target, start_switch, name = at_bottom, at_top, "BOTTOM"

    direction.value(1 if up == UP_IS_FORWARD else 0)
    time.sleep_ms(5)

    speed = SPEED_START_MM_S        # speed being asked for (mm/s)
    target_speed = cruise_mm_s
    distance = 0.0
    slowed = False
    start = time.ticks_ms()
    last = start
    last_update = start
    last_pos = start
    motor_hz(speed * STEPS_PER_MM)

    while True:
        if target():
            motor_stop()
            follow(None)
            if slow_at_mm is not None and not slowed:
                print("Note: reached", name, "before slowing down; shaft may have changed")
            print("Reached", name, "switch after", int(distance), "mm")
            stats["belt_mm"] += distance
            return distance

        now = time.ticks_ms()
        dt = time.ticks_diff(now, last) / 1000
        last = now
        distance += (current_hz / STEPS_PER_MM) * dt   # distance moved at the rate actually sent

        if slow_at_mm is not None and distance >= slow_at_mm:
            target_speed = SPEED_SLOW_MM_S
            slowed = True

        # Change speed smoothly toward the target speed
        if speed < target_speed:
            speed = min(target_speed, speed + ACCEL_MM_S2 * dt)
        elif speed > target_speed:
            speed = max(target_speed, speed - ACCEL_MM_S2 * dt)

        # Update the step rate at most every 20 ms, and only if it changed
        new_hz = int(speed * STEPS_PER_MM)
        if new_hz != current_hz and time.ticks_diff(now, last_update) >= 20:
            motor_hz(new_hz)
            last_update = now

        flash(BLUE, 300)   # flashing blue while moving
        if light_from is not None:
            follow(light_from + distance if up else light_from - distance)

        service()          # Pi messages and the STOP wire, every pass
        if time.ticks_diff(now, last_pos) >= POS_EVERY_MS:
            last_pos = now
            h = -1 if pos_from is None else int(pos_from + distance if up else pos_from - distance)
            send("POS {} {}".format(h, int(current_hz / STEPS_PER_MM)))

        elapsed = time.ticks_diff(now, start)
        if elapsed > LEAVE_SWITCH_MS and start_switch():
            fault("wrong-end switch still on: wrong direction or stuck switch")
        if distance > max_mm:
            fault("went " + str(int(distance)) + " mm without reaching the " + name +
                  " switch. Check the switch, or hold reset at power-up to re-measure.")
        if elapsed > timeout_ms:
            fault("took too long to reach the " + name + " switch")

def learn_timeout_ms():
    return int(MAX_TRAVEL_MM / SPEED_LEARN_MM_S * 1000) + TIMEOUT_MARGIN_MS

def fast_timeout_ms(travel_mm):
    seconds = (travel_mm / SPEED_FAST_MM_S + SPEED_FAST_MM_S / ACCEL_MM_S2
               + SLOW_ZONE_MM / SPEED_SLOW_MM_S)
    return int(seconds * 1000) + TIMEOUT_MARGIN_MS

def home():
    # Position unknown: steady speed down to the bottom switch, nothing learned
    move(False, SPEED_LEARN_MM_S, None, MAX_TRAVEL_MM, learn_timeout_ms())

def light_start(up):
    # Cart height at the start of a trip for the follow light, or None for no light
    if up:
        return 0 if FOLLOW_ON_UP else None
    if FOLLOW_ON_DOWN and travel_mm is not None:
        return travel_mm
    return None

def trip(up):
    global travel_mm
    pos_from = 0 if up else travel_mm
    if travel_mm is None:
        print("Measuring the shaft (steady speed this trip)")
        d = move(up, SPEED_LEARN_MM_S, None, MAX_TRAVEL_MM, learn_timeout_ms(),
                 light_start(up), pos_from)
        if d >= MIN_TRAVEL_MM:
            travel_mm = d
            save_travel(d)
            print("Shaft measured:", int(d), "mm. Next trips use full speed.")
        else:
            print("Measured", int(d), "mm, too short to trust; will measure again")
        return

    d = move(up, SPEED_FAST_MM_S, travel_mm - SLOW_ZONE_MM,
             travel_mm + OVERRUN_MM, fast_timeout_ms(travel_mm), light_start(up), pos_from)

    # Follow small changes (belt stretch, switch adjustment); ignore big jumps
    if abs(d - travel_mm) <= travel_mm * 0.05:
        new = 0.8 * travel_mm + 0.2 * d
        if abs(new - travel_mm) >= 2:
            save_travel(new)
        travel_mm = new
    elif d < travel_mm:
        # Arrived well early: use the shorter distance so the next trip slows in time
        travel_mm = d
        save_travel(d)
        print("Shaft shorter than saved; updated to", int(d), "mm")


# ---------------- Beer detection ----------------

def wait_ms(ms):
    # Pause while still answering the Pi and watching the STOP wire
    end = time.ticks_add(time.ticks_ms(), ms)
    while time.ticks_diff(end, time.ticks_ms()) > 0:
        service()
        time.sleep_ms(10)

def wait_for_beer(timeout_ms=None):
    # True once the beer switch has held for BEER_CONFIRM_MS; False if timeout_ms passes first
    print("Waiting for beer")
    start_wait = time.ticks_ms()
    while True:
        service()
        if beer_on_cart():
            print("Beer detected, confirming")
            start = time.ticks_ms()
            while beer_on_cart():
                service()
                if time.ticks_diff(time.ticks_ms(), start) >= BEER_CONFIRM_MS:
                    return True
                time.sleep_ms(10)
            print("Beer switch released before 1 second, ignoring")
        if timeout_ms is not None and time.ticks_diff(time.ticks_ms(), start_wait) >= timeout_ms:
            return False
        time.sleep_ms(10)

def wait_for_train_load():
    # True once sensor 4 has seen the beer on the train for ON_TRAIN_CONFIRM_MS
    start_wait = time.ticks_ms()
    seen = None
    while time.ticks_diff(time.ticks_ms(), start_wait) < ON_TRAIN_TIMEOUT_MS:
        service()
        if beer_on_train():
            if seen is None:
                seen = time.ticks_ms()
            elif time.ticks_diff(time.ticks_ms(), seen) >= ON_TRAIN_CONFIRM_MS:
                return True
        else:
            seen = None
        time.sleep_ms(10)
    return False


# ---------------- Main program ----------------

print("Beer Elevator")
print("Steps per mm:", STEPS_PER_MM, " Start mode:", START_MODE)
lights(OFF)
send("HELLO BOS-ELEV 1.0")

if reset_pressed():
    forget_travel()
    print("Reset held at power-up: shaft distance cleared, next trip re-measures")
    while reset_pressed():
        time.sleep_ms(10)

load_stats()
print("Beers delivered:", stats["beers"], " Faults:", stats["faults"])

travel_mm = load_travel()
if travel_mm is None:
    print("Shaft not measured yet")
else:
    print("Saved shaft distance:", int(travel_mm), "mm")

if at_top() and at_bottom():
    fault("both limit switches on")

service()                  # a STOP held by the Pi at power-up keeps the cart still

if not at_bottom():
    print("Not at bottom, homing down")
    set_state("HOMING")
    home()

while True:
    set_state("BOTTOM")
    lights(GREEN)

    if START_MODE == "pi":
        print("Waiting for GO from the Pi")
        while not go_requested:
            service()
            time.sleep_ms(10)
        go_requested = False
        set_state("ARMED")
        lights(BLUE)
        if not wait_for_beer(ARM_TIMEOUT_MS):
            print("No beer arrived after GO")
            send("NOBEER")
            continue
    else:
        wait_for_beer()

    lights(BLUE)
    wait_ms(CONFIRM_SHOW_MS)

    print("Going up")
    set_state("UP")
    trip(up=True)

    set_state("TOP")
    lights(WHITE)
    if START_MODE == "pi":
        print("At top, waiting for sensor 4 (beer on train)")
        if not wait_for_train_load():
            fault("beer not on train: sensor 4 did not see it within " +
                  str(ON_TRAIN_TIMEOUT_MS // 1000) + " s")
        send("LOADED")
    else:
        print("At top, waiting for discharge")
        wait_ms(TOP_WAIT_MS)

    print("Going down")
    set_state("DOWN")
    trip(up=False)

    # The can should be gone. If it came back down, stop instead of looping.
    wait_ms(500)
    if beer_on_cart():
        fault("beer still on cart after discharge")

    stats["beers"] += 1
    save_stats()
    send("DONE " + str(stats["beers"]))
    print("Beers delivered:", stats["beers"])
    if stats["belt_mm"] >= BELT_CHECK_KM * 1000000:
        print("Reminder: check the belt tension, then run belt_checked()")
