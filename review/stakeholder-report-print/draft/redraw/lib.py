"""Shared look of the redrawn pages: question as title, answer in one bold sentence, one picture or one table, grey notes at the foot.
Page = 960 x 686 px (10 x 7.15 in). Used by d_pages.py and new-pages/73-dispatcher_draw.py."""
import io, os, re
INK, GR, LINE, BLUE, RED = '#2f3034', '#6c6d6f', '#d9dade', '#0000dd', '#c8102e'
CSS = '''<style>.rq{position:relative;width:960px;height:686px;font-size:17px;line-height:1.35;color:#2f3034}.rq .eb{position:absolute;left:0;top:-2px;font-size:15px;color:#6c6d6f}
.rq .q{position:absolute;left:0;top:19px;font-size:26px;line-height:1.1;color:#6c6d6f;text-transform:uppercase;white-space:nowrap}.rq .a{position:absolute;left:0;top:54px;width:960px;font-size:19.5px;line-height:1.3;font-weight:600}
.rq .bd{position:absolute;left:0;top:104px;width:960px}.rq .ft{position:absolute;left:0;bottom:0;width:960px;font-size:15.5px;line-height:1.38;color:#6c6d6f}.rq svg{display:block;overflow:visible}
.rq table{margin:0;font-size:17px;line-height:1.32}.rq td{padding:11px 22px 11px 0;border-top:1px solid #d9dade}.rq th{padding:0 22px 8px 0;font-size:16px;font-weight:400;color:#6c6d6f}.rq td:first-child{font-weight:600}.rq b{font-weight:600}
.rq ul{margin:0;padding-left:20px}.rq li{margin:0 0 9px}.rq .bl{color:#0000dd;font-weight:600}.rq .rd{color:#c8102e;font-weight:600}</style>'''
def page(sec, q, a, body, foot=()):
    return ('<section class="wide" style="height:7.15in">' + CSS + f'<div class="rq"><div class="eb">{sec}</div><div class="q">{q}</div><div class="a">{a}</div><div class="bd">{body}</div>'
            f'<div class="ft">{"<br>".join(foot)}</div></div></section>\n')
def T(x, y, s, fs=17, b=0, c=INK, a='start'): return f'<text x="{x:.1f}" y="{y:.1f}" font-size="{fs}" font-weight="{600 if b else 400}" fill="{c}" text-anchor="{a}">{s}</text>'
def R(x, y, w, h, f='#fff', st='none', sw=1.5, r=0, x2=''): return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{f}" stroke="{st}" stroke-width="{sw}" {x2}/>'
def P(d, c=GR, w=2, x=''): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" {x}/>'
def svg(h, s, w=960): return f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="D-DIN,Bahnschrift,\'Segoe UI\',sans-serif">{s}</svg>'
def table(heads, rows, widths):
    return '<table style="table-layout:fixed"><tr>' + ''.join(f'<th style="width:{w}px">{h}</th>' for h, w in zip(heads, widths)) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table>'
def save(name, new, keep=None, start=0):
    """Replaces sections of chapters/<name> (and of its copy in new-pages, if named) by the new ones. keep = function(list of old sections) -> (before, after)."""
    D = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); f = os.path.join(D, 'chapters', name); old = io.open(f, encoding='utf-8').read()
    S = re.findall(r'<section.*?</section>', old, re.S); b, a = keep(S) if keep else ([], [])
    io.open(f, 'w', encoding='utf-8', newline='\n').write('\n'.join(b) + ('\n' if b else '') + new + '\n'.join(a)); print(name, len(re.findall('<section', '\n'.join(b) + new + '\n'.join(a))), 'pages')
