import os,re,uuid,sys
from design import *
here=os.path.dirname(os.path.abspath(__file__))
SY=os.path.join(os.environ["LOCALAPPDATA"],"Programs","KiCad","10.0","share","kicad","symbols")
NS=uuid.UUID("5b0f5f0e-1f1a-4c3e-9b0a-2b1f5d0c0001"); U=lambda s:str(uuid.uuid5(NS,s)); ROOT=U("root")
cache={}
def block(txt,name):
    i=txt.index('(symbol "%s"'%name); d=0; q=False; j=i
    while True:
        c=txt[j]
        if c=='"' and txt[j-1]!='\\': q=not q
        elif not q: d+=(c=='(')-(c==')')
        j+=1
        if d==0: return txt[i:j]
SRC={"Conn_01x09":("Connector_Generic",None),"Conn_01x06":("Connector_Generic",None),"Conn_01x03":("Connector_Generic",None),"Conn_01x02":("Connector_Generic",None),
 "AO3401A":("Transistor_FET","TP0610T"),"74AHCT1G125":("74xGxx","74LVC1G125"),"PWR_FLAG":("power",None)}
libs={}; proj=[]
def get(sym):
    if sym in libs: return libs[sym]
    lib,base=SRC.get(sym,("Device",None)); t=cache.setdefault(lib,open(os.path.join(SY,lib+".kicad_sym"),encoding="utf8").read())
    b=block(t,base or sym)
    if base: b=b.replace('"%s'%base,'"%s'%sym); proj.append(b); lib="kitt"
    pins=[(m[4],float(m[1]),float(m[2]),int(float(m[3]))) for m in re.finditer(r'\(pin \w+ \w+\s*\(at ([-\d.]+) ([-\d.]+) ([-\d.]+)\).*?\(number "([^"]+)"',b,re.S)]
    libs[sym]=(lib,b.replace('(symbol "%s"'%sym,'(symbol "%s:%s"'%(lib,sym),1),pins); return libs[sym]
out=[]
def eff(h=1.27,j=""): return '(effects (font (size %g %g))%s)'%(h,h," (justify %s)"%j if j else "")
def place(ref,sym,val,fp,x,y,rot,nets,who="",lcsc=""):
    lib,_,pins=get(sym); horiz=rot==90; ext=max([abs(p[2] if not horiz else p[1]) for p in pins]+[0])
    conn=sym.startswith("Conn"); dy=-(ext+3.2) if conn or not horiz else -3.4
    if sym=="PWR_FLAG": dy=-4
    vy=y+ext+3.2 if conn or not horiz else y+3.4
    s='(symbol (lib_id "%s:%s") (at %g %g %d) (unit 1) (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no) (uuid "%s")'%(lib,sym,x,y,rot,U(ref))
    s+='(property "Reference" "%s" (at %g %g %d) %s%s)'%(ref,x,y+dy,rot,"(hide yes) " if ref[0]=="#" else "",eff())
    s+='(property "Value" "%s" (at %g %g %d) %s)'%(val,x,vy,rot,eff(1.0))
    s+='(property "Footprint" "%s" (at %g %g 0) (hide yes) %s)'%(fp,x,y,eff())+'(property "Datasheet" "" (at %g %g 0) (hide yes) %s)(property "Description" "" (at %g %g 0) (hide yes) %s)'%(x,y,eff(),x,y,eff())
    if lcsc: s+='(property "LCSC" "%s" (at %g %g 0) (hide yes) %s)'%(lcsc,x,y,eff())
    if who: s+='(property "Fitted by" "%s" (at %g %g 0) (hide yes) %s)'%(who,x,y,eff())
    for n,*_ in pins: s+='(pin "%s" (uuid "%s"))'%(n,U(ref+"p"+n))
    s+='(instances (project "kitt-node" (path "/%s" (reference "%s") (unit 1)))))'%(ROOT,ref); out.append(s)
    for n,px,py,a in pins:
        if horiz: ax,ay,a=x-py,y-px,(a+90)%360
        else: ax,ay=x+px,y-py
        net=nets.get(int(n))
        if not net: out.append('(no_connect (at %g %g) (uuid "%s"))'%(ax,ay,U(ref+n+"nc"))); continue
        d={0:(-1,0,180),180:(1,0,0),90:(0,1,270),270:(0,-1,90)}[a]; L=2.54; ex,ey=ax+d[0]*L,ay+d[1]*L
        out.append('(wire (pts (xy %g %g) (xy %g %g)) (stroke (width 0) (type default)) (uuid "%s"))'%(ax,ay,ex,ey,U(ref+n+"w")))
        out.append('(global_label "%s" (shape passive) (at %g %g %d) (fields_autoplaced yes) %s (uuid "%s") (property "Intersheetrefs" "${INTERSHEET_REFS}" (at %g %g 0) (hide yes) %s))'%(net,ex,ey,d[2],eff(1.0,"right" if d[2] in(180,270) else "left"),U(ref+n+"l"),ex,ey,eff()))
