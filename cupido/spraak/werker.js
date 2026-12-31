// Natuurlijke voorleesstem voor de roast. Draait helemaal op het toestel (Piper), de tekst gaat nergens heen.
const ORT=self.ORT_BASIS||'https://cdn.jsdelivr.net/npm/onnxruntime-web@1.23.2/dist/',S={},P={};let nu=0,rij=Promise.resolve();
const post=(...a)=>postMessage(...a);
async function haal(g){const u=new URL(g+'.stem?v=1',location).href;let c=null;try{c=await caches.open('stemmodel-1');const h=await c.match(u);if(h)return new Uint8Array(await h.arrayBuffer())}catch{}
  const r=await fetch(u);if(!r.ok)throw Error(r.status);const all=16530042,b=[];let n=0,l=-1;const rd=r.body.getReader();for(;;){const{done,value}=await rd.read();if(done)break;b.push(value);n+=value.length;const p=Math.min(99,Math.round(n/all*100));if(p!==l)post({p:l=p})}
  const a=new Uint8Array(await new Blob(b).arrayBuffer());if(a[0]!==67||a[3]!==49)throw Error('stem');try{await c?.put(u,new Response(a))}catch{}return a}
// De gewichten zijn per rij in 8 bits ingepakt (bronnen/cupido-spraak-pak.py)
function pakuit(a){const v=new DataView(a.buffer,a.byteOffset),n=v.getUint32(4,true),m=JSON.parse(new TextDecoder().decode(a.subarray(8,8+n))),o=new Uint8Array(m.n);let i=8+n,k=0;
  for(const d of m.d){if(!d[0]){o.set(a.subarray(i,i+d[1]),k);i+=d[1];k+=d[1];continue}
    const[,r,c]=d,f=new Float32Array(r*c),q=new Int8Array(a.buffer,a.byteOffset+i+4*r,r*c);for(let y=0,z=0;y<r;y++){const s=v.getFloat32(i+4*y,true);for(let x=0;x<c;x++,z++)f[z]=q[z]*s}
    o.set(new Uint8Array(f.buffer),k);i+=4*r+r*c;k+=4*r*c}
  return o}
const laad=g=>P[g]??=(async()=>{if(!self.ort){importScripts(ORT+'ort.wasm.min.js');ort.env.wasm.numThreads=1;ort.env.wasm.wasmPaths=ORT}
  const m=pakuit(await haal(g));post({p:100});return S[g]=await ort.InferenceSession.create(m,{executionProviders:['wasm']})})().catch(e=>{delete P[g];throw e});
async function klanken(z){if(!self.createPiperPhonemize)importScripts('klanken.js');const uit=[];
  const m=await createPiperPhonemize({print:x=>{try{uit.push(JSON.parse(x).phoneme_ids)}catch{}},printErr(){},locateFile:u=>new URL(u.endsWith('.data')?'klanken.data':u.endsWith('.wasm')?'klanken.wasm':u,location).href});
  try{m.callMain(['-l','nl','--input',JSON.stringify(z.map(text=>({text}))),'--espeak_data','/espeak-ng-data'])}catch(e){if(e?.name!=='ExitStatus'&&!uit.length)throw e}
  if(uit.length!==z.length)throw Error('klanken');return uit}
onmessage=({data:q})=>{if(q.stop){nu=0;return}
  if(q.laad){laad(q.laad).catch(()=>{});return}
  const my=nu=q.id;rij=rij.then(async()=>{if(nu!==my)return;try{const[s,k]=await Promise.all([laad(q.g),klanken(q.z)]);
    for(const o in S)if(o!==q.g){S[o].release?.();delete S[o];delete P[o]} // een stem tegelijk in het geheugen
    for(let i=0;i<k.length;i++){if(nu!==my)return;const r=await s.run({input:new ort.Tensor('int64',BigInt64Array.from(k[i],BigInt),[1,k[i].length]),input_lengths:new ort.Tensor('int64',BigInt64Array.of(BigInt(k[i].length)),[1]),scales:new ort.Tensor('float32',Float32Array.of(.667,q.g==='m'?1.08:1,.8),[3])});
      const w=Float32Array.from(r[s.outputNames[0]].data);post({id:my,i,n:k.length,w,sr:q.g==='m'?22050:16000},[w.buffer])}
  }catch(e){console.warn('stem',e);post({id:my,fout:String(e?.message||e)})}})};
