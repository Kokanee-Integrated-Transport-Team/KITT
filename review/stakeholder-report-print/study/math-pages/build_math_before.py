"""build_math.py: writes math.html and prints kitt-math.pdf (two landscape US letter pages) with Edge, like ../report/draft/build_draft.py"""
import io, os, re, subprocess, sys, tempfile, time, shutil
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D)
from tex import m
N = [0]; NUM = {}
def v(t):
    # symbols inside the text get the letters of the equations: Greek letters, letters with an index, and `x`
    t = re.sub(r'`([^`]+)`', r'<i class="v">\1</i>', t)
    return re.sub(r'(?<![\w>;&])([A-Za-zα-ωΑ-Ωϱξ𝟙]{1,2})<sub>(.*?)</sub>|(?<![\w">])([α-ωϱΛξΣ]|Δt|ΔH)(?![\w<])', lambda m: f'<i class="v">{m[1]}<sub>{m[2]}</sub></i>' if m[1] else f'<i class="v">{m[3]}</i>', t)
def q(key, tex, text, cls=''):
    N[0] += 1; NUM[key] = N[0]; t = tex if isinstance(tex, list) else [tex]
    return f'<div class="q {cls}"><div class="f">' + ''.join(m(x, True) for x in t) + f'</div><p>{v(text)}</p><b class="n">({N[0]})</b></div>'
h = lambda n, t, s='': f'<h2><i>{n}</i>{t}' + (f'<small>{v(s)}</small>' if s else '') + '</h2>'
p = lambda t: f'<p class="t">{v(t)}</p>'
FIG = io.open(os.path.join(D, 'fig.svg'), encoding='utf-8').read()

A1 = h(1, 'Track and State') + p('A section `s` is a stretch of track. Its elements `r` are its block (track for one train at a time) and the turnouts (track switches) at its ends. A stopping section is one in which a train may stand.') + ''.join([
 q('head', r'H_i = \sum_{s \text{ behind}} l_s + h_i', 'head of train `i`, from the start of the section under its tail: lengths l<sub>s</sub> of the sections behind the head, plus h<sub>i</sub> in its own section'),
 q('body', r'O_i = \{ r : r \cap [H_i - L_i - 0.06 \text{ m}, H_i] \ne \empty \}', 'elements under a train of length L<sub>i</sub>: occupied'),
]) + h(2, 'Motion in One Time Step', 'Δt = 0.34 s') + ''.join([
 q('v', r"v_i' = \min\( v_i + a_i Δt, V_i, \sqrt{2 b_i Y_i}\)", 'accelerate, but keep to the speed limit V<sub>i</sub> and stay able to stop within Y<sub>i</sub>'),
 q('V', r'V_i = \min\( \min_{y \in [H_i-L_i, H_i]} κ(y) c_i(y), \min_{0 < d \le 3.6 \text{ m}} \sqrt{ (κ c_i)^2(H_i+d) + 2 b_i d } \)', 'curve limit under the whole train, braking for the next 3.6 m; c<sub>i</sub>(`y`) = speed cap at `y`, see below', 'w'),
 q('kap', r'κ = \cases{0.70 & ϱ < 0.85 \text{ m}; 0.85 & 0.85 \le ϱ < 1.8 \text{ m}; 1 & \text{otherwise}}', 'share of the speed kept in a curve of radius ϱ (from the circle through three points of the track)'),
 q('D', r'Y_i = \min\( E_i - 0.28 \text{ m}, x_{\rm{lift}} + \frac{L_i}{2} \) - H_i', 'distance left to the end E<sub>i</sub> of the reserved track, or to the stop with the train centred at a lift (can loader or unloader)'),
 q('H', r"H_i' = H_i + \min\( Y_i, \max(v_i', 0.01 \text{ m/s}) Δt \)", 'new position; at a lift the train then stands 30 s to load or unload'),
]) + '''<table class="c"><tr><th>Train</th><th>L<sub>i</sub>, m</th><th>a<sub>i</sub>, mm/s²</th><th>b<sub>i</sub>, mm/s²</th></tr>
<tr><td>Beer train with an order</td><td>0.51</td><td>10.3</td><td>10.3</td></tr><tr><td>Beer train without an order / Phase 1 freight train (6 cars)</td><td>0.51 / 2.13</td><td>2.6</td><td>5.1</td></tr>
<tr><td>Long trains: freight (20 cars) / passenger (16 cars)</td><td>5.95 / 5.74</td><td>1.3</td><td>3.6</td></tr></table>''' + p('c<sub>i</sub> = 154 mm/s (scale speed 48 km/h, 30 mph) while an order is open, and in Phase 3 always on shared track; otherwise, and car first, 103 mm/s (32 km/h, 20 mph).')

