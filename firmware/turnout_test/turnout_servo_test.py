# Turnout servo test: ESP32-WROVER + Adeept AD002 micro servo (MicroPython)
#
# Wiring (see turnout-wiring.svg)
#   GPIO 27        -> servo signal (orange)
#   GND            -> breadboard - rail
#   5 V supply +/- -> breadboard +/- rails -> servo red / brown
#
# Run it from Thonny with F5, then type commands in the Shell.

import json
import time
from machine import Pin, PWM

SERVO_PIN = 27

# Positions are pulse widths in microseconds (about 10 us per degree).
CENTRE_US = 1500
MIN_US = 1000               # Hard limits, well inside the servo's end stops.
MAX_US = 2000

STEP_US = 6                 # Travel every 20 ms. Smaller = slower points.
NUDGE_US = 10
SETTLE_MS = 400
RELEASE_AFTER_MOVE = True   # Stops buzzing. Set False if the points spring back.

AUTO_MOVES = 20
AUTO_PAUSE_MS = 2000

SETTINGS_FILE = "turnout.json"   # Saved on the ESP32.
settings = {"closed": 1500, "thrown": 1350, "last": CENTRE_US}   # 90 and 75 degrees

HELP = """
m  centre (do this BEFORE fitting the servo horn)
c  go to closed          t  go to thrown
+  nudge up              -  nudge down
[  save as closed        ]  save as thrown
a  cycle automatically   ?  show this help
q  quit                  1450  go to that position
Press Enter after each command."""

# Zero duty means no pulses until the first move. (Starting with duty_ns fails on v1.27.)
servo = PWM(Pin(SERVO_PIN), freq=50, duty_u16=0)


def load_settings():
    try:
        with open(SETTINGS_FILE) as f:
            settings.update(json.load(f))
    except (OSError, ValueError):
        pass                # First run: keep the defaults.


def save_settings():
    with open(SETTINGS_FILE, "w") as f:
        json.dump(settings, f)


def pulse(us):
    servo.duty_ns(us * 1000)


def position_name(us):
    if us == settings["closed"]:
        return "CLOSED"
    if us == settings["thrown"]:
        return "THROWN"
    if us == CENTRE_US:
        return "CENTRE"
    return "custom"


def move_to(target):
    target = max(MIN_US, min(MAX_US, target))
    current = settings["last"]
    pulse(current)          # Wake the servo where it already is, then ramp.
    while current != target:
        time.sleep_ms(20)
        current += max(-STEP_US, min(STEP_US, target - current))
        pulse(current)
        settings["last"] = current
    time.sleep_ms(SETTLE_MS)
    if RELEASE_AFTER_MOVE:
        pulse(0)
    print("At", current, "us", position_name(current))


def auto_cycle():
    print("Cycling", AUTO_MOVES, "moves. Press Ctrl+C to stop early.")
    try:
        for n in range(1, AUTO_MOVES + 1):
            print(n, end=": ")
            if settings["last"] == settings["thrown"]:
                move_to(settings["closed"])
            else:
                move_to(settings["thrown"])
            time.sleep_ms(AUTO_PAUSE_MS)
        print("Cycling finished")
    except KeyboardInterrupt:
        pulse(0)
        print("\nCycling stopped")


def show_status():
    print("Now", settings["last"], "us | closed", settings["closed"],
          "us | thrown", settings["thrown"], "us")


def run_command(cmd):
    if cmd == "m":
        move_to(CENTRE_US)
    elif cmd == "c":
        move_to(settings["closed"])
    elif cmd == "t":
        move_to(settings["thrown"])
    elif cmd == "+":
        move_to(settings["last"] + NUDGE_US)
    elif cmd == "-":
        move_to(settings["last"] - NUDGE_US)
    elif cmd == "[":
        settings["closed"] = settings["last"]
        print("Saved closed =", settings["closed"], "us")
    elif cmd == "]":
        settings["thrown"] = settings["last"]
        print("Saved thrown =", settings["thrown"], "us")
    elif cmd.isdigit():
        move_to(int(cmd))   # Go straight to a pulse width, e.g. 1450.
    elif cmd == "a":
        auto_cycle()
    elif cmd == "?":
        print(HELP)
        show_status()
    else:
        print("Unknown command. Type ? for help.")
        return
    save_settings()


def main():
    load_settings()
    print("Turnout servo test on GPIO", SERVO_PIN)
    print(HELP)
    show_status()
    try:
        move_to(settings["last"])
        while True:
            cmd = input("turnout> ").strip().lower()
            if cmd == "q":
                break
            if cmd:
                run_command(cmd)
    except KeyboardInterrupt:
        print()
    finally:
        pulse(0)
        save_settings()
        print("Servo released. Press F5 to run again.")


main()
