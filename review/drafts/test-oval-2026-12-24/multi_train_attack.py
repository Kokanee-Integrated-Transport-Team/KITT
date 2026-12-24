#!/usr/bin/env python3
"""
multi_train_attack.py  -  attack model of the KITT multi-train logic (draft 1).

Paper only. Explicit-state search of an abstraction of:
  route task (R0, R1, R3, cancel, A, B, C, A', B', C'), driver (start, body,
  run-through hand-over, halt, arrive, resume), timer (TMR, END), reservations
  (blocks, DRV, TMR, CLAIM), latches (HELD, READY, DRVON, HALT, LINK, THRU, END,
  RETRY), the block guard, the Pi's EMPTY latches, and trains on the oval
  (4 stands, 2 curves, 4 turnouts as "which stand does this end of the curve
  point to").

Tasks are interleaved one step at a time in ANY order (a superset of the
firmware's strict round robin). Part 2 of the script checks the one race where
that matters under strict round robin with the opcode counts of the listing.

Modes
  H  honest broker: driver starts only for the train standing in s1 with no
     task; THRU only for a ready onward leg of a running train; retry and
     resume only for a stopped train. Route starts and cancels: anything.
  N  nonsense: any driver start (any train, any ready leg, a second task for
     the same address), THRU at any time, retry and resume at any time.

Faults (budget, default 1 per run):
  stale(b)     the EMPTY latch of block b reads clear (stale node, late frame,
               detector stuck occupied, lost LATCH). Can end again for free.
  stuckset(b)  the EMPTY latch of b reads set (lost UNLATCH, detector stuck
               clear). Can end again for free.
  noproof(c)   lined or head proof of curve c lost (node restart). Can return.
  stall(t)     train t does not move although commanded.
  lost_halt(t) the Pi's train stop reaches the loco but HALT_c is lost.
  fullstop     operator full stop (202).
Free events: stop_train (a Pi train stop), cancel, R3 self-cancel, timer T_end
  (only when no driver is moving a train on that curve key).

NOT in the model (argued by hand in multi-train-attack1.md): lengths, beams
inside a block, speeds and times, the limit latches V1..V3 as separate per
curve latches (the honest Pi's limit is folded into "stop when wholly in the
destination"), hand driving and request latches, the recovery crawl,
registration and arming sequences, locate moves, CV19, tags, a Pi or command
station restart (both end in a full stop and zeroed flags), power-off
blindness of detectors, a train that parts, runs on or is moved by hand.
"""
import sys, time
from collections import deque

STANDS = (3, 4, 5, 6)
CURVES = (1, 2)
ALL_LEGS = {1: (3, 2, 5), 2: (3, 2, 6), 3: (4, 2, 5), 4: (4, 2, 6),
            5: (5, 1, 3), 6: (5, 1, 4), 7: (6, 1, 3), 8: (6, 1, 4),
            9: (3, 1, 5), 10: (3, 1, 6), 11: (4, 1, 5), 12: (4, 1, 6),
            13: (5, 2, 3), 14: (5, 2, 4), 15: (6, 2, 3), 16: (6, 2, 4)}
LEG_SENSE = {L: ('CW' if L <= 8 else 'CCW') for L in ALL_LEGS}
PIDX = {(1, 'N'): 0, (1, 'S'): 1, (2, 'N'): 2, (2, 'S'): 3}


def side(s):
    return 'N' if s in (3, 4) else 'S'


def curve_from(s, sense):
    if sense == 'CW':
        return 2 if side(s) == 'N' else 1
    return 1 if side(s) == 'N' else 2


def exit_side(c, sense):
    if sense == 'CW':
        return 'S' if c == 2 else 'N'
    return 'N' if c == 2 else 'S'


def onward(L, legs):
    s2 = legs[L][2]
    return [k for k in legs if legs[k][0] == s2 and LEG_SENSE[k] == LEG_SENSE[L]]


DRV = lambda c: 7 + c
CLAIM = lambda L: 30 + L
TMR = lambda c: 50 + c


class Cfg:
    def __init__(self, **kw):
        self.mode = 'H'
        self.senses = ('CW', 'CW')
        self.start = (3, 6)
        self.budget = 1
        self.stops = 1
        self.maxroutes = 2
        self.maxstates = 400000
        self.faults = ('stale', 'stuckset', 'noproof', 'stall', 'lost_halt', 'fullstop')
        self.fix_occ = False      # A release and B->C use a positive "occupied" latch
        self.fix_timer = False    # timer ends with its driver; retry clears END
        self.fix_claim = False    # driver tests READY again after taking CLAIM
        self.fix_resume = False   # resume also needs DRVON_c (a driver once took this leg)
        self.rr = True            # strict round robin: a cancel still holds CLAIM when a driver
        #                           that saw READY reaches its CLAIM test (shown in part 2)
        self.__dict__.update(kw)
        s = set(self.senses)
        self.legs = {L: v for L, v in ALL_LEGS.items() if LEG_SENSE[L] in s}


