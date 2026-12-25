# prints every chapter alone and says where a page spills over
import glob, io, os, re, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
D = os.path.dirname(os.path.abspath(__file__)); css = re.search(r"<style>(.*?)</style>", io.open(os.path.join(D, 'report-draft.html'), encoding='utf-8').read(), re.S)[1]
def one(f):
    k = os.path.basename(f)[:-5]; S = re.findall(r'<section.*?</section>', io.open(f, encoding='utf-8').read(), re.S); out = []
    for i, s in enumerate(S):
        h = os.path.join(D, f'_sp_{k}_{i}.html'); p = h[:-5] + '.pdf'; io.open(h, 'w', encoding='utf-8').write('<meta charset="utf-8"><style>' + css + '</style>' + s.replace('<section class="', '<section style="break-after:auto" class="', 1))
        subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe', '--headless=new', '--no-pdf-header-footer', f'--user-data-dir={tempfile.gettempdir()}\\kitt-sp-{k}', '--print-to-pdf=' + p, 'file:///' + h.replace('\\', '/')], timeout=60, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        n = len(re.findall(rb'/Type\s*/Page[^s]', open(p, 'rb').read())); os.remove(h); os.remove(p)
        if n != 1: out.append(f'{k} page {i + 1}: {n} pages')
    return out
with ThreadPoolExecutor(8) as x: R = sum(x.map(one, sorted(glob.glob(os.path.join(D, 'chapters', '*.html')))), [])
print('\n'.join(R) or 'every page fits')
