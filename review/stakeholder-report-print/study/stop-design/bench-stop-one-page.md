# Bench emergency stop, one page (proposed, not built or tested)

**Now allowed:** a bare Rev H board on its own bench supply; a person says yes to each power-on. **Not yet:** a motor on the board. That needs the program's stop approved and merged, and tests 1 to 4 passed. **Never here:** the railway or its main computer.

**How it works.** The red button has two separate contacts. A safety relay (SR) watches both and opens **J2**: motor power is cut without any program. **J6** only tells the program.

```
24 V bench supply, floating, 2.5 A limit - FUSE 3 A slow - TB+      0 V = TB0
100 uF 50 V:  plus on TB+, minus on TB0        TB+ - J1.1    TB0 - J1.2
TB+ - FUSE 1 A -+- SR supply - TB0
                +- SR contact 2 - 4.7 k - light of opto O1 - TB0
red button: contact 1 - SR channel 1, contact 2 - SR channel 2      RESET button - SR start input
J2.1 - SR contact 1 -(M)- diode 3 A -+- 22 ohm -------+- J2.2
                                     +- K-SC contact -+
J2.2 - K-SC coil 24 V - TB0  (diode across the coil)
(M) - 4.7 k - light of opto O2 - TB0
J6.1 - O1 transistor - J6.2         J26.1 - O2 transistor - J26.2
J5 (1 V, 2 GND, 3 TXO, 4 RXI) - USB-to-serial adapter - bench computer
J3 - motor, last, only when allowed
```

Wires: supply 0.82 mm2 (18 AWG); J1 1.3 mm2 (16 AWG); J2, SR, buttons, motor 0.33 mm2 (22 AWG); J5, J6, J26 0.20 mm2 (24 AWG). Board leads 0.3 m (1 ft). Not chosen yet: SR, buttons, optos, K-SC, 22 ohm, 100 uF, adapter.

- **Pin 1 = square pad. Ignore the legends on the back,** their order is reversed.
- **Mark the J2 plug in colour.** It also fits J6, J7 and the inputs; any closed switch in J2 defeats the stop. J3 and J5 share a plug too.
- Supply off for every change. Wire J1 first, then switch on at the 120 V side: never plug live 24 V or the motor.
- K-SC, a small relay, bridges the 22 ohm (5 W, flameproof, fusible) after start-up, else it burns. (M) is a joint.
- **USB-C only to load the program, with the 24 V off.** Unplug it before the 24 V goes on.

**The program**

1. J6 open = STOP, read every millisecond: step pulses and driver off within 10 ms, waiting orders deleted.
2. J6 closed again, power-up or restart: **nothing moves, no homing.** Only a new order moves it, homing slowly first. J6 closed at the start: ask for a press of the button.
3. J6 and IN6 ("feed is live") disagree for 0.3 s, or any error: stay stopped. No message clears a stop.

**Every restart:** look, release the button, **wait 3 s, RESET only if the screen says STOPPED.** If not: supply off, wait 10 s, start again.

| # | Do, and write down | Pass |
|---|---|---|
| 1 | Supply off, meter | button under 1 ohm, open when pressed; J2 open; pin 1 right |
| 2 | Supply on, touch nothing | SR off, STOPPED, J2.1 under 30 V (scope) |
| 3 | RESET, stop, 10 times | no step pulses; J2.2 rises over 10 ms or more; 1 s later under 0.1 V across 22 ohm |
| 4 | Open channel 1, then 2, then join them | SR off each time, RESET refused |
| | **Stop here until the merge.** Then motor clamped, bare shaft | |
| 5 | Full speed, press, 20 times | still in 0.1 s, also after release and after RESET |
| 6 | Bridge contact 1, run, press; then contact 2 | the other one stops it; RESET refused |
| 7 | Hold RESET, release the button; cut and return the supply | SR stays off |
| 8 | Pull J6 while running; then bridge J6 and press | stops both times, no return; bridged: FAULT |
| 9 | Freeze the program while stepping, press | still in 0.1 s. No RESET: supply off |
| 10a | On the machine, button pressed, supply off, then on: lower a full-can weight on a cord | J2.2 **under 29 V** (scope), else a clamp first |
| 10b | Run it, press, 10 times, from 0.1 m (4 in), then higher | hands away; under 29 V; held or caught; no return |

**A stop does not hold a load.** A brake or spring that holds without power is still to be added by the owner of the machine design, before the main computer is connected. Hands near only with the button pressed **and** the supply off, never under a load.