class St:
    __slots__ = ('res', 'lat', 'routes', 'drivers', 'timers', 'trains', 'points', 'flt', 'budget', 'stops')

    def clone(self):
        n = St()
        n.res = set(self.res); n.lat = set(self.lat); n.routes = dict(self.routes)
        n.drivers = list(self.drivers); n.timers = set(self.timers)
        n.trains = list(self.trains); n.points = list(self.points)
        n.flt = set(self.flt); n.budget = self.budget; n.stops = self.stops
        return n

    def key(self):
        return (frozenset(self.res), frozenset(self.lat), tuple(sorted(self.routes.items())),
                tuple(sorted(self.drivers)), frozenset(self.timers), tuple(self.trains),
                tuple(self.points), frozenset(self.flt), self.budget, self.stops)


def initial(cfg):
    s = St()
    s.res = set(cfg.start); s.lat = {'ARMED'} | {('HELD', b) for b in cfg.start}
    s.routes = {}; s.drivers = []; s.timers = set()
    # train: (pos, speed, stopped, stalled)
    s.trains = [((b,), 0, False, False) for b in cfg.start]
    s.points = [3, 5, 3, 5]
    s.flt = set(); s.budget = cfg.budget; s.stops = cfg.stops
    return s


def occupied(s, b):
    return any(b in tr[0] for tr in s.trains)


def EMPTY(s, b):
    if ('stale', b) in s.flt:
        return False
    if ('stuckset', b) in s.flt:
        # detector blind or a lost UNLATCH; the beams at the block ends still see a train across a gap
        return not any(b in tr[0] and len(tr[0]) == 2 for tr in s.trains)
    return not occupied(s, b)


def OCC(s, b, cfg):
    """What the release tests read as 'occupied'. Draft: NOT EMPTY. Fix: a positive latch."""
    if cfg.fix_occ:
        return occupied(s, b) and ('stale', b) not in s.flt and ('stuckset', b) not in s.flt
    return not EMPTY(s, b)


def fullstop(s):
    s.lat.add('S202'); s.lat.discard('ARMED')
    s.trains = [(p, 0, st, sl) for (p, sp, st, sl) in s.trains]


# ---------------------------------------------------------------- route task
def route_step(s, L, cfg):
    legs = cfg.legs
    s1, c, s2 = legs[L]; o = 3 - c
    pc = s.routes[L]; lat = s.lat; res = s.res; viol = []
    stopcond = 'S202' in lat or ('noproof', c) in s.flt

    def retry_ok():
        # a driver round is far shorter than a person's retry: the driver has seen HALT first
        if ('RETRY', c) in lat and not any(legs[d[1]][1] in (c, o) and d[2] in ('b', 'b2') for d in s.drivers):
            lat.discard(('RETRY', c))
            if 'S202' not in lat and ('noproof', c) not in s.flt:
                lat.discard(('HALT', c)); lat.add(('READY', L))
                if cfg.fix_timer:
                    lat.discard(('END', c))
                return True
            return None
        return False

    if pc == 0:
        if 'S202' in lat or 'ARMED' not in lat or ('HELD', s1) not in lat:
            del s.routes[L]
        else:
            s.routes[L] = 1
    elif pc == 1:
        if c in res:
            del s.routes[L]
        else:
            res.add(c); s.routes[L] = 2
    elif pc == 2:
        if s2 in res:
            res.discard(c); del s.routes[L]
        else:
            res.add(s2); s.routes[L] = 3
    elif pc == 3:
        lat.add(('HELD', c)); lat.add(('HELD', s2)); s.routes[L] = 4
    elif pc == 4:                                   # R1 gate and throws, R2 heads
        if not EMPTY(s, c) or not EMPTY(s, s2) or stopcond:
            s.routes[L] = 10
        else:
            want = {PIDX[(c, side(s1))]: s1, PIDX[(c, side(s2))]: s2}
            for i, v in want.items():
                if s.points[i] != v:
                    for t, tr in enumerate(s.trains):
                        if c in tr[0]:
                            viol.append('THROW_UNDER_TRAIN')
                        elif tr[1] > 0 and len(tr[0]) == 1 and tr[0][0] in STANDS \
                                and curve_from(tr[0][0], cfg.senses[t]) == c:
                            viol.append('THROW_IN_FRONT_OF_MOVING_TRAIN')
                    s.points[i] = v
            s.routes[L] = 5
    elif pc == 5:                                   # R3 entry
        lat.discard(('HALT', c)); lat.discard(('END', c)); lat.add(('READY', L)); s.routes[L] = 6
    elif pc == 6:                                   # R3 loop
        if stopcond:
            s.routes[L] = 10
        elif ('DRVON', c) in lat:
            s.routes[L] = 20
        else:
            return None
    elif pc == 10:                                  # cancel
        if CLAIM(L) in res:
            s.routes[L] = 20
        else:
            res.add(CLAIM(L)); s.routes[L] = 11
    elif pc == 11:
        lat.discard(('READY', L)); s.routes[L] = 12
    elif pc == 12:
        lat.discard(('HELD', c)); lat.discard(('HELD', s2)); res.discard(c); s.routes[L] = 13
    elif pc == 13:
        res.discard(s2); s.routes[L] = 14
    elif pc == 14:
        res.discard(CLAIM(L)); del s.routes[L]
    elif pc == 20:                                  # A
        if stopcond or ('HALT', c) in lat:
            s.routes[L] = 30
        elif EMPTY(s, s1) and OCC(s, c, cfg):
            s.routes[L] = 21
        else:
            return None
    elif pc == 21:
        lat.discard(('HELD', s1)); res.discard(s1); s.routes[L] = 40
    elif pc == 30:
        lat.add(('HALT', c)); lat.discard(('READY', L)); s.routes[L] = 31
    elif pc == 31:                                  # A' loop
        if EMPTY(s, s1) and OCC(s, c, cfg):
            lat.discard(('HELD', s1)); res.discard(s1); s.routes[L] = 51
        else:
            r = retry_ok()
            if r is True:
                s.routes[L] = 20
            elif r is False:
                return None
    elif pc == 40:                                  # B
        if stopcond or ('HALT', c) in lat:
            s.routes[L] = 50
        elif OCC(s, s2, cfg):
            s.routes[L] = 60
        else:
            return None
    elif pc == 50:
        lat.add(('HALT', c)); lat.discard(('READY', L)); s.routes[L] = 51
    elif pc == 51:                                  # B' loop
        if OCC(s, s2, cfg):
            s.routes[L] = 71
        else:
            r = retry_ok()
            if r is True:
                s.routes[L] = 40
            elif r is False:
                return None
    elif pc == 60:                                  # C
        if ('HALT', c) in lat or ('noproof', c) in s.flt:
            s.routes[L] = 70
        elif EMPTY(s, c):
            s.routes[L] = 61
        else:
            return None
    elif pc == 61:
        for x in (('HALT', c), ('LINK', o), ('DRVON', c), ('READY', L), ('HELD', c)):
            lat.discard(x)
        res.discard(c); s.routes[L] = 62
    elif pc == 62:
        res.discard(CLAIM(L)); del s.routes[L]
    elif pc == 70:
        lat.add(('HALT', c)); lat.discard(('READY', L)); s.routes[L] = 71
    elif pc == 71:                                  # C' loop
        if EMPTY(s, c):
            s.routes[L] = 61
        else:
            r = retry_ok()
            if r is True:
                s.routes[L] = 60
            elif r is False:
                return None
    return viol


