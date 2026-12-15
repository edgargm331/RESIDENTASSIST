def persistir_estudio(destino,contenido):
 import time
 for intento in range(18):
  try:
   destino.write_bytes(contenido)
   return
  except OSError:
   if intento==17:raise
   time.sleep(.16)
import subprocess
from voz_v3 import *
from playwright.sync_api import sync_playwright
import wave,imageio_ffmpeg,base64,html,math,struct,shutil
from html import escape as e
ff=imageio_ffmpeg.get_ffmpeg_exe()
def stamp(t):
 m=round(t*1000)
 return f'{m//3600000:02d}:{m//60000%60:02d}:{m//1000%60:02d}.{m%1000:03d}'
def caption(words,a,b):
 chunks=[]
 while words:
  k=1
  while k<len(words) and len(' '.join(words[:k+1]))<68:k+=1
  if k<len(words):
   if len(words)-k<=2:k=max(1,k-3)
   for j in range(k,max(3,int(.6*k)),-1):
    if words[j-1].endswith(('.',',','?','!')):k=j;break
  chunks.append(' '.join(words[:k]))
  words=words[k:]
 length=sum(len(chunk) for chunk in chunks)
 pos=0
 result=''
 for chunk in chunks:
  first=a+(b-a)*pos/length
  pos+=len(chunk)
  last=a+(b-a)*pos/length
  result+=stamp(first)+' --> '+stamp(last)+'\n'+e(chunk)+'\n\n'
 return result
def collect(slug,scenes,outdir):
 vtt='WEBVTT\n\n'
 chapters=[]
 ch=''
 with wave.open(str(outdir/'voz.wav'),'wb') as out:
  for j,s in enumerate(scenes):
   with wave.open(str(audio/(s['key']+'.wav')),'rb') as w:
    if j==0:out.setparams(w.getparams())
    rate=w.getframerate()
    assert rate==out.getframerate()
    a=out.getnframes()/rate
    if ch!=s['ch']:
     ch=s['ch']
     chapters.append(dict(titulo=ch,inicio=round(a,2)))
    s['start']=a
    s['index']=len(chapters)
    out.writeframes(w.readframes(w.getnframes()))
    b=out.getnframes()/rate
    s['stop']=b
    out.writeframes(bytes(round(rate*s['gap'])*w.getsampwidth()*w.getnchannels()))
    s['end']=out.getnframes()/rate
   vtt+=caption(s['script'].split(),a,b)
 duration=scenes[-1]['end']
 print(slug,round(duration,2),'s.',len(chapters),'capítulos',len(scenes),'diapositivas',flush=True)
 assert sum(z['stop']-z['start'] for z in scenes)>=600,'La voz debe sumar 10 minutos, sin contar las pausas'
 (outdir/'video.vtt').write_bytes((vtt.strip()+'\n').encode())
 return chapters,duration