A2 = h(3, 'Occupancy and Separation', 'the safety layer: it alone moves trains') + ''.join([
 q('own', r'O_i \sub R_i, \; R_i \cap R_j = \empty \; (i \ne j)', 'an element is reserved (set R<sub>i</sub>) for one train at most; it is free again when the tail has left it'),
 q('grant', r'\text{reserve } g \text{ if } \cases{\forall r \in g: r \in R_i, \text{ or free with } n_i(r) \le n_j(r) \; \forall j; y_g \le H_i + \frac{(v_i + 0.4 \text{ s} \cdot a_i)^2}{2 b_i} + 0.39 \text{ m}}', '`g` = next turnouts and the block beyond, all or nothing, not past the next stop; n<sub>i</sub>(`r`) = turn of train `i` at `r` in the schedule, `j` = all other trains; y<sub>g</sub> = start of `g`, reserved at braking distance. Phases 1 and 2: if free, up to 3 m ahead', 'w'),
 q('sig', r'σ = \one[g_1 \text{ set}] (1 + \one[g_2 \text{ set}])', 'signal: 0 red, 1 yellow, 2 green; 𝟙[ ] = 1 if true, else 0; g<sub>1</sub>, g<sub>2</sub> = next two groups; set = reserved for the train (Phases 1, 2: or free)'),
 q('p12', r'\[ \frac{y_s}{v_{\rm{f}}}, \frac{y_s + l_s + L_{\rm{f}}}{v_{\rm{f}}} + 8 \text{ s} \] \cap [t_s^{\rm{in}}, t_s^{\rm{out}}] \ne \empty', 'Phases 1, 2: the freight train (f) holds if its time in a section `s`, y<sub>s</sub> ahead, would overlap the time from `t<sup>in</sup>` to `t<sup>out</sup>` of a beer train with an order, unless it is on the way of the beer already; v<sub>f</sub> = 113 mm/s, beer train 128 mm/s', 'w'),
])

