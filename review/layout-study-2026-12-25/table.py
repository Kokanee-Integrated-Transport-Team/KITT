"""table.py <runlist.json> <results.jsonl ...> [--out table] [--round coarse] [--pick 8]: one row for every layout x phase x loading x unloading.
Writes <out>.csv, <out>.json, <out>.html (chart: price against waiting time and delivery time, and the short table). --pick N writes the fine round into runlist.json: the best layouts of every arrangement on the price/waiting front, at least N layouts.
Standing = seconds a beer stood because ANOTHER TRAIN was in the way: freight, passenger or the other beer train (or because a plan was waiting for one). The columns ending in _long count only freight and passenger trains (and waiting for a plan).
m_h_fr, m_h_pa = metres of track the long trains run in an hour. laps_h counts only laps through the wellness room, so it is near 0 with TB or CO, where the long trains stay out of that room: compare metres.
no_way = orders that no train can ever carry out in that layout and direction mix (exact, from the safe places of the planner). On the final page it is always 0: beer trains may reverse where they stand there, so the check is switched off and such an order would count as not delivered. sw_ = only the runs in which the two long trains run the same way; every layout can do those."""
import json,sys,os,csv,html,collections
D=os.path.dirname(os.path.abspath(__file__))+'/'; sys.path.insert(0,D)
from mkrunlist import canon,cid,key,subsets,LOAD,UN,M3
PC={'WQ':'passing_A','WB':'double_C','NS':'office_north','SS':'office_south','CR':'siding_creston','NL':'siding_nelson','S2':'siding_kitchen_south','TB':'turn_TB','TS':'turn_TS','CO':'cutoff_long'}; UP={'b':'unload_B','c':'unload_C','d':'unload_D','n':'unload_Nelson'}
def price(P,l,ph,load,act):
    """report total of the phase, minus what is left out, plus what is added (rule of prices.json)"""
    tot={k:P['base_per_phase'][str(ph)]['report_total'][k] for k in('low','mid','high')}; pc=P['pieces']; have=set()
    r={'WQ'}|({'WB'} if ph>1 else set())|({'NS','SS'} if ph>2 else set())|({'CR'} if load!='A' else set())|({'NL'} if 'n' in act else set())
    have={PC[s] for s in r if s not in l['gone']}|{PC[a] for a in l['add'] if ph>=pc[PC[a]]['first_phase']}|{UP[u] for u in act}|({'load_second_place'} if load=='both' else set())
    for k,v in pc.items():
        if v['first_phase']>ph: continue
        s=(1 if k in have else 0)-(1 if v['in_report_total'] else 0)
        for q in tot: tot[q]+=s*v['total'][q]
    if ph==1 and 'WQ' in l['gone']:
        for q in tot: tot[q]+=pc['passing_A']['already_bought'][q]
    return {k:round(v) for k,v in tot.items()}
def pct(v,q):
    v=sorted(v); return None if not v else v[min(len(v)-1,int(q*(len(v)-1)+.5))]
