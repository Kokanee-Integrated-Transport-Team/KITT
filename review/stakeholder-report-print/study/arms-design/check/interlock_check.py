"""interlock_check.py: independent check of the wired interlock at A and B (barrier-arms-design.md section 5, lift design 4.1).
The program is replaced by RANDOM orders at random moments: late, early, wrong, or dead. Only the wires protect.
Then the same with one hardware fault at a time. Run: python -I interlock_check.py   (about 60 s). Model only; nothing is measured."""
import random, collections, time
DT = .05
FAULTS = ['none','S1 stuck closed','S2 stuck closed','K-H welded','K-R1 welded','K-R2 welded','UP1 stuck closed','UP2 stuck closed','DOWN1 stuck closed','timer dead','program dead (all outputs off)']
def run(fault, A, seed, T=400):
    r = random.Random(seed); u = [0., 0.] if A else [1., 1.]; go = [0, 0]; m = 0.; md = 0          # u: arm 0 down .. 1 up; m: machine 0 clear .. 1 in the path
    KH = perm = 0; kr = [0, 0]; tm = 0.; latched = 0; bad = collections.Counter(); liveT = 0.; since = 0.; t = 0.; mx = 0.; ran = live_n = 0
    dead_from = r.uniform(20, 300) if fault.startswith('program dead') else 1e9
    while t < T:
        t += DT
        if t >= dead_from: KH = perm = 0; go = [0, 0]
        elif r.random() < DT/4:                                                                    # any order, at any moment, no check by the program
            x = r.random()
            if x < .3: KH = r.random() < .6
            elif x < .65: go = [r.choice((-1, 0, 1, 1)) for _ in 'ab'] if r.random() < .3 else [r.choice((-1, 1, 1))]*2
            else: perm = r.random() < .7; md = r.choice((-1, 1))
        s1 = m < .02 or fault == 'S1 stuck closed'; s2 = m < .02 or fault == 'S2 stuck closed'
        up = [u[0] >= 75/85 or fault == 'UP1 stuck closed', u[1] >= 75/85 or fault == 'UP2 stuck closed']
        dn = [u[0] < 3/85 or fault == 'DOWN1 stuck closed', u[1] < 3/85]
        kh = KH or fault == 'K-H welded'; tr = not (A and latched)
        l1, l2 = s1 and up[0] and tr and kh, s2 and up[1] and tr and kh
        kr = [l1 or fault == 'K-R1 welded', l2 or fault == 'K-R2 welded']
        live = kr[0] and kr[1]; rest = not kr[0] and not kr[1]
        if A:
            if l1 or l2:
                if fault != 'timer dead': tm += DT
            elif all(dn) and not latched: tm = 0
            if tm >= 49.5: latched = 1
            if latched and all(dn) and r.random() < DT/20: latched = 0; tm = 0                    # a person: RESET with both arms down
        servo = rest                                                                               # K-ARM in series, K-R1 rest, K-R2 rest
        for i in 0, 1:
            if go[i] and servo:
                n = max(0, min(1, u[i] + go[i]*DT/(6 if go[i] > 0 else 10)))
                u[i] = n
        if perm and rest: m0 = m; m = max(0, min(1, m + md*DT/6)); ran += m != m0
        elif not A: m = max(0, m - DT/1)                                                           # unloader: the spring opens the plates
        if live:
            live_n += 1; since += DT; mx = max(mx, since)
            if m >= .02: bad['machine in the path, track live'] += 1
            if min(u) < 75/85 - 1e-9: bad['an arm below 75 degrees, track live'] += 1
        else: since = 0
    return bad, mx, ran, live_n
if __name__ == '__main__':
    t0 = time.time(); N = 60
    for A in (1, 0):
        print('\n' + ('A, with the 47 s timer (49.5 s at most)' if A else 'B, without a timer'), f'| {N} runs of 400 s per line, random orders about every 4 s')
        for f in FAULTS:
            c = collections.Counter(); mx = ran = lv = 0
            for s in range(N): b, m, r_, l = run(f, A, s*7 + 1); c += b; mx = max(mx, m); ran += r_*DT; lv += l*DT
            print(f'  {f:<32} track live {lv:6.0f} s, machine moving {ran:6.0f} s, longest live {mx:5.1f} s | ' + (', '.join(f'{k}: {v*DT:.0f} s' for k, v in c.items()) or 'no violation'))
    print('%.0f s' % (time.time() - t0))