# -------------------------------------------------------------------- driver
def driver_step(s, i, cfg):
    legs = cfg.legs
    t, L, pc, prev = s.drivers[i]
    s1, c, s2 = legs[L]; o = 3 - c
    lat = s.lat; res = s.res
    pos, sp, stopped, stalled = s.trains[t]

    def setd(npc, nL=L, nprev=prev):
        s.drivers[i] = (t, nL, npc, nprev)

    def end():
        del s.drivers[i]

    def kill_timer():
        if cfg.fix_timer and c in s.timers:
            s.timers.discard(c); res.discard(TMR(c))

    if pc == 'd1':
        if 'S202' in lat or 'ARMED' not in lat or ('READY', L) not in lat:
            end()
        else:
            setd('d2')
    elif pc == 'd2':
        if DRV(c) in res: end()
        else: res.add(DRV(c)); setd('d3')
    elif pc == 'd3':
        if TMR(c) in res: res.discard(DRV(c)); end()
        else: res.add(TMR(c)); setd('d4')
    elif pc == 'd4':
        if CLAIM(L) in res or ((cfg.fix_claim or cfg.rr) and ('READY', L) not in lat):
            res.discard(TMR(c)); res.discard(DRV(c)); end()
        else:
            res.add(CLAIM(L)); setd('d5')
    elif pc == 'd5':
        if cfg.fix_claim and ('READY', L) not in lat:
            res.discard(TMR(c)); res.discard(DRV(c)); res.discard(CLAIM(L)); end()
        else:
            lat.add(('DRVON', c)); s.timers.add(c); setd('b')
    elif pc == 'r1':
        if 'S202' in lat or 'ARMED' not in lat or ('READY', L) not in lat or ('HALT', c) in lat \
                or (cfg.fix_resume and ('DRVON', c) not in lat):
            end()
        else:
            setd('r2')
    elif pc == 'r2':
        if CLAIM(L) in res: setd('r3')
        else: end()                                  # IFRESERVE ok, FREE, refuse
    elif pc == 'r3':
        if DRV(c) in res: end()
        else: res.add(DRV(c)); setd('r4')
    elif pc == 'r4':
        if TMR(c) in res: res.discard(DRV(c)); end()
        else:
            res.add(TMR(c)); s.timers.add(c); setd('b')
            s.trains[t] = (pos, sp, False, stalled)      # the person's resume has taken effect
    elif pc == 'b':
        if ('HALT', c) in lat or (('LINK', c) in lat and ('HALT', o) in lat) or 'S202' in lat or ('END', c) in lat:
            s.trains[t] = (pos, 0, True, stalled); lat.add(('HALT', c)); kill_timer(); setd('hw')
        elif pos == (s2,):
            s.trains[t] = (pos, 0, stopped, stalled); kill_timer(); setd('aw')
        else:
            for L2 in onward(L, legs):
                if ('THRU', L2) in lat and ('READY', L2) in lat:
                    setd('t2:%d' % L2)
                    return []
            if sp == 1:
                return None
            s.trains[t] = (pos, 1, stopped, stalled)
    elif pc == 'b2':
        if pos != (s2,):
            s.trains[t] = (pos, 1, stopped, stalled)
        setd('b')
    elif pc.startswith('t'):
        L2 = int(pc[3:]); k = pc[1]
        if k == '2':
            if DRV(o) in res: setd('b2')
            else: res.add(DRV(o)); setd('t3:%d' % L2)
        elif k == '3':
            if TMR(o) in res: res.discard(DRV(o)); setd('b2')
            else: res.add(TMR(o)); setd('t4:%d' % L2)
        elif k == '4':
            if CLAIM(L2) in res or ((cfg.fix_claim or cfg.rr) and ('READY', L2) not in lat):
                res.discard(TMR(o)); res.discard(DRV(o)); setd('b2')
            else:
                res.add(CLAIM(L2)); setd('t5:%d' % L2)
        elif k == '5':
            if cfg.fix_claim and ('READY', L2) not in lat:
                res.discard(TMR(o)); res.discard(DRV(o)); res.discard(CLAIM(L2)); setd('b2')
            else:
                lat.add(('LINK', o)); lat.add(('DRVON', o)); s.timers.add(o); res.discard(DRV(c))
                if cfg.mode == 'H':
                    lat.discard(('THRU', L2))
                setd('b', L2, L)
    elif pc in ('hw', 'aw'):
        res.discard(DRV(c)); end()
    return []