def note(t,x,y,h=2.0): out.append('(text "%s" (exclude_from_sim no) (at %g %g 0) %s (uuid "%s"))'%(t,x,y,eff(h,"left bottom"),U(t+str(x))))
g=lambda v: round(v/1.27)*1.27
BL=[("5 V POWER IN: fuse, reverse-polarity protection, surge clamp",20,22,[("J9",38,40,0),("F1",78,38,90),("Q1",122,38,0),("Q2",122,72,0),("R11",78,60,90),("D1",166,38,90),("C1",166,62,90),("C9",196,62,90),("C2",166,76,90)]),
 ("CONTROLLER: ESP32-S3-Zero in sockets (antenna end away from metal)",20,92,[("J1",46,114,0),("J2",92,114,0),("D2",140,104,90),("C3",172,104,90)]),
 ("READER A",20,146,[("J3",46,166,0),("C5",92,158,90),("R2",92,172,90)]),
 ("READER B (leave empty on the BOS-1)",120,146,[("J4",146,166,0),("C6",192,158,90),("R3",192,172,90)]),
 ("LED RING: 3.3 V to 5 V level shifter",215,22,[("U2",252,44,0),("C4",252,72,90),("R13",300,72,90),("R1",300,44,90),("J6",352,44,0),("C7",352,72,90)]),
 ("WIRED LINK TO THE PI: 3.3 V serial",215,92,[("R4",252,104,90),("R5",252,117,90),("R6",252,130,90),("J5",312,114,0)]),
 ("SERVOS (leave empty on the BOS-1)",215,146,[("R7",256,158,90),("R9",256,172,90),("J7",312,162,0),("R8",256,192,90),("R10",256,206,90),("J8",312,196,0)]),
 ("IR SENSORS 1 TO 5: 3.3 V only",20,192,[("R15",52,204,90),("R19",52,217,90),("J10",92,210,0),("R16",132,204,90),("R20",132,217,90),("J11",172,210,0),
   ("R14",52,234,90),("R18",52,247,90),("J12",92,240,0),("R12",132,234,90),("R17",132,247,90),("J13",172,240,0),("C8",212,255,90),("R21",212,204,90),("R22",212,217,90),("J14",232,228,0)])]
seen=set()
for title,tx,ty,items in BL:
    note(title,g(tx),g(ty))
    for ref,x,y,rot in items:
        sym,val,fp,_,_,_,nets,who,lcsc=PARTS[ref]; place(ref,sym,val,fp,g(x),g(y),rot,nets,who,lcsc); seen.add(ref)
assert seen==set(PARTS),set(PARTS)-seen
for i,n in enumerate(["VIN","GND","+5V","VIN_F","+3V3","VZERO"]): place("#FLG%02d"%(i+1),"PWR_FLAG","PWR_FLAG","",g(250+i*14),g(240),0,{1:n})
open(os.path.join(here,"kitt.kicad_sym"),"w",encoding="utf8").write('(kicad_symbol_lib (version 20241209) (generator "kitt") (generator_version "9.0")\n'+"\n".join(proj)+"\n)\n")
L=["Connector_Generic","Device","power"]
open(os.path.join(here,"sym-lib-table"),"w").write('(sym_lib_table\n  (version 7)\n  (lib (name "kitt")(type "KiCad")(uri "${KIPRJMOD}/kitt.kicad_sym")(options "")(descr ""))\n'+"".join('  (lib (name "%s")(type "KiCad")(uri "${KICAD10_SYMBOL_DIR}/%s.kicad_sym")(options "")(descr ""))\n'%(l,l) for l in L)+')\n')
open(os.path.join(here,"kitt-node.kicad_sch"),"w",encoding="utf8").write('(kicad_sch (version 20250114) (generator "kitt") (generator_version "9.0") (uuid "%s") (paper "A3") (title_block (title "KITT node board: BOS-1, RFID readers, turnouts") (date "2026-12-15") (rev "1") (company "Flow Engineering"))\n(lib_symbols %s)\n%s\n(sheet_instances (path "/" (page "1"))) (embedded_fonts no))\n'%(ROOT,"\n".join(v[1] for v in libs.values()),"\n".join(out)))
