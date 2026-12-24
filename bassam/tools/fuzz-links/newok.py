import json,sys
a=json.load(open(sys.argv[1]));b=json.load(open(sys.argv[2])); n=0; lost=0
dupb={("mains","psu"),("psu","csb1"),("csb1","track"),("mega","lamp")}
for x,y in zip(a,b):
    for i,nm in ((2,"link"),(3,"wire")):
        if not isinstance(x[i],list): continue
        ys=[tuple(r) for r in y[i]]
        for r in x[i]:
            if r[2]=="OK" and tuple(r) not in ys:
                n+=1
                if n<=int(sys.argv[3]): print(nm,x[0],r,[q[1:] for q in y[i] if q[0]==r[0]],"\n    ",x[1])
        if nm=="wire":
            for r in y[i]:
                if r[2] in("FAIL","WARN") and r not in x[i]:
                    d=any((l[0],l[1]) in dupb for l in x[1]); lost+=1
                    if not d: print("LOST no dup",x[0],r,x[1])
print("new ok",n,"lost wire FAIL/WARN",lost)