def busy(s, t):
    """driver of t is inside a few-opcode section: no train movement meanwhile"""
    return any(d[0] == t and (d[2][0] in 'tdr' or d[2] == 'b2') for d in s.drivers)


def move(s, t, cfg):
    pos, sp, stopped, stalled = s.trains[t]
    sense = cfg.senses[t]; viol = []
    if len(pos) == 1:
        b = pos[0]
        if b in STANDS:
            c = curve_from(b, sense)
            if s.points[PIDX[(c, side(b))]] != b:
                viol.append('RUN_THROUGH_POINTS_SET_AGAINST')
            n = c
        else:
            n = s.points[PIDX[(b, exit_side(b, sense))]]
        npos = (n, b)
    else:
        npos = (pos[0],)
        # the honest Pi clears the limit when the train is wholly in its destination
        for d in s.drivers:
            if d[0] == t and d[2] == 'b' and cfg.legs[d[1]][2] == npos[0]:
                sp = 0
    s.trains[t] = (npos, sp, stopped, stalled)
    return viol


# ------------------------------------------------------------------ checking
def check(s, label, cfg):
    v = []
    legs = cfg.legs
    occ = {}
    for t, tr in enumerate(s.trains):
        for b in tr[0]:
            if b in occ:
                v.append('COLLISION_TWO_TRAINS_IN_ONE_BLOCK')
            occ[b] = t
        if tr[1] > 0 and tr[2]:
            v.append('MOTION_AFTER_TRAIN_STOP_WITHOUT_A_PERSON')
    live = 'S202' not in s.lat
    if live:
        for b, t in occ.items():
            if b not in s.res:
                if label.startswith('route'):
                    v.append('RESERVATION_FREED_UNDER_TRAIN')
                elif label.startswith('move'):
                    v.append('TRAIN_ENTERED_UNRESERVED_BLOCK')
                else:
                    v.append('TRAIN_IN_UNRESERVED_BLOCK')
        for (t, L, pc, prev) in s.drivers:
            if pc in ('b', 'b2') or pc[0] == 't':
                s1, c, s2 = legs[L]
                path = ([legs[prev][0], legs[prev][1]] if prev else []) + [s1, c, s2]
                tail = s.trains[t][0][-1]
                if tail not in path:
                    v.append('DRIVER_ALIVE_FOR_A_TRAIN_NOT_ON_ITS_LEG')
                    continue
                # a lap can name one block twice (origin = final stand): flag only if every reading fails
                starts = [k for k, b in enumerate(path) if b == tail]
                if all(any(b not in s.res for b in path[k:]) for k in starts):
                    v.append('RESERVATION_FREED_AHEAD_OF_RUNNING_TRAIN')
                if L not in s.routes and not (s.trains[t][0] == (s2,) and s.trains[t][1] == 0):
                    v.append('DRIVER_ALIVE_WITH_NO_ROUTE_TASK')
    if not s.routes and not s.drivers and not s.timers:
        held = {b for b in s.res if b <= 6}
        if held - set(occ):
            v.append('LEAK_BLOCK_RESERVED_WITH_NO_TASK_AND_NO_TRAIN')
        if any(r > 6 for r in s.res):
            v.append('LEAK_DRV_TMR_OR_CLAIM_HELD_WITH_NO_TASK')
        if any(isinstance(x, tuple) and x[0] in ('DRVON', 'LINK', 'READY') for x in s.lat):
            v.append('STALE_LATCH_DRVON_LINK_OR_READY_WITH_NO_TASK')
    return v