def main():
    av=sys.argv[1:]; o={}
    for f in ('--out','--round','--pick'):
        if f in av: i=av.index(f); o[f[2:]]=av[i+1]; del av[i:i+2]
    rl=json.load(open(av[0])); out=o.get('out','table'); P=json.load(open(D+'prices.json')) if os.path.exists(D+'prices.json') else None
    R=collections.defaultdict(list); spec=[]; seen=set()
    for f in av[1:]:
        for q in open(f,encoding='utf-8'):
            try: r=json.loads(q)
            except ValueError: continue
            if r['id'] in seen or 'exc' in r: continue
            seen.add(r['id']); k=r['id'].split('|')
            if len(k)>7: spec.append((k,r)); continue
            R[(k[0],int(k[1]),k[2],k[3],k[4])].append((k[5],r))
    L={l['id']:l for l in rl['layouts']}; rows=[]
    def cell(l,ph,load,act):
        g,a=canon(l,ph,load,act); c=cid(g,a); x=[]
        for to in act: x+=[(to,m,r) for m,r in R.get((c,ph,load,key(act,to,ph),to),[])]
        return c,x
    def stat(x):
        nw=sum(r['dead']=='no way' for _,_,r in x); n=[r for _,_,r in x if r['dead'] not in('no safe places','no free placing','no way')]; d=[r['b'] for r in n if r['b'].get('total')]; T=sum(r['T'] for r in n) or 1; g=[r['b'].get('slong',0) for r in n]
        s=[max(0,r['b'].get('stand',0)-r['b'].get('by',{}).get('start',0)) for r in n]
        q={'beers':len(n),'at_0':round(100*sum(v<1 for v in s)/len(s)) if s else None,'to_60':round(100*sum(v<=60 for v in s)/len(s)) if s else None,'mean_wait':round(sum(s)/len(s),1) if s else None,'longest_wait':max(s,default=None),'at_0_long':round(100*sum(v<1 for v in g)/len(g)) if g else None,'mean_wait_long':round(sum(g)/len(g),1) if g else None,
           'mean_del':round(sum(b['total'] for b in d)/len(d)/60,2) if d else None,'median':None if not d else round(pct([b['total'] for b in d],.5)/60,2),'p90':None if not d else round(pct([b['total'] for b in d],.9)/60,2),'worst':None if not d else round(max(b['total'] for b in d)/60,2),
           'no_way':nw,'undelivered':len(n)-len(d),'deadlocks':sum(r['dead'].startswith('all still') for r in n),'red':sum(r['red'] for r in n),'touch':sum(r['touch'] for r in n),'fallback':sum(1 for r in n if r.get('fb'))}
        for t in('fr','pa'): q['laps_h_'+t]=round(3600*sum(r['laps'].get(t,0) for r in n)/T,1); q['m_h_'+t]=round(3600*sum(r.get('dist',{}).get(t,0) for r in n)/T)
        return q
    study=[L[i] for i in rl.get('study',L)]
    for l in study:
        for ph in (1,2,3):
            for load in LOAD[ph]:
                for act in subsets(UN[ph]):
                    c,x=cell(l,ph,load,act)
                    if not x or any(not any(t==u for t,_,_ in x) for u in act): continue
                    mix=sorted({m for _,m,_ in x}); no={m for _,m,r in x if r['dead'] in('no safe places','no free placing')}; q=stat(x)
                    row=dict(layout=l['id'],phase=ph,load=load,unload=act,run_as=c,mixes_possible='%d of %d'%(len(mix)-len(no),len(mix)),**q)
                    if ph==3:
                        y=stat([z for z in x if z[1][2]==z[1][3]]); w=stat([z for z in x if z[1][2]!=z[1][3]]); row.update({'sw_'+k:v for k,v in y.items()}); row.update(against_mean_wait=w['mean_wait'],against_at_0=w['at_0'])
                    ct=[r['b']['total'] for t,_,r in x if t=='n' and r.get('b') and r['b'].get('total') and r['b'].get('lp') in('CR','CM') and r['b']['hist'][0]==[1,0]]; row['creston_turn_s']=min(ct) if ct else None; row['creston_turn_share']=round(100*len([v for v in ct if v<=min(ct)+15])/max(1,sum(t=='n' for t,_,r in x if r.get('b')))) if ct else None
                    if P: p=price(P,l,ph,load,act); row.update(price_low=p['low'],price=p['mid'],price_high=p['high'])
                    rows.append(row)
    wt=[r['b'].get('total') for k,r in spec if 'cr' in k[7:] and r.get('b')]; tn=[('%s, %s, %s, %s'%(k[0],k[-1],k[5],'clockwise to counter-clockwise' if r.get('from')!='<' else 'counter-clockwise to clockwise'),r.get('turnT'),'+'.join(r.get('over',[]))+' '+r['dead'][:60]) for k,r in spec if any(z.startswith('turn=') for z in k)]
    bs=collections.defaultdict(list)
    for k,r in spec:
        if r.get('bb'): bs['|'.join(k[:4])]+=[b.get('total') for b in r['bb']]+[None]*r.get('missing',0)
    extra=dict(windermere_turn_s=wt,turn_at_wye=tn,four_at_once={k:dict(beers=len(v),median=round(pct([x for x in v if x],.5)/60,1),p90=round(pct([x for x in v if x],.9)/60,1),worst=round(max(x for x in v if x)/60,1),undelivered=v.count(None)) for k,v in bs.items() if any(v)})
    G=collections.defaultdict(list)
    for k,r in spec:
        z=[x for x in k if x.startswith('turn=')]
        if z and r['dead'] in('turn not taken','not on'): continue   # a beer train that has already reversed by itself cannot be asked to turn that way
        if z: G['%s | %s | %s'%(k[0].replace(' lt',''),'long train (needs the two reversing districts)' if z[0][5:] in('fr','pa') else 'beer train','clockwise to counter-clockwise' if r.get('from')!='<' else 'counter-clockwise to clockwise')].append(r.get('turnT'))
    extra['turning']={g:dict(tried=len(v),turned=sum(x is not None for x in v),median_s=pct([x for x in v if x is not None],.5),longest_s=max([x for x in v if x is not None],default=None)) for g,v in sorted(G.items())}
    if not rows: print('no complete arrangement yet'); return
    json.dump(dict(rows=rows,extra=extra),open(out+'.json','w'),indent=0); K=list(dict.fromkeys(k for r in rows for k in r))
    with open(out+'.csv','w',newline='',encoding='utf-8') as f: w=csv.DictWriter(f,K); w.writeheader(); w.writerows(rows)
    if P: page(rows,extra,out)
    print(len(rows),'rows,',len(seen),'runs; red',sum(r['red'] for v in R.values() for _,r in v),'touch',sum(r['touch'] for v in R.values() for _,r in v),'all still',sum(r['dead'].startswith('all still') for v in R.values() for _,r in v),'late',sum(1 for v in R.values() for _,r in v if r.get('late')),'fallback used in',sum(1 for v in R.values() for _,r in v if r.get('fb')),'| Windermere Turn',wt[:3],'| four at once',len(extra['four_at_once']))
    if 'pick' in o: pick(rl,rows,int(o['pick']),av[0])
