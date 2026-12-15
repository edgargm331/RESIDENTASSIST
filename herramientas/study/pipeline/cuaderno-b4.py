import zipfile,csv,io,random,base64,pypdf
from html import escape as e
from playwright.sync_api import sync_playwright
out=pathlib.Path.home()/'Downloads'/'Resident-Study-TyO-R1'
out.mkdir(exist_ok=True,parents=True)
data=sum([json.loads((p/f'tyo-r1-b{i}.json').read_text(encoding='utf8')) for i in [1,2,3,4]],[])
buf=io.StringIO()
buf.write('#separator:tab\n#html:false\n#tags column:3\n')
tsv=csv.writer(buf,delimiter='\t',lineterminator='\n')
doc='''<!doctype html><html lang="es-MX"><meta charset="utf-8"><title>Ortopedia · TyO R1 · Bloques 1 a 4</title><style>
@page {size:A4;margin:0}*{box-sizing:border-box}body{margin:0;color:#172a33;font:14px/1.38 Arial;print-color-adjust:exact}
section{height:295mm;padding:15mm 16mm 18mm;break-after:page;position:relative}section:last-child{break-after:auto}
header,footer{display:flex;justify-content:space-between;font:bold 11px Arial;letter-spacing:1.1px;color:#22695e}
header{border-bottom:2px solid #195b54;padding-bottom:12px}footer{position:absolute;bottom:11mm;left:16mm;right:16mm;border-top:1px solid #abc8bc;padding-top:10px;color:#495966;font-size:10px}
h1{font:bold 29px/1.09 Georgia;margin:18px 0 14px}h2{font:bold 18px Georgia;margin:17px 0 4px;color:#165f55}p{margin:5px 0 7px}
figure{display:flex;align-items:center;gap:22px;margin:18px 0}img{width:48%;border-radius:10px}strong{color:#754912}
aside{padding:13px 16px;background:#eff6f2;border-left:4px solid #147163;margin:12px 0}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:15px 23px}.q{padding-top:11px;border-top:1px solid #adc3be}.q b{display:block;margin-bottom:7px}.opt{margin:3px 0 2px 10px}
table{border-collapse:collapse;width:100%;font-size:12.5px;line-height:1.18;table-layout:fixed}td{vertical-align:top;padding:6px 6px;border-bottom:1px solid #c8d5ce}
td:first-child{width:47%;font-weight:bold}tr:nth-child(odd){background:#eff6f2}a{color:#13584f}
.answer{margin:10px 0}.refs{font-size:12px}.refs p{margin:4px 0}
</style>'''
rnd=random.Random(14)
for i,t in enumerate(data,1):
 for c in t['tarjetas']:tsv.writerow([c['f'],c['r'],'ResidentStudy::tyo::R1::'+t['slug']+'::educativo'])
 def page(n,name,html):
  return f'<section><main><header><span>RESIDENT STUDY　 /　 TyO　R1</span><span>BLOQUE 0{t["bloque"]}　 ·　 TEMA {i:02}</span></header><h1>{e(name)}</h1>{html}</main><footer><span>MATERIAL EDUCATIVO　 /　 SIN REVISIÓN CLÍNICA INDEPENDIENTE</span><span>{(i-1)*4+n:02}　 /　 80</span></footer></section>'
 svg=base64.b64encode((p/(t['slug']+'.svg')).read_bytes()).decode()
 h=f'<figure><img src="data:image/svg+xml;base64,{svg}"><div><h2>{e(t["preguntaInicial"])}</h2><p>{e(t["resumen"]["intro"])}</p></div></figure>'
 for sec in t['resumen']['secciones']:
  h+='<h2>'+e(sec['titulo'])+'</h2>'+''.join('<p>'+e(a)+'</p>' for a in sec['puntos'])
 h+='<aside><b>Explícalo sin mirar</b><p>'+e(t['resumen']['perlas'][0])+'</p></aside>'
 doc+=page(1,t['titulo'],h)
 h='<p>Elige una respuesta y explica qué dato te llevó a elegirla. Revisa la clave al dar vuelta a la hoja.</p><br><div class="grid">'
 key=''
 for j,q in enumerate(t['preguntas'],1):
  h+=f'<div class="q"><b>{j}. {e(q["pregunta"])}</b>'
  opts=q['opciones'][:]
  rnd.shuffle(opts)
  for letter,o in zip('ABCD',opts):
   h+=f'<div class="opt">○　{letter}. {e(o["t"])}</div>'
   if o['ok']: key+=f'<div class="answer"><strong>{j}. {letter} · {e(o["t"])}.</strong> {e(o["e"])}</div>'
  h+='</div>'
 doc+=page(2,'Ocho preguntas de repaso',h+'</div>')
 c=t['caso']
 h=key+f'<h2>Caso · {e(c["titulo"])}</h2>'
 fb=[]
 for j in range(2):
  x=c['nodos']['n'+str(j)]
  h+='<p><b>'+e(x['texto'])+'</b></p>'
  for letter,o in zip('AB',x['opciones']):
   h+=f'<div class="opt">{letter}. {e(o["t"])}</div>'
   if o['ok']:fb.append(f'{j+1}. {letter} · '+e(o['fb']))
 h+='<aside>'+'<br>'.join(fb)+'<p>'+e(c['nodos']['fin']['texto'])+'</p></aside>'
 doc+=page(3,'Respuestas y aplicación',h)
 h='<p>Cubre la columna derecha. Formula tu respuesta en voz alta y marca las tarjetas que necesites repetir.</p><table>'
 for c in t['tarjetas']:h+=f'<tr><td>{e(c["f"])}</td><td>{e(c["r"])}</td></tr>'
 h+='</table><h2>Lecturas de referencia</h2><div class="refs">'
 for ref in t['guias']:h+=f'<p><a href="{ref["url"]}">{e(ref["nombre"])}</a> ({ref["anio"]})</p>'
 if 'aclaracion' in t:h+='<aside>'+e(t['aclaracion']['texto'])+'</aside>'
 doc+=page(4,'Doce tarjetas para practicar',h+'</div>')