A3 = h(4, 'Running-Time Prediction', 'one movement = from one stopping section to another') + ''.join([
 q('tau', r'τ_i(y) = \int_{h_i}^{y} \frac{\d z}{c_i(z) \min_{[z-L_i, z]} κ}', 'time to bring the head to `y` on a free track, in steps of 0.11&nbsp;m'),
 q('oe', r'o_r = τ_i(y_g), \; e_r = τ_i(y_r^{\rm{end}} + L_i + 0.08 \text{ m})', '`r` is needed from o<sub>r</sub> and given back at e<sub>r</sub>, when the tail is clear'),
 q('ab', r'α_i = c_i / 2 a_i, \; β_i = c_i / 2 b_i', 'time lost by a start from rest; lead with which the way must be clear, so that the train need not brake'),
]) + h(5, 'Conflicts and Delays', 'one movement, groups q = 0, 1, …') + '<div class="fig">' + FIG + v('<div><p><u style="background:#1F5C3A24"></u>reserved for the long train; the dark band is the train itself</p><p><u style="background:#0000dd1f"></u>reserved for the beer train</p><p><u class="l"></u>beer train as scheduled: it waits ε<sub>q</sub>, then starts again</p><p><u class="l d"></u>beer train on a free track</p></div>') + '</div>' + ''.join([
 q('e', r'ε_q = \max ( 0, \max_{r \in g_q} A_r - (ρ_i + o_q + δ_q - β_i) )', 'wait at group `q`: `r` is free at A<sub>r</sub>, the train is ready to go at ρ<sub>i</sub>'),
 q('dl', r'δ_{q+1} = δ_q + ε_q + α_i \min\( 1, ε_q / 12 \text{ s} \)', 'delay so far, δ<sub>0</sub> = 0. From a stand: δ<sub>0</sub> = α<sub>i</sub>, and group 0 has no β<sub>i</sub> and no min term'),
 q('A', r"A_r \gets ρ_i + e_r + δ, \; ρ_i \gets ρ_i + τ_i(y_{\rm{end}}) + δ", 'for all that follows, δ as it is at that point; a lift stop adds 30 s to ρ<sub>i</sub>. Not allowed if g<sub>q</sub> lies under a train at rest', 'w'),
]) + h(6, 'Schedule Score', 'S in weighted seconds, no money') + ''.join([
 q('S', [r'S = \sum_{i,k} w_{ik} C_{ik} + \sum_{i,k \text{ open}} w_{ik} (400 + 20 m_i) + \sum_{i \text{ free}} λ_i W_i', r'\; + \sum_{i \text{ laps}} λ_i \max(0, 600 - ρ_i) + 3 W_{\rm{beer}} + 0.02 \sum η + u N_0'], 'C<sub>ik</sub> = time from now at which train `i` ends its stop `k`; open = not reached in the schedule, C<sub>ik</sub> from @C@; m<sub>i</sub> = movements missing to the next stop of the oldest order, ≤ 30, else 0; free = no stop left; W<sub>i</sub> = sum of its delays δ; laps = free, may run on; W<sub>beer</sub> = waits of trains with a stop behind a long train; η = 9 to 369 s per section used that should stay free; N<sub>0</sub> = movements of free trains that run no laps, `u` = 3 (no orders: 40)', 'w'),
 q('C', r"C_{ik} = ρ_i + \sum_{k' \le k} (τ_i^{\rm{free}}(k') + 30 \text{ s})", 'open stops: running times @tau@ without conflicts (no direct way: 900 s), 30 s at each lift'),
 q('w', r'w = 1 + \min\( 5, \text{age} / 300 \text{ s} \)', 'unloading, by age of order; loading 0, next order 0.6, waiting place 0.25, back to fridge 0.1, siding 0.03'),
 q('lam', r'λ_i = \cases{0.006 (1 + 12 [(z_i - 120) / 120]_0^1) & \text{beer train}; 0.02 (1 + 2 \min(3, ΔX_i / 60 \text{ m}) + [(z_i - 240) / 150]_0^{15}) & \text{long train}}', 'no order open; z<sub>i</sub> = time stood, s; ΔX<sub>i</sub> = distance run less than the other long train; [ ] = cut off at the limits. Orders open: beer train 0.006; long train without the middle term, 600 for 240', 'w'),
])

