"""geo2.py [page]: continuity of every link and turn, for all combinations of the new pieces"""
import sys,io,json; B='C:/Users/Matthew/Ron/out-2026-12-24/layout-study/'; sys.path[:0]=[B,B+'dev']
import variants; from probe import probe
from concurrent.futures import ThreadPoolExecutor
h=variants.patched(io.open(sys.argv[1] if len(sys.argv)>1 else B+'base_today.html',encoding='utf-8',newline='').read()); js=io.open(B+'turn/geo2.js',encoding='utf-8').read(); i=h.index('<script>')
S=[([],['TB'],0),([],['TB','TS'],1),([],['TS'],0),([],['S2','TB','TS'],1),([],['S2','CO','TS'],0),(['WQ','WB','NS','SS','CR','NL'],['TB','TS'],0)]
def go(s): return probe(h[:i]+'<script>window.KITT_VAR=%s;window.ERRS=[];addEventListener("error",e=>ERRS.push(e.message+" "+e.lineno+":"+e.colno))</script>'%json.dumps(dict(gone=s[0],add=s[1],lt=s[2]))+h[i:],js,90)
with ThreadPoolExecutor(3) as e:
    for s,r in zip(S,e.map(go,S)): print('=====',s); print(r[:3500])