pdf=out/'Cuaderno-TyO-R1-B1-B4.pdf'
with sync_playwright() as pw:
 browser=pw.chromium.launch(executable_path=str(next((pathlib.Path(os.environ['LOCALAPPDATA'])/'ms-playwright').glob('chromium_headless_shell-*/**/chrome-headless-shell.exe'))))
 pg=browser.new_page()
 pg.set_content(doc+'</html>')
 pg.emulate_media(media='print')
 margins=pg.evaluate("""Array.from(document.querySelectorAll('section'), s=>{let m=s.querySelector('main');for(let font=14; font>=11 && s.querySelector('footer').getBoundingClientRect().top-m.getBoundingClientRect().bottom<12; font-=0.5){m.style.fontSize=font+'px';if(m.querySelector('table'))m.querySelector('table').style.fontSize=font+'px'}return s.querySelector('footer').getBoundingClientRect().top-m.getBoundingClientRect().bottom})""")
 print('Margen sobre pie',min(margins))
 assert min(margins)>4
 pg.pdf(path=str(pdf),print_background=True,prefer_css_page_size=True,tagged=True)
 browser.close()
pages=pypdf.PdfReader(pdf).pages
assert all((t:=pg.extract_text()).startswith('RESIDENT') and (i%4!=3 or 'Lecturas de referencia' in t) for i,pg in enumerate(pages)) and len(pages)==80 and all('MATERIAL EDUCATIVO' in pg.extract_text() for pg in pages)
anki=out/'Anki-TyO-240.txt'
anki.write_bytes(buf.getvalue().encode())
assert len(list(csv.reader(buf.getvalue().splitlines()[3:],delimiter='\t')))==240
with zipfile.ZipFile(out/'TyO-R1-B1-B4.zip','w',zipfile.ZIP_DEFLATED) as z:
 for f in (pdf,anki):z.write(f,f.name)
 for i,t in enumerate(data,1):
  for ext in ['mp4','vtt','svg']:
   filename=t['slug']+'.'+ext
   z.write(p/filename,str(i).zfill(2)+'-'+filename)
with zipfile.ZipFile(out/'TyO-R1-B1-B4.zip') as z:assert z.testzip() is None and len(z.filelist)==62
print(out)