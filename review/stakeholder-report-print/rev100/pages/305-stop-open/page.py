import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

b = []
b.append('<h2 class="rd" style="margin-top:2px">Weak Places <span>a program, not a wire, decides; each needs a bench test before use</span></h2>')
b.append(table(['Fault', 'What happens', 'Mitigation proposed'], [
    ('Zone node program closes K-H by mistake after a station stop', 'RESET A or B feeds the rails there; a stored speed starts the train beside the person', 'wired latch, two relays per spot; not drawn; ST10'),
    ('Old speed sent by R.O.N.A.L.D. after a return', 'a train starts after "power on"', 'speed 0 to every loco before "power on"; ST4'),
    ('Very short 15 V dip, or K-V welded', 'K-V may not drop; only the command station program keeps the outputs off (restarts STOPPED)', 'its program; ST4'),
    ('100 uF at a machine open', 'the board may be overstressed at RESET M', 'clamp remains; yearly check (estimate)'),
    ('Program hangs while a machine steps', 'button stops the motor; RESET would restart it', 'no RESET unless the screen says STOPPED'),
    ('Pi stops during a supervised drive (test track today)', 'the loco keeps its last speed until track power is cut by hand', 'accepted for the test track only')], (220, 270, None)))
b.append('<h2>Conflicts Between Sources <span>open unless stated</span></h2>')
b.append(table(['Topic', 'Sources and what each says'], [
    ('Where the track stop cuts', 'enclosure concept, 12 Dec: command station DC lead. Test-oval draft, 24 Dec: 120 V side of both 15 V supplies. Phase 1 draft: after 120 V contactors. Stop design, 25 Dec: K-T at the 15 V outputs. Host requirement only: latching; release restores no stored speed'),
    ('Master stop hardware', 'Phase 1 draft: 24 V loop holding 120 V contactors, nine buttons. Stop design: two safety relays, six force-guided relays at the supply outputs, ten buttons'),
    ('15 V lead cut or not', 'test-oval draft: "leads are never cut". Stop design: K-T contacts in the plus line, 1.3 mm2 (16 AWG), 2.1 mm barrel'),
    ('Kill all tasks in the stop sequence', 'built drive sequence: first command. Test-oval draft: removed; it also deletes the guard loop on the command station'),
    ('Rails at A and B after RESET', 'stop design: wired latch. Lift and hatch design: the program, if its test passes'),
    ('Station bus', 'host: CAN or RS-485 on Cat5e. Phase 1 draft: RS-485'),
    ('Enclosure place', 'proposed on top of the fridge (host, 27 Dec). Earlier: electrical middle of the track; at E2; in or at the wellness room'),
    ('Watchdog change', 'stacked on a superseded change; conflicts with main; who reworks it: not known'),
    ('Settled', 'hut 0 power: own supply. Command station supply: 15 V 5 A kit. Isolator chip: ADuM4160. Common ground: none. BD20 inputs: turnout Megas. Rev H link: J5. SSH: none. Live test track: latching stop first')], (150, None)))
b.append('<h2>Not Known</h2>')
b.append(table(['Item', 'Finds out'], [
    ('Safety relay type (first; all else waits for it), buttons, loop supply, optos, K-V, damping parts, clamps, hut 0 stop input pins', 'coordinator; host decides'),
    ('Command station dead with 15 V cut and the USB 5 V wire removed (ST7); kit 15 V supply in a short, maker, Canadian mark, earthing', 'host: bench test, label'),
    ('TRACK POWER STOP part; whether the test-oval candidate stays off after a 120 V cut', 'coordinator; host decides'),
    ('Program that writes the stop state files KITT LINK reads', 'coordinator'),
    ('Pi supply: replace or reuse; UPS for the Pi; hut 0 supply input and voltage; 5 V for the temperature bar and EPICAC', 'coordinator proposes; host decides'),
    ('Isolation rating of the Adafruit 2107; lead with no 5 V wire; CAN adapter listen-only support and terminator', 'coordinator; bench check on arrival'),
    ('Keyboard wired or wireless; watchdog bench test on this Mega; office network details; Pi operating system version', 'host')], (500, None)))
foot = ('Proposed, paper only; nothing built or tested. Required and not built: see Failure Modes and Responses. Sources: stop design draft of 25 December, sections 3.3, 4.2, 5 and 7 (proposed); supervised drive document on main; '
        'GitHub state of the watchdog change, 27 December; control and safety fact sheet, sections 6 to 8, with corrections.')
finish(__file__, port('Stop Chain: Conflicts and Not Known', ''.join(b), foot=foot))
