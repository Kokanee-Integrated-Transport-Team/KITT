"""n1.py <set> <id> [page or -] [trace s] [p]: one run in Node; page may be a patched copy"""
import sys,json,subprocess
sys.dont_write_bytecode=True
import lists
x=next(x for x in lists.jobs(sys.argv[1]) if x['j']['id']==sys.argv[2]); a=sys.argv[3:]
if a and a[0]!='-': x['page']=a[0]
if len(a)>1: x['trace']=float(a[1])
if len(a)>2: x['tracep']=1
json.dump(x,open('node/one.json','w'))
js="""import {Worker} from 'worker_threads';import fs from 'fs';const x=JSON.parse(fs.readFileSync('node/one.json'));const w=new Worker(new URL('file:///'+process.cwd().replace(/\\\\/g,'/')+'/node/worker.mjs'),{workerData:{dir:process.cwd().replace(/\\\\/g,'/')+'/'}});w.on('message',o=>{for(const r of o){for(const l of r.tr||[])console.log(l);delete r.tr;console.log(JSON.stringify(r).slice(0,3000))}process.exit()});w.postMessage({x,jobs:[x.j]});"""
open('node/one.mjs','w').write(js)
r=subprocess.run(['C:/Users/Matthew/Ron/tools/node/node.exe','node/one.mjs'],capture_output=True,text=True,timeout=95); print(r.stdout+r.stderr[-800:])