def guard(s):
    """block guard 901: full stop on an unheld block that is not EMPTY. Returns note or None."""
    if 'ARMED' in s.lat and 'S202' not in s.lat:
        for b in (1, 2, 3, 4, 5, 6):
            if not EMPTY(s, b) and ('HELD', b) not in s.lat:
                fullstop(s)
                return b
    return None


# ---------------------------------------------------------------- successors
def successors(s, cfg):
    out = []
    legs = cfg.legs; H = cfg.mode == 'H'; lat = s.lat
    live = 'S202' not in lat

    def emit(label, n, viol):
        out.append((label, n, viol or []))

    for L in list(s.routes):
        n = s.clone(); r = route_step(n, L, cfg)
        if r is not None:
            emit('route L%02d pc%d' % (L, s.routes[L]), n, r)
    for i, d in enumerate(s.drivers):
        n = s.clone(); r = driver_step(n, i, cfg)
        if r is not None:
            emit('driver train%d L%02d %s' % (d[0], d[1], d[2]), n, r)
    for c in s.timers:
        if ('DRVON', c) not in lat:
            n = s.clone(); n.timers.discard(c); n.res.discard(TMR(c)); emit('timer%d ends (DRVON clear)' % c, n, [])
        elif not any(legs[d[1]][1] == c and (d[2] in ('b', 'b2') or d[2][0] == 't') and not s.trains[d[0]][3] for d in s.drivers):
            n = s.clone(); n.timers.discard(c); n.res.discard(TMR(c)); n.lat.add(('END', c))
            emit('timer%d T_end: END_%d set' % (c, c), n, [])
    for t, tr in enumerate(s.trains):
        if tr[1] > 0 and not tr[3] and live and not busy(s, t):
            n = s.clone(); r = move(n, t, cfg); emit('move train%d %s' % (t, tr[0]), n, r)
    if not live:
        return out
    # --- dispatcher and people
    for L in legs:
        if L not in s.routes and len(s.routes) < cfg.maxroutes and 'ARMED' in lat and ('HELD', legs[L][0]) in lat:
            n = s.clone(); n.routes[L] = 0; emit('START route L%02d' % L, n, [])
    for L, pc in s.routes.items():
        if pc == 6:
            n = s.clone(); n.routes[L] = 10; emit('R3 self-cancel or CANCEL L%02d' % L, n, [])
    for t, tr in enumerate(s.trains):
        nd = sum(1 for d in s.drivers if d[0] == t)
        for L in legs:
            if ('READY', L) not in lat:
                continue
            s1, c, s2 = legs[L]
            if H:
                ok = nd == 0 and tr[0] == (s1,) and LEG_SENSE[L] == cfg.senses[t] and not tr[2] and CLAIM(L) not in s.res
            else:
                ok = nd < 2 and not any(d[0] == t and d[1] == L for d in s.drivers)
            if ok:
                n = s.clone(); n.drivers.append((t, L, 'd1', 0)); emit('START driver train%d L%02d' % (t, L), n, [])
            # resume
            if H:
                okr = nd == 0 and tr[2] and CLAIM(L) in s.res and tr[0][-1] in (s1, c, s2) and L in s.routes and ('DRVON', c) in lat
            else:
                okr = nd == 0
            if okr:
                n = s.clone(); n.drivers.append((t, L, 'r1', 0))
                emit('RESUME (person) train%d L%02d' % (t, L), n, [])
    for L2 in legs:
        if ('THRU', L2) in lat:
            continue
        if H:
            ok = ('READY', L2) in lat and CLAIM(L2) not in s.res and any(
                d[2] == 'b' and L2 in onward(d[1], legs) and s.trains[d[0]][0] != (legs[d[1]][2],) for d in s.drivers)
        else:
            ok = L2 in s.routes
        if ok:
            n = s.clone(); n.lat.add(('THRU', L2)); emit('Pi sets THRU_L%02d' % L2, n, [])
    for c in CURVES:
        if ('RETRY', c) not in lat:
            if H:
                ok = any(legs[L][1] == c and pc in (31, 51, 71) for L, pc in s.routes.items())
            else:
                ok = any(legs[L][1] == c for L in s.routes)
            if ok:
                n = s.clone(); n.lat.add(('RETRY', c)); emit('RETRY_%d (person)' % c, n, [])
    if s.stops > 0:
        for (t, L, pc, prev) in s.drivers:
            if pc == 'b' and not s.trains[t][2]:
                c = legs[L][1]
                n = s.clone(); n.stops -= 1; n.lat.add(('HALT', c))
                p, sp, st, sl = n.trains[t]; n.trains[t] = (p, 0, True, sl)
                emit('Pi TRAIN STOP train%d (HALT_%d and e-stop)' % (t, c), n, [])
    # --- faults ending (free)
    for f in s.flt:
        if f[0] in ('stale', 'stuckset', 'noproof'):
            n = s.clone(); n.flt.discard(f); emit('fault ends: %s %d' % f, n, [])
    for t, tr in enumerate(s.trains):
        if tr[3]:
            n = s.clone(); n.trains[t] = (tr[0], tr[1], tr[2], False); emit('stall ends train%d' % t, n, [])
    # --- new faults
    if s.budget > 0 and (s.routes or s.drivers):
        F = cfg.faults
        for b in (1, 2, 3, 4, 5, 6):
            if 'stale' in F and ('stale', b) not in s.flt:
                n = s.clone(); n.budget -= 1; n.flt.add(('stale', b)); emit('FAULT stale: EMPTY_B%d reads clear' % b, n, [])
            if 'stuckset' in F and ('stuckset', b) not in s.flt:
                n = s.clone(); n.budget -= 1; n.flt.add(('stuckset', b)); emit('FAULT stuckset: EMPTY_B%d reads set' % b, n, [])
        for c in CURVES:
            if 'noproof' in F and ('noproof', c) not in s.flt:
                n = s.clone(); n.budget -= 1; n.flt.add(('noproof', c)); emit('FAULT lined or head proof lost on curve %d' % c, n, [])
        for t, tr in enumerate(s.trains):
            if 'stall' in F and not tr[3] and tr[1] > 0:
                n = s.clone(); n.budget -= 1; n.trains[t] = (tr[0], tr[1], tr[2], True); emit('FAULT train%d stalls' % t, n, [])
            if 'lost_halt' in F and tr[1] > 0 and not tr[2] and any(d[0] == t and d[2] == 'b' for d in s.drivers):
                n = s.clone(); n.budget -= 1; n.trains[t] = (tr[0], 0, True, tr[3])
                emit('FAULT Pi train stop of train%d: e-stop arrives, HALT latch lost' % t, n, [])
        if 'fullstop' in F:
            n = s.clone(); n.budget -= 1; fullstop(n); emit('FULL STOP (operator)', n, [])
    return out


