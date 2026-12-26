# pictures of the pages in out/, made in a temporary copy so that nothing unfinished lies in chapters/. python -I shot.py 20-layout ...
import os,shutil,subprocess,sys,tempfile
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.normpath(D+'/../..')
B=tempfile.mkdtemp(); os.makedirs(B+'/draft/chapters'); shutil.copy2(R+'/../build.py',B)
for f in ('preview.py','ff.css'): shutil.copy2(R+'/'+f,B+'/draft')
for n in sys.argv[1:]:
    shutil.copy2(f'{D}/out/{n}.html',f'{B}/draft/chapters/pp-{n}.html')
    print(n,subprocess.run([sys.executable,'-I',B+'/draft/preview.py',f'pp-{n}.html'],cwd=B,capture_output=True,text=True,timeout=90).stdout.split('\n')[0]); shutil.move(f'{B}/draft/previews/pp-{n}.png',f'{D}/out/{n}.png')
shutil.rmtree(B,ignore_errors=True)
