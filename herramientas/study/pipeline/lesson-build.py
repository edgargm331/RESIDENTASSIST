def persistir_estudio(destino,contenido):
 import time
 for intento in range(18):
  try:
   destino.write_bytes(contenido)
   return
  except OSError:
   if intento==17:raise
   time.sleep(.16)
def parse_sections(text):
 output=[]
 for section in text.strip().split("#")[1:]:
  title,*items=section.strip().splitlines()
  title,file,caption,*more=title.split("|")
  s={'titulo':title,'puntos':[],'rotulos':[]}
  if file:
   s['figura']={'archivo':file,'descripcion':caption}
   if (p/(file+'.png')).exists():s['figura']['formato']='png'
   if (p/(file+'.jpg')).exists():s['figura']['formato']='jpg'
   credit=json.loads((d/'creditos.json').read_bytes()).get(file)
   if credit:s['figura']['credito']=credit
  if 'pasos' in more:s['pasos']=True
  for item in items:
   key,line=item.split('|')
   if key.startswith('?'):
    s['ejercicio']={'pregunta':key[1:],'respuesta':line}
   else:
    s['puntos'].append(line)
    s['rotulos'].append(key)
  assert len(s['puntos'])>=2
  output.append(s)
 return output
def update_lesson(slug,block,material,intro=None,hook=None,remember=None,refs=None):
 filename=p/('tyo-r1-b'+str(block)+'.json')
 data=json.loads(filename.read_bytes())
 t=next(t for t in data if t['slug']==slug)
 if intro:t['resumen']['intro']=intro
 if hook:t['preguntaInicial']=hook
 if remember:t['resumen']['perlas']=[remember]
 secs=parse_sections(material)
 t['resumen']['secciones']=secs
 t['minutos']=round(len(' '.join(' '.join(s['puntos']) for s in secs).split())/170+0.5)
 for name,url in (refs or {}).items():
  if not any(x['url']==url for x in t['guias']): t['guias'].append(dict(nombre=name,anio=2026,url=url))
 persistir_estudio(filename,(json.dumps(data,ensure_ascii=False,indent=2)+'\n').encode())
 print(t['slug'],len(secs),'capítulos',t['minutos'],'min de lectura')
 return t
