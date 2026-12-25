# Print version of the stakeholder report: joins chapters/*.html in name order into report.html, then Edge makes report.pdf.
import glob, io, os, re, subprocess, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__))
CSS = '''
@page{size:8.5in 11in;margin:.8in .75in .8in 1.05in;@bottom-right{content:counter(page);font:10pt D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#6c6d6f}@bottom-left{content:"KITT stakeholder report. Draft.";font:9pt D-DIN,Bahnschrift,"Segoe UI",sans-serif;color:#6c6d6f}}
@page wide{size:11in 8.5in;margin:.7in .5in .5in .5in}
*{box-sizing:border-box}body{margin:0;color:#2f3034;font:11pt/1.42 D-DIN,Bahnschrift,"Segoe UI",Arial,sans-serif}
section{break-after:page}.wide{page:wide;height:7.2in;display:flex;align-items:center;justify-content:center}.wide img{max-width:10in;max-height:7.15in;display:block}
h1{font-size:23pt;font-weight:400;text-transform:uppercase;color:#6c6d6f;margin:0 0 .12in;line-height:1.1}h2{font-size:12.5pt;font-weight:600;margin:.17in 0 .04in}p{margin:0 0 .07in}.lead{font-size:12.5pt}
ul{margin:.02in 0 .06in;padding-left:.2in}li{margin:.025in 0}table{border-collapse:collapse;width:100%;margin:.05in 0 .09in;font-size:10.5pt}th,td{text-align:left;padding:.045in .08in;border-top:1px solid #d9dade;vertical-align:top}th{border-top:0;color:#6c6d6f;font-weight:600}
.tight{font-size:10.6pt;line-height:1.36}.tight h2{margin-top:.13in}.tight .lead{font-size:12pt}.tight th,.tight td{padding:.036in .08in}.tight table{font-size:10.2pt}.note{color:#6c6d6f;font-size:10pt;margin-top:.12in}'''
body = ''.join(io.open(f, encoding='utf-8').read() for f in sorted(glob.glob(os.path.join(D, 'chapters', '*.html'))))
io.open(os.path.join(D, 'report.html'), 'w', encoding='utf-8', newline='\n').write('<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>KITT stakeholder report</title><style>' + CSS + '</style></head><body>' + body + '</body></html>')
for b in re.findall(r'src="([^"]+)"', body):
    assert os.path.exists(os.path.join(D, b)), b
edge = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
pdf = os.path.join(D, 'report.pdf')
if os.path.exists(pdf): os.remove(pdf)
subprocess.run([edge, '--headless=new', '--no-pdf-header-footer', '--user-data-dir=' + os.path.join(tempfile.gettempdir(), 'kitt-edge-pdf'), '--print-to-pdf=' + pdf, 'file:///' + os.path.join(D, 'report.html').replace('\\', '/')], timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
b = open(pdf, 'rb').read(); print('report.pdf', len(b) // 1024, 'KB', len(re.findall(rb'/Type\s*/Page[^s]', b)), 'pages')
