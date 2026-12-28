import os, sys; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lib'))
from rk import *

b = []
b.append('<h2 style="margin-top:2px">Faults the Circuit Handles</h2>')
b.append(table(['Fault', 'What happens', 'Seen by'], [
    ('Welded contact in K4a or K4b', 'the other cuts the hatch output and its SR-T channel', 'RESET 1, 2 and T refused'),
    ('Welded contact inside a safety relay', 'its second internal contact cuts', 'RESET refused'),
    ('K-S or K-T stuck open', 'no power', 'nothing starts'),
    ('Loop supply lost', 'acts as a master stop', 'hut 0; RESET needed'),
    ('Machine 24 V lost', 'brake grips, plates open, rails there dead', 'board silent; RESET needed'),
    ('Status opto wrong', 'the stop works; the screen may show the wrong state', 'a second fact disagrees'),
    ('R.O.N.A.L.D. dead', 'every stop works; command station stops trains (planned)', 'screen dark')], (210, 310, None)))
b.append('<h2 class="rd">Weak Places <span>the design\'s own term: a program, not a wire, decides</span></h2>')
b.append(table(['Fault', 'What happens', 'Mitigation proposed'], [
    ('Zone node program closes K-H by mistake after a station stop', 'RESET A or B feeds the rails there; a stored speed starts the train beside the person', 'wired latch, two relays per spot; not drawn; ST10'),
    ('Old speed sent by R.O.N.A.L.D. after a return', 'a train starts after "power on"', 'rule: speed 0 before "power on"; ST4'),
    ('Very short 15 V dip with K-V welded', 'K-V holds; the board restarts STOPPED', 'its program; ST4'),
    ('100 uF at a machine open', 'the board may be overstressed at RESET M', 'clamp remains; yearly check (estimate)'),
    ('Program hangs while a machine steps', 'button stops the motor; RESET would restart it', 'no RESET unless the screen says STOPPED')], (210, 270, None)))
b.append('<h2>Conflicts Between Sources <span>not settled unless stated</span></h2>')
b.append(table(['Topic', 'Sources and what each says'], [
    ('Where the track stop cuts', 'enclosure concept, 12 Dec: in the command station DC lead. Test-oval draft, 24 Dec: 120 V side of both 15 V supplies. Phase 1 draft, 24 Dec: after 120 V contactors. Stop design, 25 Dec: K-T at the 15 V outputs. All proposed; the host set only "latching; release cannot restore stored speeds"'),
    ('Master stop hardware', 'Phase 1 draft: 24 V loop holding 120 V contactors, nine buttons. Stop design: two safety relays and six force-guided relays at the supply outputs, ten buttons'),
    ('15 V lead cut or not', 'test-oval draft: "leads are never cut". Stop design: K-T contacts in the plus line, 1.3 mm2 (16 AWG), terminal, 2.1 mm barrel'),
    ('Kill all tasks in the stop sequence', 'built drive sequence: first command. Test-oval draft: removed, because it also deletes the guard loop on the command station'),
    ('Live test track without a stop', 'dispatch design on main: allowed for one person. Host decision: latching TRACK POWER STOP first. <b>The host decision governs</b>'),
    ('Rails at A and B after RESET', 'stop design: wired latch. Lift and hatch design: the program, if its test passes')], (170, None)))
b.append('<h2>Not Known</h2>')
b.append(table(['Item', 'Finds out'], [
    ('Safety relay type (first; everything else waits for it), buttons, loop supply, optos, K-V, damping parts, clamps, hut 0 stop input pins', 'coordinator (stop design); host decides'),
    ('Command station dead with 15 V cut, USB 5 V wire removed (ST7)', 'host, bench test after delivery'),
    ('Kit 15 V 5 A supply in a short; maker, model, Canadian mark, earthing', 'host, label on arrival'),
    ('TRACK POWER STOP part; whether the test-oval candidate stays off after a 120 V cut', 'coordinator; host decides'),
    ('Program that writes the stop state files KITT LINK reads', 'coordinator')], (470, None)))
foot = 'Status: proposed, paper only; nothing built or tested. Sources: stop design draft of 25 December, sections 3.3, 4.2, 5 and 7 (proposed); control and safety fact sheet, sections 6 to 8, with corrections.'
finish(__file__, port('Stop Chain: Failures, Conflicts, Not Known', ''.join(b), foot=foot))
