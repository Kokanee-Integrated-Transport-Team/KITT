# prints growing parts of the finished draft side by side and names the section where one page too many appears
import io, os, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); h = io.open(os.path.join(D, 'report-draft.html'), encoding='utf-8').read(); head, body = h.split('<body>'); S = re.findall(r'<section.*?</section>', body, re.S)
def n(k):
    f = os.path.join(D, f'_bi{k}.html'); p = f[:-5] + '.pdf'; io.open(f, 'w', encoding='utf-8').write(head + '<body>' + ''.join(S[:k]) + '</body></html>')
    subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-pdf-header-footer', f'--user-data-dir={tempfile.gettempdir()}\\kitt-bi-{k}', '--print-to-pdf=' + p, 'file:///' + f.replace('\\', '/')], timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    c = len(re.findall(rb'/Type\s*/Page[^s]', open(p, 'rb').read())); os.remove(f); os.remove(p); return k, c
with ThreadPoolExecutor(8) as x: R = list(x.map(n, range(6, len(S) + 1, 6))) 
print(len(S), R); lo = max([k for k, c in R if c == k], default=0); hi = min([k for k, c in R if c > k], default=len(S))
with ThreadPoolExecutor(6) as x: Q = list(x.map(n, range(lo + 1, hi + 1)))
b = next((k for k, c in Q if c > k), None); print(Q); print('first extra page after section', b, re.sub(r'<svg.*', '', re.sub(r'\s+', ' ', S[b - 1]))[:160] if b else '')
