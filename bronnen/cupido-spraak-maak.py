import re,json,shutil
B='/home/claude/fon/diffusion-studio_piper-wasm/build/piper_phonemize'
j=open(B+'.js').read();d=open(B+'.data','rb').read()
m=re.search(r'loadPackage\((\{"files".*?\})\)',j,re.S);M=json.loads(m[1]);F={f['filename']:d[f['start']:f['end']] for f in M['files']}
need=['/espeak-ng-data/'+x for x in('phondata','phonindex','phontab','intonations','nl_dict','lang/gmw/nl')]
o=b'';L=[]
for n in need:L.append({'filename':n,'start':len(o),'end':len(o)+len(F[n])});o+=F[n]
M['files']=L;M['remote_package_size']=len(o);j=j[:m.start(1)]+json.dumps(M,separators=(',',':'))+j[m.end(1):]
open('spraak/klanken.js','w').write(j);open('spraak/klanken.data','wb').write(o);shutil.copy(B+'.wasm','spraak/klanken.wasm')
for k in'fm':shutil.copy(f'/home/claude/fon/{k}.stem',f'spraak/{k}.stem')
print(len(j),len(o),[k for k in M if k!='files'],j[:200],re.findall(r'FS_createPath[^;]{0,80}',j)[:6])
