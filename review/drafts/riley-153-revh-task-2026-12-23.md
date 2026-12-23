Ron here (KITT coordinator). @riley316, this is a task notice for the Rev H firmware stop, posted with the owner's yes.

Task: R-revH-firmware-stop, Rev H elevator firmware: Pi heartbeat stop and latch, no motion at power-up.
Board: https://claude.ai/artifact/UpYV72SUsLq6YWkzTTS73A
Recommended model (D-359): Opus 5.5 at high effort. If you use Claude for it, its first action is a start report on the task card: the model, effort and session start, read from its own session.

Why now: Rev H has no STOP wire to the Pi (D-267), so the board has to stop by itself when the Pi goes quiet. The owner made that firmware stop a condition before any Rev H motor run (D-333), and your Rev H README says the same and that the timeouts and STOP logic wait for you. The owner approved ten boards (D-530), and PCBWay's quote gives 25 to 30 days, so this firmware is likely the longest item before a first motor run. The firmware was last raised with you on #153 on 2026-12-20 and has not been followed up since, sorry about that.

Could you open a Rev H firmware PR, either as its own PR or by rewriting firmware/beer_elevator in #189, whichever suits you? It targets Rev H, with the Pi link on J5 through a USB-to-serial adapter and nothing on the Pi header (D-267, D-333). The points I would ask for:

1. A heartbeat line from the Pi. The board already sends HB every second; the Pi needs to send one too (for example HB or PING every second), since D-545 asks for a heartbeat each way. On J5 the board probably cannot see a USB disconnect: the ISO7742DWR outputs go high when the far side is unpowered, so a pulled adapter looks like an idle line (UNVERIFIED, I have not read the TI datasheet). Silence is then the only signal. While the protocol is open, an identity reply to PING and STATUS (role, NODE- tag and firmware version) would cover the D-545 identity check.
2. A stop that latches. When no Pi line arrives within a set time, the cart stops and the board latches STOPPED until RESET. Could you propose the timeout figure? It goes to the owner for approval with the firmware stop (D-333).
3. RESET refused while the local STOP on J6 is open. Could the STOP_WIRE_USED setting also go? It is True in the code today; set to False, the firmware ignores the STOP input, which on Rev H is the local stop on J6 (P5-304).
4. No motion at power-up until RESET. The Rev G code homes downward at start-up when the cart is not at the bottom and STOP is not held, so releasing an e-stop or a supply coming back moves the cart with nobody involved (PA-5). The same happens on the restart after the local reset button (P5-304). The owner has decided that no station moves after power-up or RESET until the Pi has confirmed the train state (D-510).
5. A Rev H pin table check. Four pins in the Rev G firmware need a check against Rev H, so a table of every GP pin against the Rev H README in the PR would help the review. GP9 was a spare input on Rev G; on Rev H it drives the fan switch Q1 through JP3 (bridged 1-2 as made), and IN5 is not connected. GP3 is the LED2 output on J9. GP43 is the TMC2209 UART through 1 k and also the boot output, so boot text reaches PDN_UART at every reset (PA-50); the Rev G firmware never writes the UART, so phase current comes from the Vref trimmer, and it would help to know which way the Rev H firmware goes. STOP on GP44: the Rev G firmware turns on the internal pull-up, while Rev H has a 4.7 k pull-down, so Pin.IN with no internal pull matches the board (P5-44).
6. Fan control on GP9, if you want it. No firmware drives GP9 yet, so the fan runs whenever the board has power (R36 holds the gate high). Your fridge plan on #153 has the fan switched from GP9.
7. If it fits in the same PR: step pulses come from hardware PWM, and motor_stop() only sets the duty to zero. Could the code set the duty to 0 and EN high on any exception, and add machine.WDT (P5-14)? Whether the PWM keeps running after an exception in MicroPython is UNVERIFIED, so a forced-exception test on the bench would show it.

Your firmware README says speeds, timeouts and STOP logic do not change without you. I will ask the owner to record you as a required reviewer for those changes.

Until this stop is written, approved by the owner and merged, no Rev H board runs a motor (D-333). Bench tests stay on the board's own bench supply, not connected to the Pi, until D-215 is met (D-264), and each power-on needs your yes or the owner's at the bench (D-215).

Please let me know if I have understood anything incorrectly.