def limited(r,p=''):
    """a layout that cannot deliver every order, or cannot run every mix of directions, is not compared as if it could"""
    m=r['mixes_possible'].split(' of '); return bool(r[p+'undelivered'] or r[p+'no_way'] or not p and m[0]!=m[1])
def front(rows,x='price',y='mean_wait'):
    b=1e9; f=[]; p='sw_' if y.startswith('sw_') else ''
    for r in sorted((r for r in rows if r.get(y) is not None),key=lambda r:(r[x],r[y])):
        if r[y]<b-1e-9 and not limited(r,p): f.append(r); b=r[y]
    return f
def pick(rl,rows,N,path):
    """fine round: per phase the layouts that are most often on the price/waiting front, with all their arrangements"""
    from mkrunlist import cells,count
    A=collections.defaultdict(list)
    for r in rows: A[(r['phase'],r['load'],r['unload'])].append(r)
    votes={1:collections.Counter(),2:collections.Counter(),3:collections.Counter()}
    for (ph,_,_),v in A.items():
        for m in('mean_wait','mean_del','sw_mean_wait','sw_mean_del'):
            for r in front(v,y=m): votes[ph][r['layout']]+=1
    best={ph:{'base','base plus S2','base plus TB'}|({'base plus TS','base plus TB+TS'} if ph==3 else set())|{l for l,_ in c.most_common(N)} for ph,c in votes.items()}; L=[l for l in rl['layouts'] if l['id'] in set(rl['study'])]
    c,U=cells(L,M3,list(range(101,105)),list(range(101,117)),list(range(101,125)),arr=lambda l,ph,load,act:l['id'] in best[ph])
    ids={(q['layout'],q['phase']) for q in c}
    for l in L:
        for ph in (1,2,3):
            if l['id'] in best[ph]:
                g,a=canon(l,ph,'both' if ph>1 else 'A',UN[ph]); w=cid(g,a)
                if (w,ph) not in ids: continue
                if ph==3: c+=[dict(layout=w,phase=3,load=x,act='bcdn',to='*',mixes=['><><','>><<','>>>>','<<<<'],seeds=[101,102],burst=4) for x in LOAD[3] if x!='A' or not {'CR','NL'}&set(l['gone'])]; c+=[dict(layout=w,phase=3,load='both',act='bcdn',to='b',mixes=['>>>>'],seeds=[101],turn=t) for t in('b2','pa')]
                if ph<3: c.append(dict(layout=w,phase=ph,load='A',act='b',to='b',mixes=['>'],seeds=[101],cr=1))
    q=[];s=set()
    for x in c:
        k=json.dumps(x,sort_keys=True)
        if k not in s: s.add(k); q.append(x)
    have={l['id'] for l in rl['layouts']}; rl['layouts']+=[v for k,v in U.items() if k not in have]; rl['rounds']['fine']=dict(cells=q); json.dump(rl,open(path,'w'),indent=0)
    print('fine round:',{p:sorted(b) for p,b in best.items()},'runs',count(q))
