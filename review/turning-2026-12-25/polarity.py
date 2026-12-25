# Rail polarity check of the planned track (paper only). Sections and joints from the map page.
# A joint of end to start keeps left rail = left rail; end to end or start to start swaps it.
J={'N1e':['L1s','L3s'],'N2e':['L2s','L3e'],'WWs':['L1e','L2e'],'WWe':['WAs'],'WAe':['WTs','WQs'],'WXs':['WTe','WQe'],'WXe':['WEs'],'WEe':['N2s','E1s'],'E1e':['CMs'],'CMe':['E2s'],'E2e':['NWs'],'NWe':['S1s'],
'S1e':['WLOWs','ARRSs'],'WLOWe':['WCs','WBs'],'WJs':['WCe','WBe'],'WJe':['WTOPs','WYEe'],'N1s':['WTOPe','NAe'],'NBe':['NAs','WYEs'],'ARRSe':['SMs','SSs'],'UTs':['SMe','SSe'],'UTe':['NMs','NSs'],'NBs':['NMe','NSe']}
L=dict(WW=128,WA=14,WT=64,WQ=69,WX=43,WE=86,N2=113,L1=57,L2=57,L3=71,N1=117,E1=66,CM=54,E2=2,NW=54,S1=315,WLOW=36,WC=88,WB=95,WJ=6,WTOP=79,WYE=79,ARRS=246,SM=272,SS=285,UT=149,NM=283,NS=295,NB=65,NA=80)
def conflicts(gaps):
    E=[(a[:-1],b[:-1],a[-1]==b[-1]) for a,bs in J.items() for b in bs if (a,b) not in gaps]; col={}; bad=[]
    for r in L:
        if r in col: continue
        col[r]=0; Q=[r]
        while Q:
            x=Q.pop()
            for a,b,s in E:
                for u,v in ((a,b),(b,a)):
                    if u==x:
                        c=col[u]^s
                        if v not in col: col[v]=c; Q.append(v)
                        elif col[v]!=c and (a,b) not in bad: bad.append((a,b))
    return bad
def district(gaps,start):
    seen={start}; Q=[start]
    while Q:
        x=Q.pop()
        for a,bs in J.items():
            for b in bs:
                if (a,b) in gaps: continue
                for u,v in ((a[:-1],b[:-1]),(b[:-1],a[:-1])):
                    if u==x and v not in seen: seen.add(v); Q.append(v)
    return seen
m=lambda S:sum(L[s] for s in S)/36.1
print('no gaps, conflicts at:',conflicts(set()))
PORT={('NBe','NAs'),('NBe','WYEs'),('S1e','ARRSs')}; WIN={('WWs','L1e'),('WWs','L2e'),('WEe','N2s'),('WEe','E1s')}
for n,g in (('Port Line cut off',PORT),('Windermere cut off',WIN),('both',PORT|WIN)): print(n,'-> conflicts left:',conflicts(g))
P=district(PORT|WIN,'NB'); W=district(PORT|WIN,'WE'); print('Port district',sorted(P),round(m(P),1),'m of track; shortest way through',round(m(['NB','NM','UT','SM','ARRS']),1),'m'); print('Windermere district',sorted(W),round(m(W),1),'m; shortest way through',round(m(['WW','WA','WT','WX','WE']),1),'m')
