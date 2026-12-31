# Pakt een Piper-stem in: gewichten per rij naar 8 bits. Formaat: b'CST1', u32 lengte json, json, delen
import sys,struct,json,numpy as np
def var(b,i):
    r=s=0
    while 1:
        c=b[i];i+=1;r|=(c&127)<<s;s+=7
        if c<128:return r,i
def fields(b,i,e):
    while i<e:
        t,i=var(b,i);f,w=t>>3,t&7
        if w==2:n,i=var(b,i);yield f,i,i+n;i+=n
        elif w==0:v,i=var(b,i);yield f,v,None
        else:i+=4 if w==5 else 8;yield f,None,None
def pak(src,dst):
    b=open(src,'rb').read();T=[]
    for f,i,e in fields(b,0,len(b)):
        if f==7:
            for g,i2,e2 in fields(b,i,e):
                if g==5 and e2:
                    dims=[];dt=0;raw=None
                    for h,x,y in fields(b,i2,e2):
                        if h==1:
                            if y is None:dims.append(x)
                            else:
                                while x<y:v,x=var(b,x);dims.append(v)
                        elif h==2:dt=x
                        elif h==9:raw=(x,y)
                    if dt==1 and raw and raw[1]-raw[0]>=4096:T.append((raw,dims))
    meta=[];parts=[];last=0
    def rest(a,z):
        meta.append([0,z-a]);parts.append(b[a:z])
    for (x,y),d in T:
        rest(last,x);a=np.frombuffer(b[x:y],'<f4').reshape(d[0],-1) if len(d)>1 else np.frombuffer(b[x:y],'<f4').reshape(1,-1)
        s=np.abs(a).max(1)/127;s[s==0]=1;q=np.round(a/s[:,None]).astype('i1')
        meta.append([1,a.shape[0],a.shape[1]]);parts+= [s.astype('<f4').tobytes(),q.tobytes()];last=y
    rest(last,len(b));j=json.dumps({'n':len(b),'d':meta},separators=(',',':')).encode();j+=b' '*(-len(j)%4)
    open(dst,'wb').write(b'CST1'+struct.pack('<I',len(j))+j+b''.join(parts))
def uit(p):
    b=open(p,'rb').read();n=struct.unpack('<I',b[4:8])[0];m=json.loads(b[8:8+n]);i=8+n;o=[]
    for d in m['d']:
        if d[0]==0:o.append(b[i:i+d[1]]);i+=d[1]
        else:
            r,c=d[1:];s=np.frombuffer(b[i:i+4*r],'<f4');i+=4*r;q=np.frombuffer(b[i:i+r*c],'i1').reshape(r,c);i+=r*c;o.append((q*s[:,None]).astype('<f4').tobytes())
    o=b''.join(o);assert len(o)==m['n'];return o
if __name__=='__main__':
    import onnxruntime as ort,os
    for k,v in[('f','mls_5809-low'),('m','rdh-medium')]:
        s=f'/home/claude/tts/voice-nl-{v}/nl-{v}.onnx';pak(s,k+'.stem')
        A=ort.InferenceSession(s);B=ort.InferenceSession(uit(k+'.stem'))
        ids=np.array([[1,0]+[x for q in np.random.RandomState(1).randint(14,40,80) for x in(int(q),0)]+[2]],dtype='i8')
        I={'input':ids,'input_lengths':np.array([ids.shape[1]],'i8'),'scales':np.array([0,1,0],'f4')}
        a,c=[z.run(None,I)[0].ravel() for z in(A,B)];n=min(len(a),len(c));print(k,os.path.getsize(k+'.stem')/1e6,'MB',len(a),len(c),'snr',10*np.log10((a[:n]**2).sum()/((a[:n]-c[:n])**2).sum()))