def n_moving(s, t):
    tr = s.trains[t]
    return tr[1] > 0 and not tr[3]


def explore(cfg, name):
    t0 = time.time()
    s0 = initial(cfg); k0 = s0.key()
    k0 = hash(k0); seen = {k0: None}; q = deque([(s0, k0)])
    found = {}; guards = {'blind': 0, 'occupied': 0}; halted = []
    truncated = False
    while q:
        s, k = q.popleft()
        for label, n, viol in successors(s, cfg):
            g = guard(n)
            v = list(viol) + check(n, label, cfg)
            if g is not None:
                guards['occupied' if occupied(n, g) else 'blind'] += 1
            nk = hash(n.key())
            if v:
                for x in set(v):
                    x = x + '  [fault in force: %s]' % (','.join(sorted(set(f[0] for f in n.flt))) or (
                        'none, or ended' if n.budget < cfg.budget else 'none'))
                    if x not in found:
                        found[x] = (k, label, n)
                continue
            if nk not in seen:
                if len(seen) >= cfg.maxstates:
                    truncated = True
                    continue
                seen[nk] = (k, label)
                q.append((n, nk))
                if any(tr[2] for tr in n.trains) and not n.drivers and 'S202' not in n.lat and len(halted) < 400:
                    halted.append(n)
    print('=' * 78)
    print('RUN %s: mode %s, senses %s, start %s, fault budget %d, train stops %d, routes alive <= %d' % (
        name, cfg.mode, cfg.senses, cfg.start, cfg.budget, cfg.stops, cfg.maxroutes))
    print('     fixes: occ=%s timer=%s claim=%s  round-robin assumption=%s  faults: %s' % (
        cfg.fix_occ, cfg.fix_timer, cfg.fix_claim, cfg.rr, ','.join(cfg.faults)))
    print('     states %d, %s, %.0f s; guard full stops: %d on a blind empty block, %d on an occupied unheld block' % (
        len(seen), 'TRUNCATED at the state limit (not exhaustive)' if truncated else 'search complete',
        time.time() - t0, guards['blind'], guards['occupied']))
    if not found:
        print('     no violation found')
    for x in sorted(found):
        k, label, n = found[x]
        tr = [label]
        while seen[k] is not None:
            k, lab = seen[k]
            tr.append(lab)
        tr.reverse()
        print('  VIOLATION %s  (%d steps)' % (x, len(tr)))
        for i, lab in enumerate(tr):
            print('     %2d. %s' % (i + 1, lab))
        print('       end state: trains %s reserved %s routes %s drivers %s faults %s' % (
            [(t[0], t[1]) for t in n.trains], sorted(n.res), n.routes, n.drivers, sorted(n.flt)))
    return found, halted, seen


