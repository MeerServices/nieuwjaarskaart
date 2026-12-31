import subprocess,glob,re
from playwright.sync_api import sync_playwright
H=re.search(r'<path id="hp" d="(.*?)"',open('index.html').read()).group(1)
SVG=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" width="100%" height="100%" style="display:block"><defs><linearGradient id="g" x2="0" y2="1"><stop stop-color="#ff8fa8"/><stop offset="1" stop-color="#ffd0c2"/></linearGradient></defs><rect width="512" height="512" fill="url(#g)"/>
<g transform="translate(256 262) scale(1.55) translate(-100 -92)"><path d="M-14 158 212 26" stroke="#8a4a00" stroke-width="13" stroke-linecap="round"/><path d="M-14 155 212 23" stroke="#ffbf3c" stroke-width="8" stroke-linecap="round"/><path d="m-18 138 22 4-12 28-22-2Z" fill="#fff"/><path d="{H}" fill="#e3173e"/><path d="M100 172c60-47 92-80 92-118 0-20-10-34-24-41 14 50-20 100-88 143Z" fill="#bf0c33"/><path d="M24 50c1-15 12-26 28-27" fill="none" stroke="#ff9fb0" stroke-width="9" stroke-linecap="round"/><path d="m226 15-34 2 17 28Z" fill="#ffbf3c"/></g></svg>'''
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page()
    for n in(180,192,512):
        g.set_viewport_size({'width':n,'height':n});g.set_content('<body style="margin:0">'+SVG);g.screenshot(path=f'icons/icon-{n}.png')
    g.route('**/*google*/**',lambda r:r.abort());g.goto('file:///home/claude/v14/index.html');T=g.evaluate("[...document.querySelectorAll('#help p,#help h3,#help li')].map(e=>e.textContent.replace(/\\s+/g,' ').trim())");b.close()
SAY=[('WhatsApp','Wotsep'),('iPhone','aaifoon'),('Android','Endroid'),('Truth or Dare','Troef or Dèr'),('Installeer','In-stal-leer'),('naar een AI','naar een aa ie'),('app ','ep '),('app.','ep.')]
for k,v,ls in[('f','mls_5809-low',1.0),('m','rdh-medium',1.08)]:
    m=glob.glob(f'/home/claude/tts/voice-nl-{v}/*.onnx')[0];tot=0
    for i,t in enumerate(T):
        t=t if t[-1] in '.!?' else t+'.'
        for a,c in SAY:t=t.replace(a,c)
        subprocess.run(['/home/claude/tts/p/piper/piper','--model',m,'--length_scale',str(ls),'--sentence_silence','0.38','--output_file','/tmp/x.wav'],input=t.encode(),capture_output=True,check=True)
        o=f'stem/{k}-{i:02d}.mp3'
        subprocess.run(['ffmpeg','-loglevel','error','-y','-i','/tmp/x.wav','-af','highpass=f=70,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3200:t=q:w=1.2:g=1.5,loudnorm=I=-17:TP=-1.5:LRA=8,aresample=24000','-ac','1','-b:a','56k',o],check=True)
        tot+=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',o],capture_output=True,text=True).stdout)
    print(k,len(T),'opnames',round(tot),'s')
