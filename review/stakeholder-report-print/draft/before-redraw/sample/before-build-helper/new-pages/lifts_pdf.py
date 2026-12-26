import io,os,re,subprocess,tempfile
D=r'C:\Users\Matthew\Ron\out-2026-12-24\report\draft'; css=io.open(D+r'\ff.css',encoding='utf-8').read()+re.search(r"CSS = '''(.*?)'''",io.open(D+r'\..\build.py',encoding='utf-8').read(),re.S)[1]
b=io.open(D+r'\new-pages\43-lifts.html',encoding='utf-8').read(); t=D+r'\_lifts.html'; o=r'C:\Users\Matthew\Ron\out-2026-12-24\KITT-lift-and-hatch-drawings-2026-12-25.pdf'
io.open(t,'w',encoding='utf-8').write(f'<!DOCTYPE html><html><head><meta charset="utf-8"><title>KITT lift and hatch drawings</title><style>{css}</style></head><body>{b}</body></html>')
subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless=new','--no-pdf-header-footer','--virtual-time-budget=15000','--user-data-dir='+os.path.join(tempfile.gettempdir(),'kitt-lifts'),'--print-to-pdf='+o,'file:///'+t.replace('\\','/')],timeout=60,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); os.remove(t); print(os.path.getsize(o))