def resume_check(cfg, halted, name):
    """From each state with a train stopped by a train stop and its driver ended:
    can any order of retry, resume, task steps and timer events set it moving again?"""
    ok = 0; bad = 0; example = None
    c2 = Cfg(**{k: v for k, v in cfg.__dict__.items() if k != 'legs'})
    c2.budget = 0; c2.stops = 0
    for h in halted:
        h = h.clone(); h.budget = 0; h.stops = 0
        if h.flt:
            continue
        seen = {h.key()}; q = deque([h]); good = False
        while q and not good and len(seen) < 20000:
            s = q.popleft()
            for label, n, viol in successors(s, c2):
                if label.startswith('START route') or label.startswith('START driver') or 'THRU' in label:
                    continue
                guard(n)
                if any(tr[1] > 0 and not tr[2] for tr in n.trains) and any(d[2] == 'b' for d in n.drivers):
                    good = True; break
                k = n.key()
                if k not in seen:
                    seen.add(k); q.append(n)
        if good:
            ok += 1
        else:
            bad += 1
            if example is None:
                example = h
    print('RESUME CHECK %s: %d stopped states tried; resume can set the train moving again from %d; never from %d' % (
        name, ok + bad, ok, bad))
    if example is not None:
        print('     example with no way back: trains %s routes %s timers %s latches %s' % (
            [(t[0], t[1], t[2]) for t in example.trains], example.routes, sorted(example.timers),
            sorted(x for x in example.lat if isinstance(x, tuple) and x[0] in ('HALT', 'END', 'DRVON', 'READY'))))


# ------------------------------------------------- part 2: strict round robin
def claim_race_round_robin():
    """Driver start (401) or through branch (441) against the route's cancel (1361),
    strict round robin, one opcode per task per round, opcode counts of the listing.
    Driver: READY test at its turn k, IFRESERVE(DRV) k+1, IFRESERVE(TMR) k+2, IFRESERVE(CLAIM) k+3.
    Cancel: IFRESERVE(CLAIM) j, UNLATCH(READY) j+1, 2 ASPECT, 2 UNLATCH(HELD), FREE(c) j+6, FREE(s2) j+7, FREE(CLAIM) j+8.
    'gap' = opcodes between UNLATCH(READY) and FREE(CLAIM) in the cancel; the listing has 7."""
    print('=' * 78)
    print('PART 2: the READY-then-CLAIM race under strict round robin')
    for gap in (7, 5, 3, 2, 1):
        bad = 0
        for order in ('driver first in the ring', 'route first in the ring'):
            for off in range(-12, 13):                    # driver READY test at round k = off, cancel starts j = 0
                k = off
                t_ready_test = k + (0.0 if order.startswith('driver') else 0.5)
                t_claim_try = k + 3 + (0.0 if order.startswith('driver') else 0.5)
                t_cancel_claim = 0 + (0.5 if order.startswith('driver') else 0.0)
                t_unlatch_ready = 1 + (0.5 if order.startswith('driver') else 0.0)
                t_free_claim = 1 + gap + (0.5 if order.startswith('driver') else 0.0)
                if t_claim_try < t_cancel_claim:
                    continue                              # driver claims first: the cancel fails and goes to A. Good
                if t_ready_test > t_unlatch_ready:
                    continue                              # driver sees READY clear: refused. Good
                if t_claim_try > t_free_claim:
                    bad += 1                              # driver takes CLAIM of a route that has just ended
        print('   cancel with %d opcodes from UNLATCH(READY) to FREE(CLAIM): %s' % (
            gap, 'driver can never take a dead route' if bad == 0 else 'DRIVER TAKES A CANCELLED ROUTE in %d phase cases' % bad))
    print('   Any-order interleaving (part 1) always finds this race; strict round robin hides it')
    print('   only while the cancel keeps 3 or more opcodes between those two lines.')


def replay(cfg, name, script):
    """Run one fixed sequence of steps and report what the checks say at the end."""
    s = initial(cfg); allv = []
    print('-' * 78)
    print('SCENARIO %s  (fixes: occ=%s timer=%s claim=%s resume=%s)' % (name, cfg.fix_occ, cfg.fix_timer, cfg.fix_claim, cfg.fix_resume))
    for i, want in enumerate(script):
        nxt = [(lab, n, v) for lab, n, v in successors(s, cfg) if lab.startswith(want)]
        if not nxt:
            print('     %2d. %-58s NOT POSSIBLE here (refused or no change)' % (i + 1, want))
            continue
        lab, n, v = nxt[0]
        g = guard(n)
        v = list(v) + check(n, lab, cfg)
        print('     %2d. %-58s %s%s' % (i + 1, lab, ' '.join(sorted(set(v))), (' | block guard: FULL STOP on B%d' % g) if g else ''))
        allv += v
        s = n
    print('     end: trains %s reserved blocks %s held %s routes %s drivers %s' % (
        [(t[0], t[1]) for t in s.trains], sorted(b for b in s.res if b <= 6),
        sorted(x[1] for x in s.lat if isinstance(x, tuple) and x[0] == 'HELD'), s.routes, s.drivers))
    print('     RESULT: %s' % (', '.join(sorted(set(allv))) or 'no violation'))


THROUGH = (['START route L01'] + ['route L01 pc%d' % i for i in range(6)] +
           ['START driver train0 L01'] + ['driver train0 L01 d%d' % i for i in range(1, 6)] +
           ['route L01 pc6', 'driver train0 L01 b', 'START route L06'] + ['route L06 pc%d' % i for i in range(6)] +
           ['Pi sets THRU_L06', 'driver train0 L01 b'] + ['driver train0 L01 t%d' % i for i in range(2, 6)] +
           ['route L06 pc6', 'move train0'])
