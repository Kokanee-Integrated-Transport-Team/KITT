# Saves everything Sunday's Ron needs to the coordination clone: report sources, studies, diary. Scans for private data first and leaves out what it finds. No git here.
import os,re,shutil,sys,io
O='C:/Users/Matthew/Ron/out-2026-12-24/'; B='C:/Users/Matthew/Ron/KITT-coordination/review/stakeholder-report-print/'
OKX=('.md','.html','.py','.js','.mjs','.json','.css','.svg','.png','.csv','.ps1','.sh','.toml','.txt'); MAXB=3_000_000
REST=re.compile(rb'order (?:no|number|#)\.?:? ?#?\d{5,}|\b\d{4}[ -]\d{4}[ -]\d{4}[ -]\d{4}\b|gh[pousr]_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9-]{20,}',re.I)
MAIL=re.compile(rb'[A-Za-z0-9._%+-]{1,40}@(?!anthropic|users\.noreply|sarap422|\d)[A-Za-z0-9-]{1,40}\.[A-Za-z]{2,10}')
URI=re.compile(rb'data:[a-z/+0-9-]+;base64,[A-Za-z0-9+/=]+')
def bad(c):
    c=URI.sub(b'',c); i=c.find(b'@')
    while i>=0:   # look only around each @
        m=MAIL.search(c[max(0,i-41):i+60])
        if m: return m
        i=c.find(b'@',i+1)
    return REST.search(c)
SKIPD={'previews','runs','raw','before','before-redraw','old-page','laps','rest','dev','tools','__pycache__','node_modules','check2','logs','tmp','old'} - {'before-redraw'}
S=[('report/draft','draft',None),('report/build.py','build.py',None)]
for d in ('layout-study','optimization','dispatcher-training','map-95','map-dispatch','map-next','map-p1-opposing','arms-design','lift-design','stop-design','backing-design','turning','hatch-review','options','hardware-check','brewery','signal-parts','how-examples','how-pages','beer-rush','math-pages'): S.append((d,'study/'+d,None))
S+= [('resume.md','study/diary.md',None),('busy-pages.json','study/busy-pages.json',None),('BUY-LIST-phase-1-and-test-table.md','study/buy-list.md',None),('handover/HANDOVER.md','HANDOVER.md',None),('handover/host-preferences.md','host-preferences.md',None),('handover/STATE.md','STATE.md',None),('handover/sync_to_branch.py','study/sync_to_branch.py',None)]
n=b=0; left=[]; found=[]
def one(a,z):
    global n,b
    s=os.path.getsize(a); x=os.path.splitext(a)[1].lower()
    if x not in OKX: return
    if s>(5_000_000 if '/draft/flat/' in z else MAXB): left.append((a.replace(O,''),s)); return
    c=open(a,'rb').read()
    if x!='.png':
        m=bad(c)
        if m: found.append((a.replace(O,''),m[0][:60])); return
    if '/study/' in z and x=='.json' and s>400_000 or x=='.html' and '/study/' in z and s>400_000: left.append((a.replace(O,''),s)); return
    if os.path.exists(z) and open(z,'rb').read()==c: return
    os.makedirs(os.path.dirname(z),exist_ok=True); shutil.copyfile(a,z); n+=1; b+=s
for a,z,_ in S:
    a=O+a; z=B+z
    if os.path.isfile(a): one(a,z); continue
    for r,ds,fs in os.walk(a):
        ds[:]=[d for d in ds if d.lower() not in SKIPD and not d.startswith(('u0','tmp','kitt-edge'))]
        for f in fs:
            if f.startswith(('zz-','report-draft')): continue
            p=os.path.join(r,f).replace('\\','/'); one(p,z+p[len(a):])
print('copied',n,'files',b//1024,'KB'); print('too big, left here:',[(f,s//1024) for f,s in left][:25]); print('PRIVATE DATA FOUND, left out:',found)