B1 = h(7, 'Search for the Best Schedule', 'Phase 3, look-ahead 600 s') + ''.join([
 q('opt', r'S^* = \min \{ S(μ_1 \dots μ_n) : n \le 11, P^{(n)} \in \cal{S}(D) \}', 'a schedule = up to 11 movements μ (train, way, next stopping section) that end in safe places @safe@'),
 q('beam', r'\cal{F}_{n+1} = \text{the } B \text{ best of } \{ Π \cup μ : Π \in \cal{F}_n, S_0(Π \cup μ) < S^* + 1 \} \text{ by } S_0 + Λ', 'beam search: `ℱ<sub>n</sub>` = the schedules `Π` of `n` movements that are kept, `B` = 120 with orders open, else 14; S<sub>0</sub> = `S` without the terms 400 + 20 m<sub>i</sub> and laps; `S`<sup>*</sup> = best so far. Ends at `n` = 11, or after 15,000 tried movements with a schedule found', 'w'),
 q('low', r'Λ = \sum_i \( \sum_{k \text{ open}} w_{ik} \) \max(0, t_i^{\rm{conf}} - t_i^{\rm{free}}) + 6 \sum_i m_i + 5 n_{\rm{x}}', 'delay that cannot be avoided any more: `t<sup>conf</sup>` and `t<sup>free</sup>` = time of the best direct way to the next stop, with and without conflicts (no orders: also lap trains, weight λ<sub>i</sub>); n<sub>x</sub> = trains in a section too short for them', 'w'),
 q('new', r'\text{new schedule if } Δt_{\rm{S}} > 20 \text{ s, or event and } Δt_{\rm{S}} > 1.5 \text{ s}', 'Δt<sub>S</sub> = age of the schedule; event = order, lift stop, train added. If an order finds no way, the search is repeated with 4 `B` and `n` ≤ 15', 'w'),
 q('pick', r'i^* = \argmin_{i, f} ( S^*[\text{order} \to i, f] + 200 \cdot \one_i )', 'oldest order first: each free beer train, locomotive or car first (`f`); 𝟙<sub>i</sub> = 1: waits loaded at another place than ordered'),
]) + h(8, 'No Deadlock: the Safe Set') + ''.join([
 q('P', r'P = (P_1 \dots P_n), \; P_i \ne P_j, \; l_{P_i}^{\rm{clear}} \ge L_i + 0.36 \text{ m}', 'placing: every train in a stopping section of its own, long enough between its turnouts'),
 q('mv', r"P \to P' : P_i \text{ changes to a next section in direction } D_i", 'one train moves, all others stand, and none of them stands on its way; D<sub>i</sub> = direction of train `i`', 'w'),
 q('safe', r"\cal{S}(D) = \{ P : \exists P' \in \cal{Z}, P \to \dots \to P' \}", '`𝒵` = groups of placings that all lead to each other, where every train can move. Phase 3: 5,048 to 5,460 of 5,460 placings are safe, depending on `D`'),
 q('adopt', r'\rm{need}(μ_k) \cap \bigcup_{j \ne i_k} \rm{hold}_j^{(k-1)} = \empty \; \forall k, \; P^{(n)} \in \cal{S}(D)', 'proof before use, movement `k` of train i<sub>k</sub>: the elements it needs lie under no other train at rest (hold), and the end is safe; else the schedule is not used', 'w'),
]) + h(9, 'Starts, Directions, Warm-up and Orders') + ''.join([
 q('rng', r'ζ_{n+1} = (1103515245 ζ_n + 12345) \text{ mod } 2^{31}', 'random numbers from the seed of the run: same seed, same run'),
 q('start', r'P^{(0)} \sim \cal{U}(\cal{S}(D)), \; D = D_{k \text{ mod } M}', 'Phase 3: start drawn evenly (`𝒰`) from the safe set; directions not random: all `M` mixes (up to 16) in turn, run `k`. Phases 1, 2: first beer train at the fridge, others anywhere on their line'),
 q('warm', r'T_{\rm{w}} \sim \cases{\cal{U}[300, 720) \text{ s} & \text{Phases 1, 2}; \cal{U}[700, 1600) \text{ s} & \text{Phase 3}}', 'the trains run this long before the first order (Phase 2, proposed dispatcher: 1,500 to 5,100 s)'),
 q('dem', r'Δt_{\rm{order}} = -\frac{3600}{ν} \ln U, \; U \sim \cal{U}(0,1)', 'orders at ν = 10, 20 or 30 per hour; also one at a time (8 to 18 min after a delivery), or `n` at once. Unloading place drawn evenly'),
])