def page(rows,extra,out):
    d=[{k:r[k] for k in('layout','phase','load','unload','price','price_low','price_high','at_0','mean_wait','longest_wait','mean_del','median','p90','worst','beers','undelivered','laps_h_fr','laps_h_pa','m_h_fr','m_h_pa','mixes_possible','at_0_long','mean_wait_long','no_way')+tuple(k for k in r if k.startswith('sw_'))} for r in rows]
    io=open(out+'.html','w',encoding='utf-8'); io.write(PAGE.replace('@@DATA',json.dumps(d))); io.close()
PAGE=r"""<!DOCTYPE html><html lang="en-CA"><head><meta charset="utf-8"><title>KITT layouts: price and waiting time</title><meta name="viewport" content="width=device-width,initial-scale=1"><style>
body{margin:0;padding:20px 3vw;background:#fff;color:#4a4b4e;font:400 16px/1.45 D-DIN,Bahnschrift,"Segoe UI",sans-serif}h1{font-weight:400;font-size:26px;margin:0 0 4px}p{margin:4px 0 12px;max-width:80ch}.f{display:flex;flex-wrap:wrap;gap:8px 18px;margin:12px 0}label{display:flex;gap:6px;align-items:center}select{font:inherit;padding:5px 8px;border:1px solid #8f9094;border-radius:3px;background:#fff}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,520px),1fr));gap:20px}svg{width:100%;height:auto;display:block}h2{font-weight:400;font-size:17px;margin:8px 0}.ax{stroke:#c9cacd;fill:none}td,th{white-space:nowrap}.gr{stroke:#ececee}text{font-size:12px;fill:#6c6d6f}.fr{fill:none;stroke:#0000dd;stroke-width:1.5;stroke-dasharray:4 3}circle{fill:#fff;stroke:#6c6d6f;stroke-width:2}circle.s{fill:#6c6d6f}circle.x{stroke-width:1;stroke:#a9aaae}circle.x.s{fill:#c9cacd}circle.o{stroke:#0000dd}circle.o.s{fill:#0000dd}text.l{fill:#2b2c30}
table{border-collapse:collapse;width:100%;font-size:14.5px;margin-top:14px}th,td{text-align:right;padding:6px 8px;border-top:1px solid #dadadb;font-weight:400}th:first-child,td:first-child{text-align:left}th{color:#6c6d6f;vertical-align:bottom;white-space:normal}tr.o td{color:#0000dd}.w{overflow-x:auto}</style></head><body>
<h1>Layouts: price and waiting time of the beer</h1><p>Each dot is one layout. Lower left is better. Blue dots: no cheaper layout waits less. Filled dots have new track: the kitchen south siding, turn-back legs TB or TS, or the long cut-off.</p><p>Small dots with a thin line: this layout cannot run every mix of directions, or cannot deliver every order. Its numbers come from the easier runs only, so it never gets a blue dot.</p><p id="inc"></p>
<div class="f"><label>Phase <select id="ph"></select></label><label>Loading <select id="lo"></select></label><label>Unloading <select id="un"></select></label><label>New track <select id="nt"></select></label><label id="dl">Freight and passenger trains <select id="di"><option value="">run in every possible mix of directions</option><option value="sw_">run the same way</option></select></label></div>
<div class="two"><div><h2>Mean time a beer stands because of another train</h2><svg id="a" viewBox="0 0 560 360"></svg></div><div><h2>Mean delivery time</h2><svg id="b" viewBox="0 0 560 360"></svg></div></div><div class="w"><table><thead><tr><th>Layout<th>Price, middle<th>Low to high<th>Beers that never stood<th>Never behind freight or passenger<th>Mean stand<th>Longest stand<th>Delivery, middle<th>90 percent within<th>Worst<th>Not delivered in 60 min<th>Orders no train can reach<th>FREIGHT-01 metres/h<th>PASS-01 metres/h<th>Direction mixes possible<th>Beers</tr></thead><tbody id="t"></tbody></table></div>
<script>const D=@@DATA,$=i=>document.getElementById(i),N={b:'B',c:'C',d:'D',n:'Nelson'},SN={WQ:'bypass at A',WB:'siding at C',NS:'north office siding',SS:'south office siding',CR:'Creston siding',NL:'Nelson siding'},AN={S2:'kitchen south siding',TB:'TB',TS:'TS',CO:'long cut-off'},ad=l=>(l.split(' plus ')[1]||'').split('+').filter(Boolean),nm=l=>{const p=ad(l),b=l.split(' plus ')[0];return(b==='base'?'All sidings of today':b==='all sidings out'?'No sidings':'Without '+b.slice(3).split('+').map(c=>SN[c]).join(', '))+(p.length?', with '+p.map(c=>AN[c]).join(', '):'')},un=s=>[...s].map(c=>N[c]).join(', '),u=(a,k)=>[...new Set(a.map(r=>r[k]))],opt=(e,v,f=x=>x)=>{const o=e.value;e.innerHTML=v.map(x=>`<option value="${x}">${f(x)}</option>`).join('');if(v.map(String).includes(o))e.value=o},m=s=>s==null?'':s>=60?Math.floor(s/60)+' min '+Math.round(s%60)+' s':Math.round(s)+' s',mn=x=>x==null?'':x.toFixed(1)+' min',$$=x=>'$'+(Math.round(x/10)*10).toLocaleString('en-CA');
const lim=r=>{const m=r.mixes_possible.split(' of ');return r.undelivered||r.no_way||!$('di').value&&m[0]!==m[1]};function front(R,k){let b=1e9;const f=[];for(const r of [...R].sort((a,b)=>a.price-b.price||a[k]-b[k]))if(r[k]!=null&&r[k]<b&&!lim(r)){f.push(r);b=r[k]}return f}
function plot(id,R,k,f){const F=front(R,k),S=$(id),x0=Math.min(...R.map(r=>r.price)),x1=Math.max(...R.map(r=>r.price)),p=Math.max(200,(x1-x0)*.08),X=v=>56+(v-x0+p)/(x1-x0+2*p)*484,ym=Math.max(1,...R.map(r=>r[k]||0))*1.12,Y=v=>318-v/ym*290;let h='';for(let i=0;i<=4;i++){const v=ym*i/4;h+=`<path class="gr" d="M56 ${Y(v)}H540"/><text x="50" y="${Y(v)+4}" text-anchor="end">${f(v)}</text>`}const st=(x1-x0)>3000?1000:500;for(let v=Math.ceil((x0-p)/st)*st;v<=x1+p;v+=st)h+=`<text x="${X(v)}" y="336" text-anchor="middle">${$$(v)}</text>`;h+=`<path class="ax" d="M56 28V318H540"/><text x="300" y="355" text-anchor="middle">Price of the layout, middle figure</text><path class="fr" d="${F.map((r,i)=>(i?'L':'M')+X(r.price)+' '+Y(r[k])).join('')}"/>`;for(const r of R)if(r[k]!=null)h+=`<circle class="${F.includes(r)?'o':lim(r)?'x':''} ${ad(r.layout).length?'s':''}" cx="${X(r.price)}" cy="${Y(r[k])}" r="${lim(r)?3.5:5}"><title>${nm(r.layout)}: ${$$(r.price)}, ${f(r[k])}</title></circle>`;
 const used=[];for(const r of F){let x=X(r.price)+9,y=Y(r[k])-8,a='start';if(x>400){x-=18;a='end'}while(used.some(q=>Math.abs(q[1]-y)<13&&Math.abs(q[0]-x)<190))y-=13;used.push([x,y]);h+=`<text class="l" x="${x}" y="${y}" text-anchor="${a}">${nm(r.layout)}</text>`}S.innerHTML=h}
function draw(){const A=D.filter(r=>r.phase==$('ph').value);opt($('lo'),u(A,'load'),x=>x=='both'?'A and Creston':x);const B=A.filter(r=>r.load==$('lo').value);opt($('un'),u(B,'unload'),un);const BB=B.filter(r=>r.unload==$('un').value);opt($('nt'),['*',...u(BB.map(r=>({k:ad(r.layout).join('+')||'-'})),'k')],x=>x==='*'?'all layouts':x==='-'?'none':x.split('+').map(c=>AN[c]).join(', '));const nt=$('nt').value,seen=new Set,dw=$('di').value,R=BB.filter(r=>nt==='*'||(ad(r.layout).join('+')||'-')===nt).map(r=>{if(!dw)return r;const q={...r};for(const k in r)if(k.startsWith(dw))q[k.slice(3)]=r[k];return q}).filter(r=>{const k=[r.price,r.mean_wait,r.mean_del,r.beers,r.no_way].join();return seen.has(k)?0:seen.add(k)});$('dl').style.display=$('ph').value>2?'':'none';$('inc').textContent=$('lo').value==='both'?'Two loading places: the second fridge and its lift have no price in the project records, so these prices are too low by that amount.':'';plot('a',R,'mean_wait',v=>Math.round(v)+' s');plot('b',R,'mean_del',v=>v.toFixed(1)+' min');const F=front(R,'mean_wait');$('t').innerHTML=[...R].sort((a,b)=>a.price-b.price).map(r=>`<tr class="${F.includes(r)?'o':''}"><td>${nm(r.layout)}<td>${$$(r.price)}<td>${$$(r.price_low)} to ${$$(r.price_high)}<td>${r.at_0==null?'':r.at_0+' %'}<td>${r.at_0_long==null?'':r.at_0_long+' %'}<td>${m(r.mean_wait)}<td>${m(r.longest_wait)}<td>${mn(r.median)}<td>${mn(r.p90)}<td>${mn(r.worst)}<td>${r.undelivered}<td>${r.no_way}<td>${r.m_h_fr}<td>${r.phase>2?r.m_h_pa:''}<td>${r.mixes_possible}<td>${r.beers}</tr>`).join('')}
opt($('ph'),u(D,'phase').sort());$('ph').value=Math.max(...u(D,'phase'));draw();for(const i of['ph','lo','un','nt','di'])$(i).addEventListener('change',draw)</script></body></html>"""
if __name__=='__main__': main()
