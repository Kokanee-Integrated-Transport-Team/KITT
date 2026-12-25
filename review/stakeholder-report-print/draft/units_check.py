# R1: lists every SI length, speed or wire size without its IP partner, in the chapters and in the picture sources
import glob, io, os, re, html
D = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(D, '..', '..', 'signal-parts'); bad = []
F = sorted(glob.glob(os.path.join(D, 'chapters', '*.html'))) + [os.path.join(S, f) for f in 'rfid_part.html rfid2_part.html power24_part.html loading_part.html wye_part.html hut_part.html hut2_part.html hut_wires.js overview_part.html block_part.html wiring_part.html sheet_template.html build_cost.py servo_top.html build_rfid.py'.split()] + glob.glob(os.path.join(D, 'fig', '*.svg'))
U = re.compile(r"(?<![\w#.,\-])(\d[\d.]*)\s?(mm²|mm|cm|m|km|km/h)(?![\w/²'’=])")
for f in F:
    h = io.open(f, encoding='utf-8').read(); h = html.unescape(re.sub(r'<style.*?</style>', '', h, flags=re.S)).replace('\u00a0', ' '); h = re.sub(r'\b(?:style|d|viewBox|points|transform|width|height)="[^"]*"', '', h)
    T = re.findall(r'>([^<>]{2,})<', h) + re.findall(r"'([^'<>]*?\d ?(?:mm²|mm|cm|m|km)\b[^'<>]*)'", h)
    for t in set(T):
        if re.search(r'=>|\bconst\b|Math\.|;\w+=', t): continue
        for m in U.finditer(t):
            if not re.search(r'\d ?(?:ft|in|mi|AWG|mph)\b', t[m.start():m.start() + 75]): bad.append((os.path.basename(f), t.strip()[:110])); break
        if re.search(r'\d AWG', t) and 'mm²' not in t: bad.append((os.path.basename(f), t.strip()[:110]))
print('\n'.join(f'{a}: {b}' for a, b in sorted(set(bad))) or 'every unit has its partner')