B2 = h(10, 'Measured Quantities') + ''.join([
 q('T', r'T_n = t_n^{\rm{unloaded}} - t_n^{\rm{order}}', 'beer delivery time; a beer that is not delivered counts 3,600 s'),
 q('held', r'φ = \frac{1}{N} \sum_n \one[ \text{longest hold}_n \ge 3 \text{ s} ]', 'held share of `N` beers: stood behind a long train, or without a schedule'),
 q('laps', r'\rm{laps} = \frac{N_{\rm{full}}}{t}, \; X = \frac{87}{1000} \sum |ΔH|', 'long trains: full laps per hour (through every room of the phase) in time `t`, and scale kilometres from the movements ΔH in m'),
]) + h(11, 'Comparison of Two Layouts', 'same starts, directions and orders') + ''.join([
 q('d', r'd_k = \ln \frac{T_k(x)}{T_k(y)}, \; \bar{d} \pm \frac{2.6 s_d}{\sqrt{n}}', 'T<sub>k</sub> = mean delivery time in run `k`; range (about 99 %) from `n` pairs with standard deviation s<sub>d</sub>; in per cent 100 (e<sup>d</sup> − 1). Layout search: difference in s, 1.96 (95 %)'),
 q('stop', r'\text{rounds} \ge 32, \; \text{range} > 0 \text{ or } |\text{range}| \le 3 \text{ %}', 'range from @d@ against the best layout, in per cent. Ends when each other layout is clearly slower or as good as equal in two checks in a row, 8 rounds apart, or at a set number of rounds', 'w'),
]) + h(12, 'Construction Cost against Beer Delivery Time') + ''.join([
 q('K', r'K(x) = \sum_{p} n_p(x) c_p, \; K_{\rm{new}}(x) = \sum_p \max(0, n_p(x) - a_p) c_p', 'construction cost of layout `x`: number n<sub>p</sub> of each part times its price c<sub>p</sub> (paid price for parts in hand); K<sub>new</sub> = still to spend, a<sub>p</sub> = number in hand', 'w'),
 q('U', r'U(x) = \{ p : c_p \text{ has no real price} \}, \; c_p \in [c_p^{\rm{low}}, c_p^{\rm{high}}]', 'estimates only. All phases as drawn: `K` = $53,530, low to high $35,420 to $84,250. Of the $50,320 still to spend, $41,440 is in `U`, of it $16,770 for shelves and supports not designed yet', 'w'),
 q('pi', r"π = \frac{K(x') - K(x)}{T(x) - T(x')}", "dollars per second; `x′` = `x` with one more piece. Passing track at the fridge, Phase 2: $825 / 34 s ≈ $24 (lean price, single orders, 45 s stops)"),
 q('front', r'\{ x : \nexists y : K(y) \le K(x), T_1(y) < T_1(x) - 6 \text{ s}, T_4(y) < T_4(x) - 12 \text{ s} \}', 'the front: layouts no other beats on price and both mean times (T<sub>1</sub> one order, T<sub>4</sub> four at once)', 'w'),
]) + h(13, 'Tuning of the Dispatcher', '57 settings θ, such as the constants of 6 and 7') + ''.join([
 q('c', r'G = \frac{1}{2} T_{\rm{mid}} + \frac{1}{2} T_{\rm{slow}} + 60 φ', 'per kind of demand: mean times of the middle half and of the slowest tenth, s; held share φ (or not delivered)'),
 q('Z', r'Z = 100 \exp \frac{\sum ω \ln (G / G_{\rm{today}})}{\sum ω} - 5 [Q]_{-1}^{1}', 'today = 100, lower is better; ω = 1 or 2, weight of a kind of demand; `Q` = mean log<sub>2</sub> of the ratios of laps and distance to today, cut off at ±1: laps count at most 5 points, beer comes first', 'w'),
 q('halve', r"θ' = θ + ξ, \; 12 \to 4 \to 2 \to 1 \text{ on } 32, 64, 128 \text{ cases}", 'ξ changes 1 to 8 settings at random. Of 12 changed sets the best 4, 2 and 1 stay after 32, 64 and 128 cases; the last is taken only if `Z` < 100 over its 95 % range on 288 new cases, with no new fault', 'w'),
]) + h(14, 'Fault Search') + ''.join([
 q('fault', r'\text{fault} = \[ N_{\rm{red}} + N_{\rm{shared}} + N_{\rm{touch}} > 0 \] \or [\text{beer never comes}] \or [\text{train stuck}]', 'red signal passed, element shared, trains closer than 0.14 m; limits: beer 1 to 2 h, long train 90 min; control program: also a train let go on a nonsense report', 'w'),
]) + p('<b>Varied at random:</b> phase, directions, layout, number of trains; 35 to 60 operator actions per run (orders, cancelled orders, trains taken off, places closed); on the control program also speed errors to ±30 %, nonsense reports, dirty sensors and unknown trains.')

