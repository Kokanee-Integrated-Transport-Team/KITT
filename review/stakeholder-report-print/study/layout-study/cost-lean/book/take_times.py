"""take_times.py: writes beer-times.csv, the only file with beer times. No price is read or written here.
Now: the finished layout study (../../pareto.json, ../../table_fine.json), 45 s stops at each lift, single orders, simulated.
When the runs with 30 s stops are finished (../../../optimization/result.md), write the same columns from them and run build_cost_book.py again; prices stay as they are."""
import csv, io, json, os
D = os.path.dirname(os.path.abspath(__file__)) + '/'; S = D + '../../'
NEW = os.path.exists(S + '../optimization/result.md')
P = json.load(io.open(S + 'pareto.json', encoding='utf-8')); T = json.load(io.open(S + 'table_fine.json', encoding='utf-8'))['rows']
laps = {(r['phase'], r['load'], r['unload']): r for r in T if r['layout'] == 'base'}
H = ['phase', 'long trains', 'layout key', 'loading at', 'unloading at', 'stop at each lift s', 'average beer min', 'longest beer min', 'beers never held behind a long train %', 'full laps per hour freight', 'full laps per hour passenger', 'change of the average against the layout as drawn s', 'change low s', 'change high s', 'beers simulated', 'source']
src = 'layout study, pareto.json'; R = []
for x in P['points']:
    if x['scope'] != 'plan': continue
    f = x['full_laps_per_hour']; c = x['delivery_change_s']
    R.append([x['phase'], x['long_trains'], x['layout'], 'A', 'bd' if x['phase'] == 3 else 'b', 45, x['delivery_mean_min'], x['delivery_worst_min'], x['no_wait_long_pct'], f['FREIGHT_01'], '' if f['PASS_01'] is None else f['PASS_01'], *c, x['orders'], src])
for x in P['arrangements_as_drawn']:
    k = x['phase'], x['load'], x['unload']
    if (x['load'], x['unload']) == ('A', 'bd' if x['phase'] == 3 else 'b'): continue
    l = laps[k]; assert abs(l['mean_del'] - x['delivery_mean_min']) < .02, k
    R.append([x['phase'], 'rest in turn' if x['phase'] == 3 else 'one long train', 'base', x['load'], x['unload'], 45, x['delivery_mean_min'], x['delivery_worst_min'], x['no_wait_long_pct'], l['laps_h_fr'], l['laps_h_pa'] if x['phase'] == 3 else '', '', '', '', x['orders'], src + ' and table_fine.json'])
with io.open(D + 'beer-times.csv', 'w', encoding='utf-8-sig', newline='') as h: w = csv.writer(h); w.writerow(H); w.writerows(R)
print(len(R), 'rows, 45 s stops.', 'NOTE: optimization/result.md exists now: take the times from there.' if NEW else 'optimization/result.md is not there yet.')
