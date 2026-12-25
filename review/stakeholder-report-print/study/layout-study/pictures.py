"""pictures.py <page.html>: pictures of some variants -> pic_*.png and pic_sheet.png"""
import io,sys,shot,variants
s=io.open(sys.argv[1],encoding='utf-8',newline='').read()
V=[('base_all_places',dict(gone=[],add=[],load='both',unload='bcdn',phase=3),"go(2500)"),('S2_creston_only',dict(gone=[],add=['S2'],load='Creston',unload='bdn',phase=3),"go(2500);$('or-n').click();K.setRun(false);go(420)"),
('all_out',dict(gone=['WQ','WB','NS','SS','CR','NL'],add=[],load='Creston',unload='bdn',phase=3),"go(2500)"),('no_offices_S2',dict(gone=['NS','SS'],add=['S2'],load='A',unload='bd',phase=3),"go(4000)"),
('phase2_no_CR_S2',dict(gone=['CR','WB'],add=['S2'],load='both',unload='bcn',phase=2),"go(4500)"),('phase1_no_WQ',dict(gone=['WQ'],add=[],load='A',unload='b',phase=1),"go(1500)")]
P=[]
for n,v,js in V: shot.shot(variants.variant(s,v),'pic_%s.png'%n,js,1500,800); P.append('pic_%s.png'%n)
try:
    from PIL import Image,ImageDraw
    W,H=1000,533; S=Image.new('RGB',(2*W,3*H),'white'); d=ImageDraw.Draw(S)
    for i,p in enumerate(P): im=Image.open(p).convert('RGB').resize((W,H)); S.paste(im,(i%2*W,i//2*H)); d.text((i%2*W+20,i//2*H+505),p,fill='blue')
    S.save('pic_sheet.png'); print('sheet ok')
except ImportError: print('no PIL')