SC1 = THROUGH + ['FAULT stale: EMPTY_B1', 'route L06 pc20', 'route L06 pc21', 'fault ends: stale 1',
                 'move train0', 'route L01 pc20', 'route L01 pc21', 'move train0']
SC1B = THROUGH + ['FAULT lined or head proof lost on curve 1', 'route L06 pc20', 'route L06 pc30', 'FAULT stale: EMPTY_B1',
                  'route L06 pc31', 'driver train0 L06 b']
SC2 = (['START route L01'] + ['route L01 pc%d' % i for i in range(6)] +
       ['R3 self-cancel or CANCEL L01', 'route L01 pc10', 'RESUME (person) train0 L01', 'driver train0 L01 r1',
        'route L01 pc11', 'driver train0 L01 r2', 'route L01 pc12', 'driver train0 L01 r3', 'route L01 pc13',
        'driver train0 L01 r4', 'route L01 pc14', 'driver train0 L01 b', 'move train0'])
SC3 = (['START route L01'] + ['route L01 pc%d' % i for i in range(6)] +
       ['START driver train0 L01'] + ['driver train0 L01 d%d' % i for i in range(1, 6)] +
       ['route L01 pc6', 'driver train0 L01 b', 'move train0', 'Pi TRAIN STOP train0', 'driver train0 L01 b',
        'driver train0 L01 hw', 'route L01 pc20', 'route L01 pc30', 'RETRY_2', 'route L01 pc31',
        'RESUME (person) train0 L01', 'driver train0 L01 r1', 'driver train0 L01 r2', 'driver train0 L01 r3',
        'driver train0 L01 r4', 'timer2 T_end', 'RESUME (person) train0 L01', 'driver train0 L01 r1',
        'driver train0 L01 r2', 'driver train0 L01 r3', 'driver train0 L01 r4', 'driver train0 L01 b',
        'driver train0 L01 b'])


def scenarios():
    print('=' * 78)
    print('PART 3: fixed scenarios (each step is one opcode, one event or one fault)')
    replay(Cfg(mode='H', budget=1), '1 run-through, then one stale frame from the next curve', SC1)
    replay(Cfg(mode='H', budget=1, fix_occ=True), '1 with the occupied-latch fix', SC1)
    replay(Cfg(mode='H', budget=2), '1b run-through, node of the next curve restarts (proof lost, block stale)', SC1B)
    replay(Cfg(mode='N', budget=0), '2 a resume sent while a ready route cancels itself (strict round-robin order)', SC2)
    replay(Cfg(mode='N', budget=0, fix_resume=True), '2 with resume needing DRVON', SC2)
    replay(Cfg(mode='H', budget=0), '3 train stop, retry, resume at once, then resume after T_end', SC3)
    replay(Cfg(mode='H', budget=0, fix_timer=True), '3 with the timer fix', SC3)


def main():
    quick = '--quick' in sys.argv
    lim = 150000 if quick else 800000
    cfg = Cfg(mode='H', budget=0, stops=0, rr=False, maxstates=60000)
    explore(cfg, '0 draft, tasks in ANY order (no round-robin assumption), no fault')
    # 1. honest broker, two trains one way, one fault
    cfg = Cfg(mode='H', maxstates=lim)
    f, halted, _ = explore(cfg, '1 draft, honest broker, 2 trains CW')
    resume_check(cfg, halted, '1 (draft)')
    # 2. same, no fault at all
    cfg = Cfg(mode='H', budget=0, stops=0, maxstates=lim)
    explore(cfg, '2 draft, honest broker, no fault, no stop')
    # 3. three trains, no fault
    cfg = Cfg(mode='H', budget=0, stops=0, senses=('CW', 'CW', 'CW'), start=(3, 4, 6), maxstates=lim)
    explore(cfg, '3 draft, honest broker, 3 trains CW, no fault')
    # 4. opposite senses, all 16 legs, one fault of the EMPTY kind
    cfg = Cfg(mode='H', senses=('CW', 'CCW'), start=(3, 6), stops=0, faults=('stale', 'stuckset'), maxstates=lim)
    explore(cfg, '4 draft, honest broker, CW and CCW train, 16 legs, EMPTY faults')
    # 5. nonsense dispatcher, no fault
    cfg = Cfg(mode='N', budget=0, stops=1, maxstates=lim)
    explore(cfg, '5 draft, nonsense requests, no fault')
    # 6. with the three fixes, honest broker, one fault
    cfg = Cfg(mode='H', fix_occ=True, fix_timer=True, fix_claim=True, maxstates=lim)
    f, halted, _ = explore(cfg, '6 with fixes (occupied latch, timer, READY after CLAIM), honest broker')
    resume_check(cfg, halted, '6 (fixes)')
    claim_race_round_robin()
    scenarios()


if __name__ == '__main__':
    main()
