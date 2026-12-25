"""Barrier arms at A, B and D: the old timing against the new one, second by second. Paper model, about 10 s to run.
EVERY NUMBER IS AN ESTIMATE; nothing is measured. mm, s, mm/s. Run: python -I arms_timing.py

Train   line speed 154 (30 scale mph), Slow 103 (20 scale mph) at the rail cut. Beer trains start and brake at 10.3 mm/s2
        (2 scale mph per s, as on the map page). Arrival from the cut to the mark: ../backing-design/stop_model.py, unchanged.
        A 1000 mm of dead rail on each side of the lift centre, arm at 450. B and D 1100, arm at 480.
Arms    lowering 10 to 11 s, raising 6 to 7 s until both UP switches are closed (test T3). A second try 8 s after the first order.
Rails   RELEASE: relay test 0.5 s at A, 0.8 s at B and D. From "live" to a signal that shows proceed: 0.5 to 3 s, not verified.
Lift    stop times of the report: A 45 s, or 20 s with the two changes; B and D 45 s, or 26 s.
CLEAR POINT = the last place where a train would have to start braking for a red signal at the rail cut.
OLD     raise 8.5 s before the signal, 2 s wait after both arms are up, raise only when the machine is clear, 3 s warning after HOLD.
NEW     raise 20 s before the clear point, RELEASE 4 s before it, lamps from 3 s before the stop, lowering at HOLD,
        raise 9 s before the earliest moment the machine can be clear.
"""
import importlib.util, os, random
S = importlib.util.spec_from_file_location('stop_model', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'backing-design', 'stop_model.py'))
M = importlib.util.module_from_spec(S); S.loader.exec_module(M)
U, N = random.uniform, 40000
LINE, SLOW, A0 = 154.0, 103.0, 10.27
CUT, ARM = {'A': 1000.0, 'B': 1100.0}, {'A': 450.0, 'B': 480.0}


def clear_dist(v): return v*v/(2*A0) + 0.5*v                       # braking distance and half a second to react


def to_cut(f=1.0):
    """time from the clear point to the cut, for a train that is never stopped: line speed, then braking to Slow at the cut"""
    v, w = LINE*f, SLOW*f; d = clear_dist(LINE); db = (v*v - w*w)/(2*A0)
    return (d - db)/v + (v - w)/A0


def cut_to_mark(rule, f=1.0, place='A'): a, b = M.times(rule, 112.5, CUT[place], ARM[place], f); return a + b


def out(rule, place='A', f=1.0):
    """from the first movement until the last car is off the dead section. rule: how the train leaves"""
    d = CUT[place] + (112.5 if rule == 'pull' else 112.5 + 241); v = SLOW*f; s = v*v/(2*A0)
    return 1.5 + v/A0 + (d - s)/v                                    # 1.5 s: the first millimetres at creep prove the direction


def old_entry_loss():
    """old rule: raise 8.5 s before the signal at Slow, signal at proceed 8 s later. The train sees red at its braking distance and slows"""
    def run(clear):
        x, v, t, dt = 8.5*SLOW, SLOW, 0.0, .01
        while x > 0:
            if t < clear and x <= v*v/(2*A0) + .5*v: v = max(v - A0*dt, 1)
            else: v = min(v + A0*dt, SLOW)
            x -= v*dt; t += dt
        return t
    return run(8.0) - run(0), run(11.0) - run(0)


