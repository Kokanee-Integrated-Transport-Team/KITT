# contact sheets of the preview picture: python -I sheet.py 3 4 5 6 -> pics/_view.png (scratch)
import os,subprocess,sys,tempfile
D=os.path.dirname(os.path.abspath(__file__)); P='file:///'+D.replace('\\','/').replace('/turnout-draw','')+'/previews/50-turnout.png'
n=[int(a) for a in sys.argv[1:]]; k=.9; h=''.join(f'<div style="width:{1056*k}px;height:{816*k}px;overflow:hidden;position:relative"><img src="{P}" style="position:absolute;left:0;top:{-(0 if i==1 else 1068+(i-2)*828)*k}px;width:{1056*k}px"></div>' for i in n)
f=tempfile.gettempdir()+'/kitt-sh.html'; open(f,'w').write(f'<body style="margin:0;background:#666;display:grid;grid-template-columns:repeat(2,{1056*k}px);gap:8px">{h}'); r=(len(n)+1)//2
subprocess.run([r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe','--headless=new','--hide-scrollbars','--user-data-dir='+tempfile.gettempdir()+'/kitt-tr2',f'--window-size={int(1056*k*2+8)},{int(r*(816*k+8))}','--screenshot='+D+'/pics/_view.png','file:///'+f.replace('\\','/')],timeout=60,capture_output=True)
