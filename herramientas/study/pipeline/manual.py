import base64,json,zipfile,csv,io,random,os,pathlib,sys,pypdf
from playwright.sync_api import sync_playwright
from html import escape as e
from voz import getlesson,p,rdir
out=pathlib.Path.home()/'Downloads'/'Resident-Study-TyO-R1'
out.mkdir(parents=True,exist_ok=True)
def image(key):
 s=base64.b64encode((p/key).read_bytes()).decode()
 mime='svg+xml' if key.endswith('.svg') else 'jpeg' if key.endswith('.jpg') else 'png'
 return f'<img src="data:image/{mime};base64,{s}" alt="">'
def time(t):
 n=int(t)
 return f'{n//60}:{n%60:02d}'
css="""<!doctype html><html lang="es-MX"><meta charset="utf-8"><title>Cuaderno ilustrado · Resident Study</title>
<style>@page{size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#18323d;font:16px/1.4 Arial;print-color-adjust:exact}
section{position:relative;height:295mm;break-after:page;padding:13mm 15mm 16mm}section:last-child{break-after:auto}
header,footer{display:flex;justify-content:space-between;gap:24px;font:700 11px/1.3 Arial;text-transform:uppercase;letter-spacing:1px;color:#196054}
header{border-bottom:2px solid #206757;padding-bottom:11px;margin-bottom:18px}
footer{position:absolute;bottom:10mm;left:15mm;right:15mm;border-top:1px solid #accbc4;color:#36545d;padding-top:11px;font-size:10px}
h1{font:700 30px/1.1 Georgia;margin:14px 0}h2{font:700 20px/1.16 Georgia;color:#155e50;margin:18px 0 8px}a{color:#155d53;text-decoration:none}
h3{font-weight:700;color:#155e50;margin:0 0 4px;font-size:1.07em}
figure{margin:12px 0 18px;text-align:center}figcaption{font-size:.86em;color:#395664;text-align:left;margin:7px auto 0;max-width:600px;line-height:1.32}
img{width:auto;max-width:100%;height:300px;display:block;margin:auto;border-radius:14px}
aside{background:#eff7f4;border-left:4px solid #288574;padding:12px 15px;margin:13px 0 0}
aside b{color:#815008;display:block;margin-bottom:4px}
p{margin:6px 0 10px}.step{display:grid;grid-template-columns:30px 1fr;gap:10px;margin:10px 0 12px}
.step strong{background:#1c695d;color:white;text-align:center;display:grid;place-items:center;border-radius:9px;width:29px;height:29px}
.start{display:grid;grid-template-columns:50% 1fr;gap:19px;align-items:center;margin-bottom:20px}.start img{width:100%;height:auto}
.index{display:grid;grid-template-columns:1fr 1fr;column-gap:20px}
.index a{display:flex;justify-content:space-between;gap:8px;padding:9px 0;border-bottom:1px solid #bacdc9;font-weight:600;line-height:1.25}
.index a b{font:600 14px Arial;color:#8d5907}
.item{padding-block:9px;border-top:1px solid #abccc5}.opts{display:grid;grid-template-columns:1fr 1fr;gap:6px 14px;margin-top:7px}
.ans{border-top:1px solid #adc8bf;padding:10px 0;color:#22383d}.ans b{display:block;margin:0 0 5px;color:#175d52}
.refs a{overflow-wrap:anywhere}
table{border-collapse:collapse;font-size:.93em;line-height:1.25}td{padding:7px 8px;border-bottom:1px solid #b1c6c2;vertical-align:top}
td:first-child{width:45%;font-weight:bold}tr:nth-child(odd){background:#ecf4f2}
small{font-size:.89em}.cover{font-size:34px}.k{color:#815008;font-weight:bold}
</style>"""
def workbook(slugs,name):
 topicdata=[getlesson(k)[0] for k in slugs]
 pages=[]
 buf=io.StringIO()
 buf.write('#separator:tab\n#html:false\n#tags column:3\n')
 writer=csv.writer(buf,delimiter='\t',lineterminator='\n')
 for t in topicdata:
  slug=t['slug'];secs=t['resumen']['secciones']
  def page(heading,html,mark='',key='',cover=False):
   idx=len(pages)+1
   pages.append((heading,f'<section id="{slug}-{key or str(idx)}"><header><span>Resident Study　/　TyO　{t["anio"]} · Bloque {t["bloque"]}</span><span>{e(mark)}</span></header><main><h1 class="{"cover" if cover else ""}">{e(heading)}</h1>{html}</main><footer><span>Material educativo　/　Sin revisión clínica independiente</span><span>{idx:02}　/　@@TOTAL@@</span></footer></section>'))
  times={c['titulo']:time(c['inicio']) for c in t['video']['capitulos']}
  h=f'<div class="start">{image(slug+".svg")}<div><h2>{e(t["preguntaInicial"])}</h2>{e(t["resumen"]["intro"])}</div></div>'
  h+=f'<h2>Guía de lectura y minutos de clase</h2><div class="index">'
  for i,sec in enumerate(secs,1):
   h+=f'<a href="#{slug}-cap{i}"><span>{i:02}　{e(sec["titulo"])}</span><b>{times[sec["titulo"]]}</b></a>'
  h+='</div><aside><b>Para practicar</b>Explica cada figura sin leer el texto. Después comprueba tu respuesta con el caso, las preguntas y las doce tarjetas de repaso.</aside>'
  h+='<p><small><a href="https://residentassist.app/apps/study/#mod=tyo&amp;tema='+slug+'">Abrir la lección en Resident Study →</a></small></p>'
  page(t['titulo'],h,'Videoclase　'+time(t['video']['segundos']),'portada',True)
  for i,s in enumerate(secs,1):
   h=''
   if 'figura' in s:
    pic=s['figura'];h+='<figure>'+image(pic['archivo']+'.'+pic.get('formato','svg'))+'<figcaption>'+e(pic['descripcion'])+'</figcaption></figure>'
    if 'credito' in pic:
     c=pic['credito']
     h+=f'<small><a href="{e(c["fuente"])}">{e(c["autor"])} · Wikimedia Commons</a> · <a href="{e(c["url"])}">{e(c["licencia"])}</a> · Sin cambios</small>'
   for j,(title,point) in enumerate(zip(s['rotulos'],s['puntos']),1):
    h+=f'<div class="step"><strong>{j}</strong><div><h3>{e(title)}</h3>{e(point)}</div></div>'
   if 'ejercicio' in s:
    ex=s['ejercicio'];h+=f'<aside><b>{e(ex["pregunta"])}</b>{e(ex["respuesta"])}</aside>'
   page(s['titulo'],h,f'Sección {i:02}　/　Video {times[s["titulo"]]}','cap'+str(i))
  c=t['caso'];node=c['nodos'][c['inicio']];h='';solutions=[];rng=random.Random(t['slug'])
  while not node.get('fin'):
   opts=node['opciones'][:];rng.shuffle(opts)
   h+=f'<h2>Decisión {len(solutions)+1}</h2><b>{e(node["texto"])}</b>'
   for letter,o in zip('ABCD',opts):
    h+=f'<p>{letter}. {e(o["t"])}</p>'
    if o['ok']:solutions.append(letter+'. '+o['fb']);nxt=o['ir']
   node=c['nodos'][nxt]
  h+='<aside><b>Comprueba tus decisiones</b>'+''.join(f'<p>{i} · {e(fb)}</p>' for i,fb in enumerate(solutions,1))+e(node['texto'])+'</aside>'
  h+='<h2>Para recordar</h2>'+e(' '.join(t['resumen']['perlas']))
  if t.get('aclaracion'):h+='<aside>'+e(t['aclaracion']['texto'])+'</aside>'
  page(c['titulo'],h,'Caso práctico')
  h='<p>Selecciona una respuesta. Anota el dato que te hizo decidir.</p>';key=''
  for n,q in enumerate(t['preguntas'],1):
   opts=q['opciones'][:];rng.shuffle(opts)
   h+=f'<div class="item"><b>{n}. {e(q["pregunta"])}</b><div class="opts">'
   for letter,o in zip('ABCD',opts):
    h+=f'<div>{letter}. {e(o["t"])}</div>'
    if o['ok']:key+=f'<div class="ans"><b>{n}. {letter} · {e(o["t"])}</b>{e(o["e"])}</div>'
   h+='</div></div>'
  page('Ocho preguntas',h,'Práctica')
  page('Respuestas explicadas',key,'Autoevaluación')
  h='<p>Cubre la columna derecha, responde en voz alta y luego compara.</p><table>'
  for c in t['tarjetas']:
   writer.writerow([c['f'],c['r'],'ResidentStudy::tyo::R1::'+slug+'::educativo'])
   h+=f'<tr><td>{e(c["f"])}</td><td>{e(c["r"])}</td></tr>'
  page('Doce tarjetas para practicar',h+'</table>','Repaso')
  h='<p>Selecciona un título para consultar la fuente original cuando tengas conexión.</p>'
  for j,g in enumerate(t['guias'],1):
   h+=f'<div class="item refs">{j:02}　<a href="{e(g["url"])}">{e(g["nombre"])}</a> · {e(str(g["anio"]))}</div>'
  h+='<aside>Material de formación para residentes. Las técnicas requieren práctica supervisada. Adapta las decisiones a la valoración de la persona, al equipo responsable y al protocolo local.</aside>'
  page('Fuentes y lecturas',h,'Bibliografía')
 doc=css+''.join(z[1] for z in pages).replace('@@TOTAL@@',str(len(pages)))
 pdf=out/(name+'.pdf')
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=r'C:\Program Files\Google\Chrome\Application\chrome.exe')
  pg=b.new_page(viewport={'width':795,'height':1123})
  pg.set_content(doc);pg.emulate_media(media='print')
  margins=pg.evaluate("""async()=>{ await Promise.all([...document.images].map(x=>x.decode()));return [...document.querySelectorAll('section')].map((s,i)=>{
   let m=s.querySelector('main'), pic=m.querySelector('figure img'), foot=s.querySelector('footer');
   let space=()=>foot.getBoundingClientRect().top-m.getBoundingClientRect().bottom;
   let sz=17.5;
   for(;sz>=12;sz-=.25){m.style.fontSize=sz+'px';if(pic&&sz<15)pic.style.height=300-(15-sz)*22+'px';if(space()>18)break}
   return [i+1,space(),sz,m.scrollWidth-m.offsetWidth];});}""")
  print('Márgenes',min(m[1] for m in margins),'letra',min(m[2] for m in margins),'fuera',[z for z in margins if z[1]<10 or z[3]>1])
  assert all(z[1]>9 and z[3]<=1 for z in margins)
  pg.pdf(path=str(pdf),print_background=True,prefer_css_page_size=True,tagged=True,outline=True)
  b.close()
 pp=pypdf.PdfReader(pdf).pages
 assert len(pp)==len(pages)
 for i,page in enumerate(pp,1):
  text=page.extract_text()
  assert text.count('RESIDENT STUDY')==1 and 'MATERIAL EDUCATIVO' in text and text.lstrip().startswith('RESIDENT STUDY'),(i,text[:70])
 anki=out/(name+'-Anki.txt');anki.write_bytes(buf.getvalue().encode())
 assert len(list(csv.reader(buf.getvalue().splitlines()[3:],delimiter='\t')))==12*len(slugs)
 archive=out/(name+'.zip')
 with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
  for f in [pdf,anki]:z.write(f,f.name)
  for t in topicdata:
   slug=t['slug']
   for sec in t['resumen']['secciones']:
    if 'credito' in sec.get('figura',{}):
     pic=sec['figura'];c=pic['credito']
     z.writestr(slug+'/'+pic['archivo']+'-credito.txt',('\n'.join(c.values())+'\nOriginal sin modificaciones.\n').encode())
   for ext in ['svg','mp4','vtt']:z.write(p/(slug+'.'+ext),slug+'/'+slug+'.'+ext)
   for fn in set(s['figura']['archivo']+'.'+s['figura'].get('formato','svg') for s in t['resumen']['secciones'] if 'figura' in s):
    if fn!=slug+'.svg':z.write(p/fn,slug+'/'+fn)
 with zipfile.ZipFile(archive) as z:assert z.testzip() is None
 print(len(pp),pdf,archive.stat().st_size,flush=True)
if __name__=='__main__':workbook(sys.argv[2:],sys.argv[1])