if __name__ == '__main__':
    random.seed(87)
    print(f'Clear point: {clear_dist(LINE):.0f} mm before the cut at line speed, {clear_dist(SLOW):.0f} mm at Slow. From there to the cut {to_cut():.1f} s')
    print('\n1. ARRIVAL AT A, seconds from the order to raise (new rule), at table speed')
    for r in ('pull', 'push'):
        c = 20.0; k = c + to_cut(); m = k + cut_to_mark(r)
        print(f'  {r}ed: arms up 6 to 7 (after a second try 14 to 15), RELEASE 16, live 16.5, clear point {c:.0f}, cut {k:.1f}, car in place {m:.1f}, HOLD {m+.3:.1f}, arms down {m+10.3:.1f} to {m+11.3:.1f}')
    print('\n2. TRACK LIVE AT A PER ARRIVAL (new timer 47 s, runs out between 44.5 and 49.5), and arm away from "down" (old timer, 52 at the earliest)')
    for r in ('pull', 'push'):
        for f in (1, .9, .85, .8, .7):
            live = 3.5 + to_cut() + cut_to_mark(r, f) + .3
            print(f'  {r}ed, {f:.0%} speed in the section: live {live:.1f} s; the same visit on the old timer {live + 16.5 + 11:.1f} s with the raise 20 s ahead, {live + 8.0 - 3.5 + 11:.1f} s with a raise at the last moment')
        low = next(f/100 for f in range(50, 131) if 3.5 + to_cut() + cut_to_mark(r, f/100) + .3 <= 44.5)
        print(f'  slowest train that stays under 44.5 s: {low:.0%} of the table speed')
        L = sorted(3.5 + to_cut() + cut_to_mark(r, U(.9, 1.1)) + U(.1, .4) + U(-.5, 1.0) for _ in range(N))
        print(f'  speed +-10 %, {N} arrivals: middle {L[N//2]:.1f}, 99 % under {L[int(.99*N)]:.1f}, worst {L[-1]:.1f}')
    print('\n3. LEAVING A: track live until the section is empty for 3 s and HOLD')
    for r in ('pull', 'push'): print(f'  {r}ed: {out(r):.1f} s to clear the section, live {out(r) + 3.8:.1f} s; at 70 % speed {out(r, f=.7) + 3.8:.1f} s')
    print('\n4. AT THE MACHINE: seconds the arms add to the stop, 40,000 stops each')
    print('  new rule: raise order 9 s before the machine is clear; a machine that is early by up to 1.5 s is in the draw. Old rule: raise after "clear", 2 s wait')
    for name, T in (('A 45 s', 45), ('A 20 s', 20), ('B, D 45 s', 45), ('B, D 26 s', 26)):
        n, o, down = [], [], []
        for _ in range(N):
            end = T - U(0, 1.5); d = .5 + U(10, 11); up = max(end - 9 if name[0] == 'B' else max(T - 1.5 - 9, 0), 0)
            start = max(up, d) if name[0] == 'A' else up                      # A: the arm first reaches "down", which resets the timer. B, D: it may turn round
            part = 1.0 if start >= d else max((start - .5)/(d - .5), 0)
            ready = start + U(6, 7)*part; n.append(max(ready - end, 0)); down.append(max(start - d, 0))
            o.append((max(end, .5 + 3 + U(10, 11)) - end) + U(6, 7) + 2)
        n.sort(); o.sort()
        print(f'  {name:<10} old: middle {o[N//2]:.1f}, worst {o[-1]:.1f} | new: middle {n[N//2]:.2f}, 99 % under {n[int(.99*N)]:.2f}, worst {n[-1]:.2f}, stops with any wait {sum(x > 0 for x in n)/N:.1%} | arms fully down for {sorted(down)[N//2]:.1f} s')
    print('\n5. OLD ARRIVAL AT A: loss because the train sees a red signal: %.1f s if the signal clears at 8 s, %.1f s if it clears at 11 s' % old_entry_loss())
    print('\n6. SECOND TRAIN AT A, seconds from "last car off the section" until the signal can clear again')
    w = [3 + .3 + .8 + U(.5, 3) for _ in range(N)]; a = [3 + .3 + U(10, 11) + .2 + U(6, 7) + .5 + U(.5, 3) for _ in range(N)]
    print(f'  without arms {min(w):.1f} to {max(w):.1f}; with arms {min(a):.1f} to {max(a):.1f}; difference about {sum(a)/N - sum(w)/N:.0f} s')
    print('\n7. SLOW ARRIVAL (not caused by the arms): from the clear point to the mark, against one smooth braking curve as on the map page')
    for place in 'AB':
        for r in ('pull', 'push'):
            d = clear_dist(LINE) + CUT[place] - (112.5 + 241 if r == 'pull' else 112.5); smooth = (d - LINE**2/(2*A0))/LINE + LINE/A0
            print(f'  {place} {r}ed: {to_cut() + cut_to_mark(r, 1, place):.1f} s against {smooth:.1f} s: {to_cut() + cut_to_mark(r, 1, place) - smooth:.0f} s longer')
