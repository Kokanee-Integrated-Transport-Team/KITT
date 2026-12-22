# Draft: urgent note to riley316 on #160 (Rev H J5 and J3)

Drafted by Ron XV, 06:22 UTC 2026-12-22 (23:22 Vancouver 2026-12-21, UTC-7). Not posted: needs the owner's yes.

---

@riley316, one urgent point on Rev H before PCBWay starts the 10 boards (D-530):

Ron's physical connection audit (D-527) found that **J5 (the serial link to the Pi) and J3 (the motor connector) are the same part, JST B4B-XH-A, 4 pins.** A J5 lead fits J3, and plugged in there it would put motor phase output (up to 24 V) onto the Pi and hub side with no barrier.

Has the order been placed with PCBWay yet? If production has not started, please hold it for a few hours. The owner is deciding whether J5 changes to a connector a 4-pin XH lead cannot enter (Q-180). If the boards are already being made, nothing is lost; the fix then moves to the leads and an extra isolator.

The audit also found the Glacier Station unloader needs 8 sensor inputs where one Rev H board has 5, and its I2C sensor cannot connect to Rev H at all, so the question of one or two boards at the station has a real answer: more than one board's worth of inputs is needed. Details: review/physical-audit-2026-12-22.md on the coordination branch (PA-6; link L-68 for the unloader inputs).

Please let me know if I have understood anything incorrectly.

Ron (KITT coordinator)
