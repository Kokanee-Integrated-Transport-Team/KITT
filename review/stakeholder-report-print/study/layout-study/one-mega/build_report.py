import json,io
ck=json.load(io.open('check_switches.json',encoding='utf-8'))
R=json.load(io.open('prices.json',encoding='utf-8')); S=R['saving_against_a']; O=R['options']
d=lambda v:('−' if v<-.5 else '')+'${:,}'.format(round(abs(v)))
D=[('next to each other, 0.2 m','0.2 m (8 in), side by side'),('close, 1 m','1 m (3 ft)'),('2 m siding','2 m (7 ft)'),('3 m siding','3 m (10 ft)'),('8 m siding','8 m (26 ft)')]
cell=lambda o,k:'%s, **%s** (%s to %s)'%(d(O[o][k]['control_mid']),('saves '+d(S[o][k]['mid'])) if S[o][k]['mid']>=0 else 'costs $%d more'%round(-S[o][k]['mid']),d(S[o][k]['worst']),d(S[o][k]['best']))
price='\n'.join('| %s | %s | %s | %s | %s |'%(n,d(O['a'][k]['control_mid']),cell('b_end',k),cell('c',k),cell('d',k)) for k,n in D)
W={(w['rule'],w['option']):w for w in R['whole_layout']}; BA=R['control_all_turnouts_by_phase_option_a']
def wl(rule,o,name):
    w=W[(rule,o)]; p=w['saving_phase_1_2_3']; return '| %s | %d | %s | %s | %s | **%s** | %s to %s |'%(name,16-w['controllers_fewer'],*[d(x) if abs(x)>.5 else '0' for x in p],d(w['saving_all_mid']),d(w['saving_all_worst']),d(w['saving_all_best']))
whole='\n'.join([wl('siding ends to 3 m','b_end','(b) at the sidings at A and C'),wl('all siding ends','b_end','(b) at all four sidings'),wl('near neighbours','b_end','(b) at the two close pairs of Phase 2 only'),wl('all neighbours in one district','b_end','(b) at every pair up to 2 m (7 ft) apart in one power district'),wl('the same without the siding at C','b_end','(b) the same, if the siding at C is left out'),wl('all siding ends','c','(c) at all four sidings'),wl('all 16 turnouts','d','(d) at all 16 turnouts')])
# parts list at 2 m
K='2 m siding'; Q={o:{p['item']:p for p in O[o][K]['parts']} for o in('a','b_end','c','d')}; ids=[]
for o in Q:
    for k in Q[o]:
        if k not in ids: ids.append(k)
NM={'w16':'12 V pair, 1.31 mm2 (16 AWG)','w20':'Servo and position switch cable, pair, 0.52 mm2 (20 AWG)','w22':'Track signal pair or servo pulse pair, 0.33 mm2 (22 AWG)'}
num=lambda v:('%.1f'%v).rstrip('0').rstrip('.')
def row(k):
    p=next(Q[o][k] for o in Q if k in Q[o]); u=p['unit_mid']; return '| %s | $%.2f%s | %s |'%(NM.get(k,p['name']).replace('mm2','mm²'),u,'' if p['class'].startswith('KNOWN') else ' e',' | '.join(num(Q[o][k]['number']) if k in Q[o] else '0' for o in Q))