css="""<style>
*{box-sizing:border-box}body{margin:0;font-family:Arial;color:#f8f4e8;background:#0a1b24}
main{padding:33px 46px}
header,footer{display:flex;align-items:center;justify-content:space-between;gap:22px}
header{font-size:24px;font-weight:700;height:49px}
header b{letter-spacing:2.5px;color:#82dac3;font-size:22px;white-space:nowrap}
header span{color:#f5ce87;text-align:right;font-weight:500;line-height:1.05;max-width:834px}
section{display:grid;grid-template-columns:530px 1fr;gap:22px;align-items:center;height:485px}
figure{width:100%;margin:0;position:relative}
figure img{width:100%;object-fit:contain;max-height:420px;display:block;border-radius:22px;border:1px solid #315361}
aside{max-width:100%;padding-right:5px}
small{color:#81e0c0;font-size:22px;font-weight:700;letter-spacing:1.7px;line-height:1.3;display:block}
h1{font:normal 49px/1.08 Georgia;color:#fffff4;margin:16px 0;text-wrap:balance;overflow-wrap:anywhere}
p{font:32px/1.26 Arial;color:#d1e4ec;margin:8px 0 0;text-wrap:pretty}
footer{border-top:2px solid #34505b;padding-top:14px;color:#a5c5cf;font-size:21px}
footer span{white-space:nowrap}
nav{display:flex;align-items:center;height:11px;gap:6px;width:100%}
nav i{height:6px;flex:1;background:#38505a;border-radius:9px}
nav .past{background:#6cd0b2}nav .on{background:#f2c372;height:11px}
.capitulo h1,.pregunta h1{font-size:56px}
.capitulo h1{color:#ffda87}
.pregunta small,.opcion small{color:#f9c26b}
.apertura h1{font-size:43px}
.caso section,.opcion section,.respuesta section,.cierre section{grid-template-columns:600px 1fr}
.respuesta aside,.caso aside,.opcion aside{border-left:5px solid #79d0b4;padding:8px 5px 8px 26px}
.caso aside,.opcion aside{border-color:#f4cc80}
</style>"""
labels={'concepto':'CLAVE','paso':'PASO','apertura':'PREGUNTA INICIAL','capitulo':'CAPÍTULO','pregunta':'PIENSA ANTES DE SEGUIR','respuesta':'RAZONAMIENTO','caso':'CASO CLÍNICO','opcion':'ELIGE UNA OPCIÓN','cierre':'PARA RECORDAR'}
def render(page,t,scenes,chapters,outdir):
 parts=['ffconcat version 1.0']
 imagecache={}
 minSize=100
 for i,s in enumerate(scenes):
  fig=s['fig']
  if not fig in imagecache:
   ext='svg+xml' if fig.endswith('.svg') else 'jpeg' if fig.endswith('.jpg') else 'png'
   imagecache[fig]=f'data:image/{ext};base64,'+base64.b64encode((p/fig).read_bytes()).decode()
  src=imagecache[fig]
  caption=''
  credit=json.loads((rdir/'creditos.json').read_bytes()).get(pathlib.Path(fig).stem)
  if credit:
   caption=f'<figcaption style="color:#cce0ef;font:20px/1.2 Arial;text-align:center">{e(credit["autor"])} · Wikimedia Commons · {e(credit["licencia"])}<br>{e(credit["url"].removeprefix("https://"))}</figcaption>'
  kind=s['kind']
  title=e(s['title'])
  head=e(s['ch'])
  if kind=='capitulo':head=e(t['titulo'])
  subtitle=labels[kind]+' '+(str(s['index']).zfill(2) if kind=='capitulo' else s['focus'])
  body=e(s['script'])
  if kind in ['pregunta','capitulo']:body=''
  if kind=='capitulo' and len(s['script'])<=158 and not s['ch'].startswith('Caso · '):body=e(s['script'])
  if kind=='capitulo' and len(t['titulo'])>68:head=e(t['titulo'].split(' y ')[0])
  if kind in ('paso','concepto') and s.get('focus') and fig.endswith('.svg'):
   data=(p/fig).read_text(encoding='utf8')
   blocks=re.findall(r'<rect x="28" y="([0-9.]+)" width="784" height="([0-9.]+)"',data)
   idx,nrow=[int(k) for k in s['focus'].split(' / ')]
   if len(blocks)==nrow:
    top,altura=blocks[idx-1]
    borde='<rect x="28" y="'+top+'" width="784" height="'+altura+'" rx="16" stroke="#f5cc83" fill="none" stroke-width="5"/>'
    src='data:image/svg+xml;base64,'+base64.b64encode(data.replace('</svg>',borde+'</svg>').encode()).decode()
  if kind=='apertura':body=e(t['guion']['entrada'].split('. ')[0].rstrip('.')+'.')
  if kind=='opcion':body=e(s['script'].split('. ',1)[1])
  if kind=='respuesta' and s['script'].startswith(s['title']+'. '):body=e(s['script'][len(s['title'])+2:])
  bars=''.join('<i class="'+('on' if j+1==s['index'] else 'past' if j<s['index'] else '')+'"></i>' for j in range(len(chapters)))
  content=f'<!doctype html><html lang="es-MX"><meta charset="utf-8">{css}<body class="{kind}"><main><header><b>RESIDENT STUDY　·　{t["anio"]}</b><span>{head}</span></header><section><aside><small>{e(subtitle)}</small><h1>{title}</h1><p>{body}</p></aside><figure><img src="{src}" alt="">{caption}</figure></section><footer><span>Capítulo {s["index"]} de {len(chapters)}</span><nav>{bars}</nav><span>Voz sintética　·　Educación médica</span></footer></main>'
  page.set_content(content)
  stats=page.evaluate("""async () => {
   await document.images[0].decode();
   let box=document.querySelector('aside'),h=box.querySelector('h1'),p=box.querySelector('p');
   for(let size=48; box.scrollHeight>464 && size>=29;size--) {
    h.style.fontSize=size+'px';p.style.fontSize=Math.max(24,Math.round(size*.71))+'px'
   }
   return [box.scrollHeight,document.body.scrollWidth,parseFloat(getComputedStyle(p).fontSize),document.querySelector('header span').scrollHeight,document.querySelector('figure').offsetHeight]
  }""")
  assert stats[0]<=470 and stats[1]<=1280 and stats[3]<=60 and stats[4]<=480,(i,stats,s['script'])
  minSize=min(minSize,stats[2])
  img=f'v{i:03}.png'
  page.screenshot(path=str(outdir/img))
  n=round(s['end']*25)-round(s['start']*25)
  parts.append('file '+img+'\nduration '+str(n/25))
 parts.append('file '+img)
 (outdir/'lista.ffconcat').write_bytes(('\n'.join(parts)+'\n').encode())
 print('Fuente mínima',minSize,flush=True)
