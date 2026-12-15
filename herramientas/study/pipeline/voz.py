import re,json,os,sys,pathlib,subprocess,hashlib
rdir=pathlib.Path(os.environ['TEMP'])/'ra-pdf_tools'
p=pathlib.Path('apps/study/galeria')
def getlesson(slug):
 for f in p.glob('*-r*-b*.json'):
  data=json.loads(f.read_bytes())
  for t in data:
   if t['slug']==slug:return t,data,f
 raise KeyError(slug)
def draft(t):
 slug=t['slug']
 base=slug+'.svg'
 scenes=[]
 def add(ch,title,narration,media=base,tipo='concepto',focus='',gap=.36):
  narration=' '.join(narration.split())
  spoken=narration
  pronunciations={'AO':'a o','ATLS':'a te ele ese','TC':'tomografía','TAC':'tomografía','RM':'resonancia magnética','FAST':'fast','CDC':'ce de ce','VIH':'ve i hache','AAOS':'academia americana de cirugía ortopédica','BOAST':'boast','mmHg':'milímetros de mercurio','NICE':'Nais','AP':'a pe','MCP':'metacarpofalángicas','DIP':'interfalángica distal','DRUJ':'articulación radiocubital distal','EVA':'eva','TIG':'inmunoglobulina antitetánica','TVP':'trombosis venosa profunda','INR':'i ene erre','TTPa':'tiempo parcial de tromboplastina activada','TAC':'tomografía','Δ':'delta','MPa':'megapascales','RMN':'resonancia magnética','Neer':'Nir','Galeazzi':'Galeatsi','Rockwood':'Rócuud','Lafontaine':'Lafontén','Kirschner':'Kirshner','Frykman':'Frikman','Schanz':'Shants','Küntscher':'Kuntcher','Gustilo':'Gustilo','°':'grados'}
  spoken=spoken.replace('mm²','milímetros cuadrados').replace(' %',' por ciento')
  pronunciations.update({'mm':'milímetros','N':'newtons','GPa':'gigapascales','Young':'Yung'})
  for a,b in pronunciations.items():spoken=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',b,spoken)
  spoken=spoken.replace('°',' grados').replace(' ≥ ',' mayor o igual a ').replace(' > ',' mayor que ').replace(' < ',' menor que ').replace(' ≤ ',' menor o igual a ')
  for a,b in [('IIIC','tres ce'),('IIIB','tres be'),('IIIA','tres a'),('IV','cuatro'),('III','tres'),('II','dos'),('VI','seis'),('I','uno'),('V','cinco')]:spoken=re.sub(r'\b'+a+r'\b',b,spoken)
  if not spoken.endswith(('.', '!', '?')):spoken+='.'
  key=hashlib.sha256(('Sabina0'+spoken).encode()).hexdigest()[:19]
  scenes.append(dict(ch=ch,title=title,script=narration,say=spoken,fig=media,kind=tipo,focus=focus,gap=gap,key=key))
 add('Punto de partida',t['preguntaInicial'],t['preguntaInicial']+' '+t['resumen']['intro'],tipo='apertura')
 for s in t['resumen']['secciones']:
  ch=s['titulo']
  pic=s.get('figura',{})
  fig=pic['archivo']+'.'+pic.get('formato','svg') if pic else base
  add(ch,ch,ch,fig,'capitulo',gap=.27)
  for n,point in enumerate(s['puntos']):
   title=s['rotulos'][n]
   pieces=re.split(r'(?<=[.?！!])\s+(?=[¿¡A-ZÁÉÍÓÚÑ])',point)
   groups=[]
   for z in pieces:
    if groups and len(groups[-1].split())+len(z.split())<=35:groups[-1]+=' '+z
    else:groups.append(z)
   for i,part in enumerate(groups):
    add(ch,title,part,fig,('paso' if s.get('pasos') else 'concepto'),str(n+1)+' / '+str(len(s['puntos'])),.20 if i+1<len(groups) else .39)
  if 'ejercicio' in s:
   ex=s['ejercicio']
   add(ch,ex['pregunta'],ex['pregunta'],fig,'pregunta',gap=2.2)
   add(ch,'Comprueba tu respuesta',ex['respuesta'],fig,'respuesta')
 c=t['caso']
 ch='Caso · '+c['titulo']
 add(ch,c['titulo'],'Caso de aplicación. '+c['titulo'],base,'capitulo')
 k=c['inicio']
 visited=set()
 while k not in visited:
  visited.add(k)
  n=c['nodos'][k]
  if n.get('fin'):
   add(ch,'Resolución del caso',n['texto'],base,'respuesta')
   break
  opts=n['opciones']
  add(ch,'Decisión '+str(len(visited)),n['texto'],base,'caso',gap=.7)
  for j,opt in enumerate(opts):
   add(ch,'Opción '+str(j+1),'Opción '+str(j+1)+'. '+opt['t'],base,'opcion',gap=2.0 if j+1==len(opts) else .42)
  correct=next(z for z in opts if z['ok'])
  add(ch,'Respuesta '+str(opts.index(correct)+1),'La respuesta correcta es la opción '+str(opts.index(correct)+1)+'. '+correct['fb'],base,'respuesta')
  for z in opts:
   if not z['ok']:add(ch,'Revisa la alternativa',z['fb'],base,'concepto')
  k=correct['ir']
 if t.get('repasoClase'):
  ch='Preguntas de repaso'
  for k in t['repasoClase']:
   q=t['preguntas'][k-1]
   add(ch,q['pregunta'],q['pregunta'],base,'pregunta',gap=1.8)
   good=next(o for o in q['opciones'] if o['ok'])
   add(ch,good['t'],good['t']+'. '+good['e'],base,'respuesta')
 ch='Para recordar'
 add(ch,ch,ch,base,'capitulo')
 for z in t['resumen']['perlas']:add(ch,'Explícalo con tus palabras',z,base,'cierre',gap=.68)
 return scenes
def voz(slugs):
 audio=rdir/'sabina'
 audio.mkdir(exist_ok=True)
 for slug in slugs:
  t,_,_=getlesson(slug)
  scenes=draft(t)
  dest=rdir/('escenas-'+slug+'.json')
  dest.write_bytes(json.dumps(scenes,ensure_ascii=False,indent=1).encode())
  print(slug,len(scenes),'pistas',sum(len(x['script'].split()) for x in scenes),'palabras',flush=True)
  subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command','& ([scriptblock]::Create([IO.File]::ReadAllText($env:TEMP+"\\ra-pdf_tools\\sabina.ps1"))) "'+slug+'"'],check=True)
if __name__=='__main__':voz(sys.argv[1:])
