# Cost per phase: chart and table. Amounts: finances.md and review/drafts/meta-expenses-2026-12-23.json, split over the phases.
# Track laid 19.8, 26.9 and 44.2 m (triangle in Phase 1, wye in Phase 2), 6, 6 and 4 turnouts (bypass at the fridge, siding at C). Rounded to 10.
import io, os
D = os.path.dirname(os.path.abspath(__file__))
# Bought: the host's own list (22 lines, 4,111.11) plus the four December orders (810.39). What is bought is taken out of the estimates:
# Phase 1 track and all 6 of its turnouts, command stations, tag readers and tags, 4 USB isolators, servos and switches.
G = 'Allowance: shelving, cables, hut enclosures, lamps, e-stops, loading lift'
P = [('Expenses to date, partly for Phase 2', (4920, 4920), None, None), ('Track and turnouts', 'purchased', (540, 710), (600, 810)), ('Turnout huts, replacement computer, occupancy detectors, RFID readers', (2490, 2850), (1910, 2380), (1340, 2030)),
     ('Rolling stock: 14 box cars (Phase 2), PASS-01 allowance (Phase 3)', 'purchased', (740, 990), (1900, 2700)), ('Wall lift and unloader', (240, 300), None, (240, 300)), ('Electrical protection and fuses', (60, 130), (30, 30), (20, 20)),
     ('Resistor wheelsets, label maker', (60, 340), None, None), (G, (940, 1790), (720, 1380), (760, 1430))]
f = lambda r: 'none' if r is None else r if isinstance(r, str) else f'{r[0]:,}' if r[0] == r[1] else f'{r[0]:,} to {r[1]:,}'
S = lambda L: tuple(sum(x[i] for x in L if isinstance(x, tuple)) for i in (0, 1))
new = [S([r[k] for r in P]) for k in (1, 2, 3)]; run = [S(new[:k]) for k in (1, 2, 3)]
rows = [(r[0], *(f(x) for x in r[1:]), f(S(r[1:]))) for r in P] + [tuple(f'<b>{c}</b>' for c in r) for r in (('Phase total', *map(f, new), f(run[2])), ('Cumulative total', *map(f, run), ''))]
SP = 4920; cum = [sum(r) / 2 for r in run]; full = cum[2]; X0, X1 = 170, 1000
X = lambda v: X0 + (X1 - X0) * v / 24000; o = []
T = lambda x, y, t, a='start', z=13, b=400, c='#3f4043': o.append(f'<text x="{x:.1f}" y="{y}" text-anchor="{a}" font-size="{z}" font-weight="{b}" fill="{c}">{t}</text>')
for v in range(0, 24001, 4000):
    o.append(f'<path d="M{X(v):.1f} 62V226" stroke="#dcdde1" stroke-width="1"/>'); T(X(v), 243, f'${v:,}', 'middle', 12, 400, '#6c6d6f')
for i, (a, b) in enumerate((('Phase 1', 'Windermere Line'), ('Phase 2', 'Nelson Line'), ('Phase 3', 'BC Rail Port Line'))):
    y = 72 + i * 54; T(X0 - 14, y + 9, a, 'end', 14, 600); T(X0 - 14, y + 25, b, 'end', 12)
    e = cum[i - 1] if i else SP
    for u, v, c in ((0, SP, '#12863c'), (SP, e, '#b4b5ba'), (e, cum[i], '#0000dd')):
        if v > u: o.append(f'<rect x="{X(u) + (1 if u else 0):.1f}" y="{y}" width="{X(v) - X(u) - (1 if u else 0) - (1 if v < cum[i] else 0):.1f}" height="24" fill="{c}"/>')
    if i < 2: o.append(f'<path d="M{X(cum[i]) + 3:.1f} {y + .8}H{X(full):.1f}V{y + 23.2}H{X(cum[i]) + 3:.1f}" fill="none" stroke="#6c6d6f" stroke-width="1.5" stroke-dasharray="6 4"/>')
    T(X(cum[i]) + 10, y + 17, f'${round(cum[i], -2):,.0f}', 'start', 14, 600)
for x, c in ((0, '#12863c'), (203, '#b4b5ba'), (345, '#0000dd')): o.append(f'<rect x="{X0 + x}" y="38" width="13" height="13" fill="{c}"/>')
o.append(f'<rect x="{X0 + 460}" y="38.8" width="24" height="11.5" fill="none" stroke="#6c6d6f" stroke-width="1.5" stroke-dasharray="6 4"/>')
for x, t in ((19, 'expenses to date, $4,920'), (222, 'preceding phases'), (364, 'this phase'), (492, f'all three phases, approximately ${round(full, -2):,.0f}')): T(X0 + x, 49, t, 'start', 12.8)
tr = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows)
t = io.open(os.path.join(D, 'sheet_template.html'), encoding='utf-8').read()
head = t[:t.index('<div class="card" id="A"')].replace('TURNOUT SIGNAL PARTS', 'COST ESTIMATE').replace('Example of the 3D-printed parts. Draft: nothing is printed or tested yet.', 'Canadian dollars. Expenses to date are actual costs including tax, except one US order ($243). Remaining items are estimates before tax and shipping.').replace('signal parts, mock-up', 'cost estimate')
page = head + f"""<style>.c{{position:absolute;left:16px;top:32px;width:1008px;border-collapse:collapse;font-size:13px;table-layout:fixed}}.c th,.c td{{text-align:right;padding:4.3px 0;border-top:1px solid #d9dade;font-weight:400;white-space:normal}}.c th{{border:0;font-weight:600;padding-top:0}}.c th:first-child,.c td:first-child{{text-align:left;width:440px}}.c b{{font-weight:600}}.l{{position:absolute;left:16px;top:32px;width:1010px;font-size:12.3px;line-height:1.32;display:grid;grid-template-columns:1fr 1.05fr .85fr;gap:0 26px}}.l b{{font-weight:600;display:block}}</style>
<div class="card" style="left:30px;top:84px;width:1040px;height:256px"><h2>Cumulative Cost by Phase, Mid-Range Estimate</h2><svg class="o" width="1038" height="254">{''.join(o)}</svg></div>
<div class="card" style="left:30px;top:350px;width:1040px;height:328px"><h2>Cost Breakdown</h2><table class="c"><tr><th></th><th>Phase 1</th><th>Phase 2</th><th>Phase 3</th><th>All phases</th></tr>{tr}</table></div>
<div class="card" style="left:30px;top:688px;width:1040px;height:112px"><h2>Basis of Estimate</h2><div class="l"><div><b>Expenses to date, $4,920 (expense records)</b>Rolling stock $1,590. Track, turnouts, detectors, decoders $840. Computer, controllers, sensors, tags $1,980. Fridge parts $155. Tools and consumables $360.</div><div><b>Allowances (assumed rates, no quotations)</b>PASS-01: 1 locomotive, 16 cars. Shelving $7 to $12/m ($2 to $4/ft), cables $4 to $8/m ($1 to $2/ft). Enclosure, lamps, supply $60 to $120 per hut. Auto-reversers $40 to $80 each.</div><div><b>Exclusions</b>Wall openings, hatches, catch trays, 24 V supplies, controllers at the lifts, fridge, tax and shipping, optional stops at Creston, Nelson and C, legs TB and TS.</div></div></div>
<p class="f">Box cars: three packs of six, from the price paid ($247) to the regular price ($330) per pack. Test track materials are reused in Phase 1. No hut has been constructed.</p></body></html>"""
io.open(os.path.join(D, 'cost.html'), 'w', encoding='utf-8', newline='\n').write(page); print(new, run, [round(x) for x in cum])