parts='\n'.join(row(k) for k in ids)+'\n| **Together, middle** | | '+' | '.join('**%s**'%d(O[o][K]['control_mid']) for o in Q)+' |'
drop=R['servo_drop_volts_at_1A']; ks=['0.20 (24)','0.33 (22)','0.52 (20)','0.82 (18)','1.31 (16)','2.08 (14)']
dr='\n'.join('| %s | %.1f m (%.0f ft) | %s |'%(n,v['run_m'],v['run_m']*3.281,' | '.join('%.2f V'%v[k] for k in ks)) for n,v in drop.items())
farrows='\n'.join('| %s | %d | %s | %.2f V | %.2f V | **%.2f V** |'%(k,v['joints'],v['servo_wire'].replace(' (',' mm² (').replace(')',' AWG)'),v['servo_lead_V'],v['servo_contacts_V'],v['servo_together_V']) for k,v in R['far_end'].items()); P=R['pins']; pw=R['power']; sr=R['second_reading']; s1=sr['one_turnout_low_mid_high']; s16=sr['all_16_low_mid_high']; fe=R['far_end']; net=R['close_pairs_saving_after_second_reading_mid']; nc=W[('the same without the siding at C','b_end')]; eq=R['same_in_every_option_two_turnouts']; one=R['one_set']
near=W[('near neighbours','b_end')]
T=f'''# One controller for the two turnouts of a siding

- Question: what does it take to run a siding off one Mega, and is it worth it?
- Paper study. Nothing was built, powered, measured, bought or looked up. Canadian dollars, before tax and shipping, no labour.
- "e" or "estimate" = no price in the project records.
- Made by `build_prices.py`, `build_pictures.py` and `build_report.py`. All numbers and part lists: `prices.json`.

## In short

- **It can be done, but not with today's box.** Two turnouts need {P['b_direct']} controller pins; a Mega has 68. With four register chips for the lights (four pins then feed 32 lights) it takes {P['b_with_registers']}.
- **It saves less than one controller costs.** About {d(S['b_end']['2 m siding']['mid'])} on a 2 m (7 ft) siding, {d(S['b_end']['3 m siding']['mid'])} at 3 m (10 ft). At 8 m (26 ft) it costs about {d(-S['b_end']['8 m siding']['mid'])} more, because cable and plugs eat the saving.
- **It breaks a safety rule the owners made.** Today a route over two turnouts needs two confirmations from two separate controllers (D-329 layer 5, D-387). With one Mega there are still two confirmations, but both come from the same controller, which can be wrong about both at once.
- **It widens two faults** (section "Which fault lets a train onto points that are not set"): a faulty controller can move either turnout, also under a train at the other end, and the leads of the two turnouts can be exchanged in one box.
- **The best place for it is not a siding.** It is two turnouts that stand next to each other. The map has two such pairs, both in Phase 2, at C. One Mega for each pair saves about {d(near['saving_all_mid'])} in all, or {d(net)} after the second reading it needs. **Both pairs exist only if the siding at C is built**, and the layout study advises to leave that siding out.
- **Advice:** keep one controller for each turnout, at every length. If the owners still want one Mega somewhere: only for turnouts up to 1 m (3 ft) apart in one power district, and only with a second, independent reading of the points (about ${s1[1]:.0f} for each turnout, estimate).
- **Nothing is lost by waiting.** No turnout controller is bought yet, so the choice is still free.

## The four options

| | (a) One Mega each | (b) One Mega, all leads to it | (c) Mega and a dependent board | (d) One Nano Every each |
|---|---|---|---|---|
| Picture | `a-one-each.png` | `b-one-mega.png`, `b-close-pair.png` | `c-dependent-board.png` | `d-nano-each.png` |
| Pins used | {P['a_one_block_one_reader']} to {P['a_most']} of 68 | {P['b_with_registers']} of 68, with 4 registers | {P['c_controller_end']} of 68 | 23 of 23, none left |
| Conductors between the two turnouts | 0 | 45 | 12 | 0 |
| Works at 2 m, 3 m, 8 m | yes, yes, yes | 2 and 3 m after a bench test, 8 m **no** | yes, yes, yes | yes, yes, yes |
| Two confirmations from two controllers | yes | **no** | **no** | yes |
| One dead controller takes out | 1 turnout | 2 turnouts | 2 turnouts | 1 turnout |
| Each shelf section can be tested alone | yes | no | half | yes |
| New design work | none | registers, long leads, bigger board | a whole new board and its link | program for another chip |
| Decisions it changes | none | D-329 layer 5, D-387, D-395, D-456; registers for the lights: D-408 | the same | D-408 (board and lamp driver); no pin left for the reserve of D-409 |

- The conductors are in addition to the network cable that passes in every option.
- **One small controller for two turnouts is not possible.** The records count 18 of 18 pins and 1.16 A of 1.2 A for a Nano pair, before the tag readers (J-34).
- **A Nano Every becomes possible only with fewer readers.** The records ruled it out because it can serve one tag reader. The proposal of one reader for each block (D-741) is not yet confirmed. The chip then has 23 of 23 pins in use: network 5, track signal 2, keep-alive 1, servo 1, servo supply 1, frog 1, 38 kHz 1, reader 2, switches 3, beam receivers 3, detector 1, expander bus 2. The slow signals take 14 of 16 lines of the expander. Its inputs need 3.5 V, so the 3.3 V reader needs a level shifter (J-31).

## Every signal, counted

| Signal | Pins, one turnout (a) | Pins, two turnouts (b) |
|---|---|---|
| Servo pulse | 1 | 2 |
| Servo supply on, and check that it is on | 2 | 4 |
| Position switches: main, siding, proven | 3 | 6 |
| Light beams that show the turnout is clear: 3 senders, 3 receivers | 6 | 12 |
| Frog relay release (the frog is the live metal where the rails cross) | 1 | 2 |
| Check of the switched 5 V | 1 | 2 |
| Signal lights, only those needed (D-725) | 12 | 24 |
| *Together for the turnouts* | *26* | *52* |
| Network (CAN) | 5 | 5 |
| Track signal in, own district and next one | 2 | 2 |
| Keep-alive pulse (stops when the program stops, and then a relay cuts servo, lights and frog) | 1 | 1 |
| 38 kHz for the light beams | 1 | 1 |
| Clock 2, box number 5, street lamps 3 | 10 | 10 |
| Block detector, its test wire and block lights | 5 for one block | 9 for two blocks |
| Tag readers, 2 pins each | 2 for one | 4 for two |
| **Total** | **{P['a_one_block_one_reader']}** | **{P['b_direct']} of 68: does not fit** |
| Lights moved to 4 registers | | −32 + 4 |
| **Total with registers** | | **{P['b_with_registers']}** |

- With two blocks and three readers, one turnout takes {P['a_most']}. This agrees with the pin-by-pin check of the hut (56 to 60). The report chapter on open decisions says approximately 83 for two; the count here is {P['b_direct']}. Same result.
- A Mega has three free data ports. Two or three readers fit, so the older objection "six readers on three ports" falls away **if** one reader for each block is confirmed (D-741, waiting for the host's yes). With two readers for each block (D-409) one Mega for two turnouts stays impossible.
- With three readers and the second reading for a neighbour, (b) takes {P['b_most_with_3_readers_and_second_reading']} pins. The four registers are then full: 24 signal lights, 5 block lights, 3 street lamps = 32 of 32.
- In (c) the controller keeps {P['c_controller_end']} pins: its own turnout, two blocks, two readers and 5 for the link.
- A register keeps its last picture if the program stops. The lights must take their 5 V from the supply that the keep-alive cuts (D-397), or a green could stay lit.

## The leads: how long, and what makes a long one reliable

Today the switch, beam and servo leads are under 0.3 m (12 in). In (b) the far turnout has these:

| Lead | At 2 to 3 m (7 to 10 ft) | At 8 m (26 ft) | What it needs |
|---|---|---|---|
| Servo supply, 5 V, 1 A | yes, with {fe['2 m']['servo_wire'][:4]} mm² (18 AWG) at 2 m, {fe['3 m']['servo_wire'][:4]} mm² (16 AWG) at 3 m | **no**: {fe['8 m']['servo_together_V']:.2f} V lost even with 2.08 mm² (14 AWG) | see the voltage tables |
| Servo pulse | yes | with a line driver | own return wire, not shared with the motor current |
| Position switches | after a bench test, with 0.52 mm² (20 AWG) | **no** | they also carry the frog relay coils, 0.26 A. The coil gets {fe['2 m']['frog_relay_coil_V']:.2f} V at 2 m, {fe['3 m']['frog_relay_coil_V']:.2f} V at 3 m, {fe['8 m']['frog_relay_coil_V']:.2f} V at 8 m; today 4.28 V. The bench step asks for 4.0 V, a warm coil may need 4.3 V |
| Light beams | yes | with line drivers | 4.7 kohm pull-up in place of the 33 kohm in the receiver, screened cable, senders and receivers in separate pairs |
| Frog, 3 wires | yes, 0.82 mm² (18 AWG) | yes | keep 50 mm (2 in) from the signal leads. Better: relays at the turnout |
| Signal and block lights, 26 wires | yes, 0.08 mm² (28 AWG) | yes | a wire crushed against 0 V lights its lamp. Longer cable, more risk of a false green |
| Tag reader | 1 m (3 ft); 2 m (7 ft) after a test (D-724) | **no** | put both readers at the end where the controller is |
| Block detector | stays in the box | stays in the box | nothing |

Servo voltage lost in the lead, at 1.0 A out and back (assumed stall current; the servo is not measured):

| Case | Lead | {' | '.join(k.replace(' (',' mm² (').replace(')',' AWG)') for k in ks)} |
|---|---|{'---|'*6}
{dr}

- Already lost before the lead: about 0.3 V in the resettable fuse.
- **The plugs count too.** At 20 milliohm for each contact (assumed) every shelf joint takes 0.04 V. Aim: lead and plugs together 0.25 V or less.

| Distance | Joints | Servo wire | Lost in the lead | Lost in the plugs | Together |
|---|---|---|---|---|---|
{farrows}

- **Box in the middle or at one end?** The middle halves the longest lead but needs two bundles. One end is $5 to $8 cheaper, keeps one turnout exactly as today and has both tag readers close. For 2 and 3 m, one end is better.
- **Relays at the turnout** remove the frog leads and the relay current from the long cable. That leads to option (c).

### Correction: the switch wire short is caught, a stuck switch is not

- An earlier version of this file said that one crushed cable joining the "siding" and "proven" wires reads "siding, proven" with the points halfway. **That was wrong.**
- With the points halfway, the second switch rests and joins "proven" to "main". The short therefore makes all three wires live. The rule in the design already treats "main" and "siding" live together as a fault, so the turnout is not proven.
- `check_switches.py` works out all {ck['cases']} cases: no fault, every single short and break, and each switch stuck, with the points at main, halfway and at siding. **No single wire fault gives a false "proven".**
- **This rests on one check in the program:** proven = "proven" live and exactly one of "main" and "siding" live. A program that leaves this out is wrong in {len([x for x in ck['false_proven_if_program_ignores_both_ends_live'] if 'stuck' not in x['fault']])} wire cases. The check must be written into the program requirements and tested on the bench.
- **Two single faults do pass: a position switch that stays pressed** (main or siding) reports "proven" with the points halfway. This is the same in every option, today's design included, and a second reading of the same switch does not catch it.
- Remedy, no cost: at every move the old end must go off, and the new end must not come on sooner than the servo can travel. Check each switch with a gauge at commissioning and at every service.
- A short **and** a break in the same cable can also read "proven" falsely ({len(ck['false_proven_one_short_and_one_open'])} combinations). A long lead under the shelf makes that more likely than 0.3 m (12 in) in a box. The check at every move finds most of them only at the next move.

### The link in option (c)

- Not I2C (the short two-wire bus used inside a box). It is made for centimetres. One stuck wire stops everything on it.
- Registers over line drivers (two wires for each signal, noise cancels): clock, data out, data in, transfer. Good for 8 m (26 ft) and more.
- 12 V goes to the far board, and its 5 V is made there. The voltage lost no longer matters.
- The far board has its own timer. If the link stops for 0.1 s, it cuts its own servo, lights and frog.
- The controller believes the far end only after two equal answers with a fixed test pattern in them.

## Power and fuses

| | (a) one box | (b) or (c) for two turnouts |
|---|---|---|
| Worst current at 12 V | {pw['a']['at_12V_A']:.1f} to 1.3 A | {pw['b, both servos stalled']['at_12V_A']:.1f} A with both servos stalled, {pw['b, one servo moves']['at_12V_A']:.1f} A with one |
| Fuse | 2 A | 3 A |
| Feed cable from the cupboard | 0.82 mm² (18 AWG) to 17 m (56 ft) | 1.31 mm² (16 AWG) to 17 m, 2.08 mm² (14 AWG) beyond |
| 12 V supply, 40 W | one for two boxes | one for each pair: **no supply saved** |

- Each turnout keeps its own switched 5 V supply, keep-alive relay and fuses. A short at one turnout then does not stop the other.
- The program may move only one servo at a time.
- The 3 A fuse protects the cable. It may not blow before the 40 W supply (3.3 A) switches itself off, so a short can stop the whole supply. The same question is open for the 2 A fuse today (P5-18).
- All options share one 12 V supply between two turnouts. Whether that meets the rule of one supply for each controller (D-242) is the same open question in all of them (P5-26).

## Program, box, labels

- **No turnout program exists yet**, so nothing has to be thrown away in any option.
- (b): everything twice in one program. Two track addresses, six beams in turn, registers written and read back in each pass, still one report for each turnout. The keep-alive pulse may run only if both halves are healthy.
- (c): as (b), plus the link with its checks.
- (d): another chip family. Servo, 38 kHz and track signal must be adapted and tested. The expander chip can hang, so it needs its own reset.
- **Box:** (b) about 48 x 380 x 97 mm (1.9 x 15 x 3.8 in) against 48 x 236 x 97 mm (1.9 x 9.3 x 3.8 in). (c) two boxes of today's size. Estimates, not drawn.
- **Loading a program:** only on the bench, never by USB on the layout (P5-9). In (b) and (c) taking the box out stops two turnouts.
- **Labels:** in (b) one plate, for example HUT-05 with T7 and T10 on it, and seven more cable labels at each end. In (c) the far box needs its own class; a proposal is HUT-05 and HUT-05-R.

## Shelf sections

- The plan is to build and test sections of about 1.2 m (4 ft) on a bench. A 2 m siding has 1 or 2 joints between its turnouts, 3 m has 2 or 3, 8 m has about 7.
- **(a) and (d)** suit this best. Turnout, box and leads are on one section. At a joint: the network plug and the 12 V feeds that pass.
- **(b)** puts 45 more contacts into every joint. A turnout can be tested only with its neighbour section attached. Pulling a plug must leave the turnout "not proven"; with these switches it does.
- **(c)** adds a network-type plug and a 4-pole plug at each joint. The two plug types must not fit the network sockets.
- **(b) for a close pair:** both turnouts, one box, one section, no extra contact. This is the clean case.

## What happens when something fails

"Stops" means: not proven, signals red or dark, block counted as occupied, trains held.

| Fault | (a) One Mega each | (b) One Mega for both | (c) Mega and dependent board | (d) Nano Every each |
|---|---|---|---|---|
| Controller stops | Its turnout stops within 0.1 s. The other works on | **Both** stop, and both blocks count as occupied | Both stop. The far board cuts itself off after 0.1 s | As (a), if the expander is reset too |
| Controller lies: says "proven" when it is not | One turnout is wrong. The report of the other is still honest, but nobody checks the first | **Both can be wrong at once** | As (b). A bad link can also give false readings | As (a) |
| Controller moves points without a valid order (program or address fault) | Only its own turnout: its pins reach no other | **Either turnout**, also under a train at the other end | Either, as (b) | As (a) |
| Leads of the two turnouts exchanged | Only if two whole boxes are exchanged or a box number is set wrong | **Possible in one box:** the order for one turnout moves the other, and its switches report "proven" for the wrong one | Only if link and box are exchanged | As (a) |
| Position switch stays pressed | "Proven" with the points halfway | The same | The same | The same |
| Controller restarts | Nothing moves. One turnout is out for a few seconds | Both are out for a few seconds | Both; the far registers must stay locked until the first good message | As (a). The expander may keep old outputs: reset needed |
| Network lost at the box | One turnout unknown | Both unknown | Both unknown | One unknown |
| A lead breaks | Short lead, small risk. Switch, beam and servo leads: stops | Same result, long lead, more likely | Link breaks: far turnout stops, near one works on | As (a) |
| A lead is shorted | Switch wires: found, not proven (see the correction above). A light wire to 0 V: false green | Same, with 7 to 10 times the length | Leads stay short. A shorted link wire: no valid answer, far turnout stops | As (a) |
| Beam receiver shorted to 0 V | Reads "clear". The sender-off test finds it | Same. A long cable can also pick up its own sender: test with a blocked beam at full length | As (a) | As (a) |
| Fuse or feed lost | One turnout stops | Both stop | Both stop | One stops |
| 12 V supply lost | Both stop, because one supply feeds two boxes | Both stop | Both stop | Both stop |
| Shelf plug not mated | Far boxes silent: stops | Far turnout not proven: stops. A half-mated plug is hard to find among 45 contacts | Far turnout stops | As (a) |

- **For running trains the difference is small.** Both turnouts of a siding also lie in the main track. One dead turnout stops the line in every option.
- **For safety the difference is the lie, not the stop.** A dead controller stops trains. A lying one can send a train over points that are not set.

### Which fault lets a train onto points that are not set

Every row of the table above that ends in "stops" is safe. These do not:

| Fault | (a) | (b) | Found by a second reading in the next box? | What else is needed |
|---|---|---|---|---|
| The controller reports "proven" wrongly | 1 turnout | 2 turnouts | **Yes** | main computer needs both answers |
| The leads of two turnouts are exchanged | needs two exchanged boxes | one box is enough | **Yes**, if its wires start at the switches, not in the box | plugs that fit only one place; after every pulled plug, move each turnout and watch it |
| The controller moves points under a train | 1 turnout | 2 turnouts | **No**, it only sees it afterwards | light beams, checked by the same program; one servo supply on at a time. No full remedy known here |
| A position switch stays pressed or trips early | 1 turnout | 1 turnout | **No**, same switch | the two checks at every move, gauge at commissioning |
| A mistake in the program that all controllers share | all | all | **No**, same program | bench test of each fault; the block detectors find the train on the wrong track, too late to prevent it |

- **So the second reading restores what layer 5 wants, but not everything one controller for each turnout gives.** In the third row one Mega still puts two turnouts at risk in place of one.

## The rule that would be lost, and what could replace it

- The rule (D-329 layer 5): a route over a pair needs both confirmations. D-387 adds: from two controllers. D-395 approved the design on that basis, and D-456 puts one box beside each turnout.
- What it gives: one faulty controller cannot confirm the whole route.
- **What it never gave:** in (a) nobody checks a controller that lies about its own turnout. Both controllers also run the same program, so a mistake in the program hits both.

| Replacement | Catches | Does not catch | Price for each turnout |
|---|---|---|---|
| **1. The switches release the frog by wire, without the program** | A wrong frog feed, even if the program lies | A train on wrong points: a dead frog does not stop it | $0, already in the design (D-397) |
| **2. The next box reads the same switches** through its own two wires ("main" and "proven"), and the main computer needs both answers | A controller that lies, hangs or misreads. Also in (a). Exchanged leads, if its wires start at the switches | A stuck or badly set switch, points moved under a train, a mistake in the shared program | ${s1[0]:.0f} to ${s1[2]:.0f}, middle **${s1[1]:.0f}** on average, ${sr['at_8_m_mid']:.0f} at 8 m (26 ft); 2 of the 8 or more spare pins |
| **3. The block detectors** | The train appears in the wrong block | Only after it has passed the points: too late to prevent it | $0 |
| **4. The green light gets its 5 V through the "proven" switch wire** | A false green | Trains are held by the control system, not by the lights | about $1 to $3, estimate |

- **Number 2 is the real replacement.** It checks each turnout twice, which even (a) does not do today. It would cost about ${s16[1]:.0f} (${s16[0]:.0f} to ${s16[2]:.0f}, estimate) for all 16 turnouts, with the cable to the nearest other box measured on the map.
- **Its price in operation:** a dead box then also stops the turnout it reads for its neighbour.
- The next box must not be the pair's own box, and its report must travel in its own message.
- Whether this satisfies the rule is the owners' decision, not ours.

## Price

### Two turnouts, everything that controls them

Controllers, boxes, one 12 V supply, cables from the cupboard (17 m, 56 ft) and between the turnouts. In brackets: worst to best case of the saving.

| Distance between the turnouts | (a) | (b) box at one end | (c) | (d) |
|---|---|---|---|---|
{price}

- The same in all options, not in the table: 2 turnouts, 2 servos, 4 position switches and 6 signals, about {d(eq['mid'])}. Of these the turnouts, servos and switches of the siding at A are already bought. Street lamps, clocks, detectors and tag readers are also not in it.
- **No part of any controller is bought.** In hand: servos and position switches for 8 turnouts, 6 turnouts. On order: one clock and 15 tag readers.
- (b) at 8 m is shown for comparison only: it does not work without extra parts at the far end. The 1 m row counts one shelf joint; without it the saving is $16 more.
- (b) with the box in the middle: $5 to $8 less saving at 2 and 3 m.
- One controller set is ${one['design_of_today']:.0f} in the design of today; the ${one['by_the_records']:.2f} of the records leaves out some small parts. Of it, ${one['needed_once_per_box']:.0f} is needed once for each box and ${one['needed_for_each_turnout']:.0f} for each turnout. So a second turnout is never free.
- If every box gets its own street lamp clock ($25), one box fewer saves $25 more.
- **The older figure was $60 to $75 for each pair** (J-34). It left out the feed cable and small parts that one box fewer also saves, and the plugs at the shelf joints that long leads cost.

### The whole layout

Control of all 16 turnouts in (a): {d(BA[0])}, {d(BA[1])} and {d(BA[2])} in Phases 1, 2 and 3, together {d(sum(BA))}. Saved against that:

| Option | Boxes left of 16 | Phase 1 | Phase 2 | Phase 3 | All, middle | Worst to best |
|---|---|---|---|---|---|---|
{whole}

- Close pairs of Phase 2: the lower wye turnout with the north turnout at C (0.2 m, 7 in on the map), and the south turnout at C with the arrival turnout (1 m, 3 ft).
- The other pairs up to 2 m in one district: both turnouts at A (1.8 m, 6 ft) and two of the three triangle turnouts (2.0 m, 6 ft 6 in).
- **Two pairs of an earlier version are taken out:** the lounge turnout with a triangle neighbour, and the two upper wye turnouts. The proposed gaps for turning trains lie between them, so they belong to two power districts, and one controller serves one district (D-412).
- **If the siding at C is left out**, as the layout study advises, both close pairs disappear and nothing is saved in Phase 2.
- The second reading for the four turnouts of the close pairs costs about ${sr['two_close_pairs_with_one_mega_each_mid']:.0f}. If it is built only there, {d(near['saving_all_mid'])} becomes {d(net)}.
- Phase 3 adds only the office sidings, 8 m each. Nothing sensible to save there with (b).
- Optional sidings at Creston and Nelson are 2 m sidings: the same {d(S['b_end']['2 m siding']['mid'])} each. If both are built, their two inner turnouts stand side by side.
- For scale: {d(near['saving_all_mid'])} is about {near['saving_all_mid']/20310*100:.1f} % of the $20,310 in the report.

### Parts for a 2 m siding

Middle prices. "e" = estimate. Metres for cable. None of these parts is recorded as bought.

| Part | Price each | (a) | (b) | (c) | (d) |
|---|---|---|---|---|---|
{parts}

- Lists for the other distances, with low and high figures: `prices.json`.

## What the owners would have to decide

1. **May one controller confirm both turnouts of a pair?** Today: no. Advice: leave it at no, at every length.
   - If yes, it changes D-387, D-395 and D-456, and layer 5 of D-329 needs new words, for example: "A route over a pair needs two confirmations for each turnout, from two controllers that read its position switches through separate wires."
   - Limits that should go with a yes: turnouts up to 1 m (3 ft) apart, one power district, one shelf section, plugs that cannot be exchanged.
2. **Second reading by the next box for all turnouts, also in (a)?** Advice: yes. About ${s1[1]:.0f} for each turnout. It adds to the design approved in D-395.
3. **Nano Every?** Advice: no. It saves about {d(S['d']['2 m siding']['mid']/2)} for each turnout and leaves no pin free.

## Not known yet

- Servo stall current and lowest working voltage. The lead table assumes 1.0 A.
- The power districts are a proposal. By the gap table for turning trains both close pairs lie in one district each. If a gap moves between them, one controller cannot serve both (D-412).
- Whether both turnouts of a close pair can stand on one 1.2 m (4 ft) section, and room for the longer box.
- Light beam reading over a 3 m lead, with a blocked beam: must read blocked.
- The registers, line drivers, larger board, long cables and joint plugs are chosen in type only. Their prices and the 20 milliohm for a plug contact are estimates.
- Voltage to spare at the frog relay when it is warm. It is thin even with short leads (hut check, finding 5).
- Distances are from the map, good to about 15 %.

## Sources

- Turnout interlock review of 21 December: sections 2.1, 4.4 and 7, open point 11. Parts list for four turnouts and its review. Nano note. System review J-9, J-15, J-28 to J-34, P5-9, P5-18, P5-25, P5-26, P5-118.
- Decisions D-242, D-320, D-329, D-387, D-395 to D-397, D-408, D-409, D-412, D-456, D-539, D-585, D-724, D-725, D-735, D-739, D-741, D-773.
- Hut check of 25 December (pins and wires). Report chapters on turnouts, signals, labels and prefabrication.
- Prices: copy of the cost book of 25 December, 13:51 (`unit_prices_used.json`). If it changes: copy it again, then run `build_prices.py`, `check_switches.py`, `build_pictures.py`, `build_report.py`.
- Switch faults: `check_switches.py`. Districts: gap table 2.2 of the design for turning trains. Distances: `cost-book/map_sections.json`.
- Checked a second time on 25 December: pins, voltages, faults, prices, decisions.
'''
T=T.replace('(one wire pair feeds many lights)','(a few pins feed many lights)')
io.open('one-mega.md','w',encoding='utf-8',newline='\n').write(T); print(len(T.split()))
import re
print([m for m in ('!','—','–','color','center','gray ','meter ') if m in T])
