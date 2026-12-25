# Cost per phase: chart and table. Amounts: finances.md and review/drafts/meta-expenses-2026-12-23.json, split over the phases.
# Track laid 19.8, 26.9 and 44.2 m (triangle in Phase 1, wye in Phase 2), 6, 6 and 4 turnouts (bypass at the fridge, siding at C). Rounded to 10.
import io, os
D = os.path.dirname(os.path.abspath(__file__))
# Bought: the host's own list (22 lines, 4,111.11) plus the four December orders (810.39). What is bought is taken out of the estimates:
# Phase 1 track and all 6 of its turnouts, command stations, tag readers and tags, 4 USB isolators, servos and switches.
G = 'Rough guess: shelves, cables, hut boxes, lamps, stop buttons, loading lift'
P = [('Bought or ordered so far, some of it for Phase 2', (4920, 4920), None, None), ('Track and turnouts', 'bought', (540, 710), (600, 810)), ('Turnout huts, replacement computer, detectors, tag readers', (2490, 2850), (1910, 2380), (1340, 2030)),
     ('Trains: 14 more box cars, then PASS-01 (rough guess)', 'bought', (740, 990), (1900, 2700)), ('Beer lift down, and unloader', (240, 300), None, (240, 300)), ('Power protection and fuses', (60, 130), (30, 30), (20, 20)),
     ('Small items: wheels, label maker', (60, 340), None, None), (G, (940, 1790), (720, 1380), (760, 1430))]
f = lambda r: 'none' if r is None else r if isinstance(r, str) else f'{r[0]:,}' if r[0] == r[1] else f'{r[0]:,} to {r[1]:,}'
S = lambda L: tuple(sum(x[i] for x in L if isinstance(x, tuple)) for i in (0, 1))
new = [S([r[k] for r in P]) for k in (1, 2, 3)]; run = [S(new[:k]) for k in (1, 2, 3)]
rows = [(r[0], *(f(x) for x in r[1:]), f(S(r[1:]))) for r in P] + [tuple(f'<b>{c}</b>' for c in r) for r in (('Total of this phase', *map(f, new), f(run[2])), ('Running total', *map(f, run), ''))]
SP = 4920; cum = [sum(r) / 2 for r in run]; full = cum[2]; X0, X1 = 170, 1000
X = lambda v: X0 + (X1 - X0) * v / 24000; o = []
T = lambda x, y, t, a='start', z=13, b=400, c='#3f4043': o.append(f'<text x="{x:.1f}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{b}" fill="{c}">{t}</text>')
for v in range(0, 24001, 4000):
    o.append(f'<path d="M{X(v):.1f} 62V226" stroke="#dcdde1" stroke-width="1"/>'); T(X(v), 243, f'${v:,}', 'middle', 12, 400, '#6c6d6f')
for i, (a, b) in enumerate((('Phase 1', 'Windermere Line'), ('Phase 2', 'Nelson Line'), ('Phase 3', 'BC Rail Port Line'))):
    y = 72 + i * 54; T(X0 - 14, y + 9, a, 'end', 14, 600); T(X0 - 14, y + 25, b, 'end', 12)
    e = cum[i - 1] if i else SP
    for u, v, c in ((0, SP, '#2b2c30'), (SP, e, '#b4b5ba'), (e, cum[i], '#0000dd')):
        if v > u: o.append(f'<rect x="{X(u) + (1 if u else 0):.1f}" y="{y}" width="{X(v) - X(u) - (1 if u else 0) - (1 if v < cum[i] else 0):.1f}" height="24" fill="{c}"/>')
    if i < 2: o.append(f'<path d="M{X(cum[i]) + 3:.1f} {y + .8}H{X(full):.1f}V{y + 23.2}H{X(cum[i]) + 3:.1f}" fill="none" stroke="#6c6d6f" stroke-width="1.5" stroke-dasharray="6 4"/>')
    T(X(cum[i]) + 10, y + 17, f'${round(cum[i], -2):,.0f}', 'start', 14, 600)
for x, c in ((0, '#2b2c30'), (158, '#b4b5ba'), (300, '#0000dd')): o.append(f'<rect x="{X0 + x}" y="38" width="13" height="13" fill="{c}"/>')
o.append(f'<rect x="{X0 + 460}" y="38.8" width="24" height="11.5" fill="none" stroke="#6c6d6f" stroke-width="1.5" stroke-dasharray="6 4"/>')
for x, t in ((19, 'bought, $4,920'), (177, 'earlier phases'), (319, 'new in this phase'), (492, f'all three phases, about ${round(full, -2):,.0f}')): T(X0 + x, 49, t, 'start', 12.8)
tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
t = io.open(os.path.join(D, 'sheet_template.html'), encoding='utf-8').read()
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'COST PER PHASE').replace('Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'In Canadian dollars. Bought: with tax, except one US order ($243). Still to buy: estimates, before tax and shipping.').replace('signal parts, mock-up', 'cost per phase')
page = head + f"""<style>.c{{position:absolute;left:16px;top:32px;width:1008px;border-collapse:collapse;font-size:13px;table-layout:fixed}}.c th,.c td{{text-align:right;padding:4.3px 0;border-top:1px solid #d9dade;font-weight:400;white-space:normal}}.c th{{border:0;font-weight:600;padding-top:0}}.c th:first-child,.c td:first-child{{text-align:left;width:440px}}.c b{{font-weight:600}}.l{{position:absolute;left:16px;top:32px;width:1010px;font-size:12.3px;line-height:1.32;display:grid;grid-template-columns:1fr 1.05fr .85fr;gap:0 26px}}.l b{{font-weight:600;display:block}}</style>
<div class="card" style="left:30px;top:84px;width:1040px;height:256px"><h2>Total cost after each phase, middle of the estimate</h2><svg class="o" width="1038" height="254">{''.join(o)}</svg></div>
<div class="card" style="left:30px;top:350px;width:1040px;height:328px"><h2>Where the money goes</h2><table class="c"><tr><th></th><th>Phase 1</th><th>Phase 2</th><th>Phase 3</th><th>All phases</th></tr>{tr}</table></div>
<div class="card" style="left:30px;top:688px;width:1040px;height:112px"><h2>What to know about these numbers</h2><div class="l"><div><b>Bought so far, $4,920</b>Trains and cars $1,590. Track, turnouts, detectors, decoders $840. Computer, controllers, sensors, tags $1,980. Fridge parts $155. Tools, wire, filament, glue $360.</div><div><b>Rough guesses, not looked up</b>PASS-01: 1 locomotive, 16 cars. Shelves $7 to $12 a metre ($2 to $4 a foot), cables $4 to $8 ($1 to $2). Hut boxes, lamps, supplies $60 to $120 a hut. Power swap, triangle and wye: $40 to $80 each.</div><div><b>Not in the totals</b>Wall openings, hatches, catch trays, 24 V supplies, controllers at the lifts, an electrician, a new fridge, tax and shipping, Creston, Nelson and C.</div></div></div>
<p class="f">Box cars: three packs of six, at the price paid ($247) to the regular price ($330). The test track and its turnouts move to Phase 1. No hut is built yet.</p></body></html>"""
io.open(os.path.join(D, 'cost.html'), 'w', encoding='utf-8', newline='\n').write(page); print(new, run, [round(x) for x in cum])