SYM = [('i, j', 'trains'), ('s, r', 'section, element'), ('g, q', 'group, its number'), ('H, h', 'head position, m'), ('L, l', 'length, m'), ('v, V, c', 'speed, limit, cap, m/s'), ('a, b', 'acceleration, braking, m/s²'), ('Y', 'distance left, m'), ('κ, ϱ', 'curve share, radius (m)'),
       ('τ, o, e', 'running times, s'), ('A, ρ', 'time free, ready, s'), ('ε, δ', 'wait, delay, s'), ('w, λ', 'weights'), ('S', 'schedule score, s'), ('P, D', 'placing, directions'), ('T', 'delivery time, s'), ('x, K', 'layout, its cost ($)')]
sym = '<div class="sym">' + ''.join(f'<span><i class="v">{a}</i>{b}</span> ' for a, b in SYM) + '</div>'
CSS = io.open(os.path.join(D, '..', 'report', 'draft', 'ff.css'), encoding='utf-8').read() + '''
@page{size:11in 8.5in;margin:0}*{box-sizing:border-box}html,body{margin:0;background:#fff;color:#1c1d1f;font:12px/13px D-DIN,Bahnschrift,"Segoe UI",sans-serif;-webkit-print-color-adjust:exact}
.page{width:11in;height:8.5in;padding:.2in .36in .2in;overflow:hidden;position:relative;break-after:page}.page:last-child{break-after:auto}
header{display:flex;align-items:baseline;justify-content:space-between;border-bottom:2px solid #0000dd;padding-bottom:3px}h1{font-size:20px;line-height:23px;margin:0;font-weight:700}header span{color:#6c6d6f}
.lead{margin:5px 0 0}.cols{display:grid;gap:0 22px;margin-top:1px}.cols>div{min-width:0}
h2{font-size:13.5px;line-height:15px;margin:4px 0 0;color:#0000dd;font-weight:700;border-bottom:1px solid #c9cbd2;padding-bottom:1px}h2>i{font-style:normal;display:inline-block;min-width:17px}h2 small{font-weight:400;color:#6c6d6f;font-size:12px;margin-left:7px}
.q{display:grid;grid-template-columns:auto minmax(0,1fr) 22px;gap:0 9px;align-items:center;padding:1px 0}.q p{margin:0}.q .n{font-weight:400;color:#6c6d6f;text-align:right}.q.w{grid-template-columns:minmax(0,1fr) 22px}.q.w .f{grid-column:1}.q.w p{grid-column:1/3;grid-row:2}.q.w .n{grid-column:2;grid-row:1}
sub,sup{line-height:0;font-size:9.5px}.v{font-style:italic;font-family:Cambria,"Cambria Math",serif;font-size:12.5px;line-height:0}.v sub{font-size:9px}mtd{text-align:left!important;padding:.08em .7em .08em 0!important}math{font-family:"Cambria Math",math;font-size:13px}.f math{display:block;text-align:left;margin:0;width:max-content}
.t{margin:3px 0 0}.c{border-collapse:collapse;width:100%;margin-top:3px}.c td,.c th{padding:0 5px 0 0;text-align:left;border-top:1px solid #dddfe4;font-weight:400}.c th{color:#6c6d6f;border:0}.c td+td,.c th+th{text-align:right}
.page:last-child .q{padding:1.3px 0}.page:first-child .cols>div:first-child .q{padding:.9px 0}.fig{margin:3px 0 1px;display:grid;grid-template-columns:300px 1fr;gap:12px;align-items:center}.fig svg{display:block;width:300px;height:auto}.fig p{margin:0 0 4px;padding-left:21px;position:relative}.fig u{position:absolute;left:0;top:2px;width:15px;height:10px}.fig u.l{height:0;top:6px;border-top:2px solid #0000dd}.fig u.d{border-top:1.5px dashed #0000dd}
.sym{display:flex;flex-wrap:wrap;justify-content:space-between;gap:0 9px;border-top:1px solid #c9cbd2;padding-top:4px;position:absolute;left:.36in;right:.36in;bottom:.2in}.sym .v{color:#0000dd;margin-right:4px}.left{position:absolute;left:.36in;right:.36in;bottom:.2in;margin:0;color:#55575c;border-top:1px solid #c9cbd2;padding-top:3px}
footer{position:absolute;left:.36in;right:.36in;bottom:.2in;color:#6c6d6f;display:flex;justify-content:space-between}
@media screen{body{background:#e9eaee}.page{background:#fff;margin:12px auto}}'''
page = lambda n, title, lead, cols, w, extra='': f'<section class="page"><header><h1>{title}</h1><span>KITT simulation, 25 December 2026, page {n} of 2</span></header><p class="lead">{lead}</p><div class="cols" style="grid-template-columns:{w}">' + ''.join(f'<div>{c}</div>' for c in cols) + f'</div>{extra}</section>'
def build():
    lead1 = '<b>What the program is:</b> KITT is a model railway (HO, 1:87) that delivers cans of beer from a fridge to unloading places in an office. The program simulates all of its trains in steps of 0.34 s, sends random beer orders and measures how long each can takes. It is used to compare track layouts, and to tune and test the <b>dispatcher</b>, the software that decides which train moves where and when. Phase 1 has 1 beer train and 1 freight train, Phase 2 has 2 beer trains and the freight train, Phase 3 adds a passenger train. Sections 4 to 8 act in Phase 3; Phases 1 and 2 use the simpler rule @p12@.'
    lead2 = 'The constants are the settings in use on 25 December 2026. All lengths and speeds are those of the model (1 m = 3.28 ft); scale speed = model speed × 87.'
    x = page(1, 'KITT Mathematics: Trains and Schedules', lead1, [A1 + A2, A3], '1fr 1fr', sym) + page(2, 'KITT Mathematics: Search, Runs and Comparisons', lead2, [B1, B2], '1fr 1fr', '<p class="left"><b>Left out here:</b> turning a train on the track triangle; the beer train that backs up between fridge and wellness room in Phase 1 (at most 108 mm/s); the turn of the long trains to run laps (at most one start every 900 s); the older step-by-step rules, used when no schedule is found for 90 s; regression estimates of layouts and settings with few runs.</p>')
    x = re.sub(r'@(\w+)@', lambda k: f'({NUM[k[1]]})', x)
    return '<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>KITT Mathematics</title><style>' + CSS + '</style></head><body>' + x + '</body></html>'
def pdf(src, out):
    prof = tempfile.mkdtemp(prefix='kitt-edge-math-'); tmp = out + '.tmp'; T0 = time.time()
    pr = subprocess.Popen([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-pdf-header-footer', '--virtual-time-budget=15000', '--user-data-dir=' + prof, '--print-to-pdf=' + tmp, 'file:///' + src.replace('\\', '/')], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    whole = lambda: os.path.exists(tmp) and open(tmp, 'rb').read()[-32:].rstrip().endswith(b'%%EOF')
    while time.time() - T0 < 50 and pr.poll() is None and not whole(): time.sleep(.4)
    ok = whole(); time.sleep(.3); pr.kill(); time.sleep(1); shutil.rmtree(prof, ignore_errors=True)
    if not ok: sys.exit('the PDF was not finished')
    os.replace(tmp, out); return len(re.findall(rb'/Type\s*/Page[^s]', open(out, 'rb').read()))
if __name__ == '__main__':
    H = build(); src = os.path.join(D, 'math.html'); io.open(src, 'w', encoding='utf-8', newline='\n').write(H)
    print('equations', N[0], NUM); print('pages', pdf(src, os.path.join(D, 'kitt-math.pdf')))