def compose(slug,page):
 t,_,_=getlesson(slug)
 scenes=json.loads((rdir/f'aula-{slug}.json').read_bytes())
 assert draft(t)==scenes
 dest=rdir/('curso-'+slug)
 dest.mkdir(exist_ok=True)
 chapters,duration=collect(slug,scenes,dest)
 render(page,t,scenes,chapters,dest)
 mp4=dest/'video.mp4'
 info=[sec['figura']['credito'] for sec in t['resumen']['secciones'] if sec.get('figura',{}).get('credito')]
 meta=['-metadata','comment='+ '\n'.join(c['titulo']+' · '+c['autor']+' · '+c['fuente']+' · '+c['licencia']+' · '+c['url'] for c in info)] if info else []
 subprocess.run([ff,'-v','error','-y','-f','concat','-i',str(dest/'lista.ffconcat'),'-i',str(dest/'voz.wav'),'-fps_mode:v','vfr','-c:v','libx264','-pix_fmt','yuv420p','-bf','0','-threads','2','-g','6','-preset','fast','-crf','22','-af','highpass=f=65,alimiter=limit=0.93:level=0','-c:a','aac','-b:a','64k','-metadata:s:a:0','language=spa','-metadata','title='+t['titulo'],'-metadata','artist=Resident Study','-metadata','description=Material educativo. Narración sintética neuronal en español de México. Sin revisión clínica independiente.',*meta,'-movflags','+faststart',str(mp4)],check=True)
 buf=mp4.read_bytes()
 h=buf.index(b'mvhd')
 scale,clock=struct.unpack('>II',buf[h+16:h+24])
 measured=clock/scale
 assert abs(measured-duration)<.5 and measured>=600 and len(buf)<24*1024**2,(measured,duration,len(buf))
 current,data,f=getlesson(slug)
 assert current==t
 for ext in ['mp4','vtt']:shutil.copyfile(dest/('video.'+ext),p/(slug+'.'+ext))
 current['video']=dict(segundos=round(measured),capitulos=chapters,version=3,voz='es-MX',narracion='neuronal')
 persistir_estudio(f,(json.dumps(data,indent=2,ensure_ascii=False)+'\n').encode())
 print(slug,measured,round(len(buf)/1e6,2),'MB',flush=True)
def render_all(slugs):
 with sync_playwright() as pw:
  browser=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
  page=browser.new_page(viewport=dict(width=1280,height=720))
  for slug in slugs:compose(slug,page)
  browser.close()
if __name__=='__main__':
 slugs=sys.argv[1:]
 for slug in slugs:
  if slug.isdigit():
   group=[t['slug'] for t in json.loads((p/f'tyo-r1-b{slug}.json').read_bytes())]
  else:group=[slug]
  with sync_playwright() as pw:
   browser=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
   page=browser.new_page(viewport=dict(width=1280,height=720))
   for name in group:
    voz([name])
    compose(name,page)
   browser.close()

