# scratch: python -I pv.py 15 16 17 -> pics/_pages.png (same page look as preview.py)
import io,os,re,shutil,subprocess,sys,tempfile
D=os.path.dirname(os.path.abspath(__file__)); R=os.path.dirname(D); B=tempfile.mkdtemp(); os.makedirs(B+'/draft/chapters'); shutil.copy2(R+'/../build.py',B)
for f in ('preview.py','ff.css'): shutil.copy2(R+'/'+f,B+'/draft')
S=re.findall('<section.*?</section>',io.open(R+'/chapters/50-turnout.html',encoding='utf-8').read(),re.S); io.open(B+'/draft/chapters/zz-tr.html','w',encoding='utf-8').write(''.join(S[int(a)-1] for a in sys.argv[1:]))
print(subprocess.run([sys.executable,'-I',B+'/draft/preview.py','zz-tr.html'],capture_output=True,text=True,timeout=80).stdout.split(chr(10))[0]); shutil.move(B+'/draft/previews/zz-tr.png',D+'/pics/_pages.png'); shutil.rmtree(B,ignore_errors=True)
