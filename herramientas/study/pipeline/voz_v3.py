import pathlib,os,sys,json,wave,re,hashlib,time,struct
rdir=pathlib.Path(os.environ['TEMP'])/'ra-pdf_tools'
p=rdir/'edicion'/'galeria'
dv=rdir/'voces'
audio=dv/'narraciones'
audio.mkdir(exist_ok=True)
import voz as anterior
anterior.p=p
getlesson=anterior.getlesson
def libreto(t):
 import copy
 t2=copy.deepcopy(t)
 guion=t2.get('guion',{})
 if guion:
  assert len(guion['puentes'])==len(t2['resumen']['secciones'])
  t2['resumen']['intro']=guion['entrada']
  t2['resumen']['perlas']=[guion['cierre']]
 escenas=anterior.draft(t2)
 k=0
 for i,s in enumerate(escenas):
  if s['kind']=='capitulo' and guion:
   if k<len(guion['puentes']):
    frase=guion['puentes'][k]
    s['script']=frase
    s['say']=frase
    k+=1
   elif s['ch'].startswith('Caso · '):
    s['script']='Vamos a ponerlo a prueba en un caso. '+s['title']+'.'
    s['say']=s['script']
   elif s['ch']=='Para recordar':
    s['script']='Antes de cerrar, trata de explicarlo con tus propias palabras.'
    s['say']=s['script']
  if s['kind']=='opcion':
   s['script']=s['script'].replace('Opción 1. ', 'Primera opción. ').replace('Opción 2. ', 'Segunda opción. ')
   s['say']=s['say'].replace('Opción 1. ', 'Primera opción. ').replace('Opción 2. ', 'Segunda opción. ')
  if s['kind']=='respuesta':
   for a,b in [('La respuesta correcta es la opción 1.', 'Me quedo con la primera opción.'),('La respuesta correcta es la opción 2.', 'La segunda opción es la más adecuada.')]:
    s['script']=s['script'].replace(a,b)
    s['say']=s['say'].replace(a,b)
  if s['kind']=='pregunta':s['gap']=2.25
  if s['kind']=='capitulo':s['gap']=.42
  if s['kind']=='opcion' and s['gap']>1:s['gap']=2.25
  if s['kind']=='concepto' and s['gap']>.3:s['gap']=.44
  if s['kind']=='apertura':s['gap']=.58
  if s['kind']=='cierre':s['gap']=.5
  s['say']=pronuncia(s['say'])
  s['key']=hashlib.sha256(('MX6.'+s['kind']+' '+s['say']).encode()).hexdigest()[:24]
 return escenas
draft=libreto
def pronuncia(txt):
 txt=txt.replace('«','').replace('»','').replace('–',', ').replace('…','.')
 for a,b in {'Galeatsi':'Galeátsi','Galeazzi':'Galeátsi','Monteggia':'Montéyia','Rockwood':'Rócud','Rócuud':'Rócud','Frykman':'Fríkman','Daniels':'Dániels','Phalen':'Fálen','Lachman':'Lájman','Sarmiento':'Sarmiento','Salter':'Sálter','Mason':'Méison','Johnston':'Yónston','Essex-Lopresti':'Ésex Loprésti','Lafontaine':'Lafontén','Colles':'Cóles','Smith':'Esmit','Jones':'Youns','Weber':'Véber','Kocher':'Kójer','Kanavel':'Kanável','Henry':'Jénri','Barton':'Bárton','Lisfranc':'Lisfránc','Ottawa':'Ótawa','Young':'Yung','T1':'te uno','T2':'te dos','IIIC':'tres ce','IIIB':'tres be','IIIA':'tres a','VIII':'ocho','VII':'siete','VI':'seis','IV':'cuatro','III':'tres','II':'dos','V':'cinco','I':'uno','MRC':'eme erre ce','NOM-004':'norma oficial mexicana cero cero cuatro','NOM':'norma oficial mexicana','CDC':'ce de ce','RM':'resonancia magnética','TC':'tomografía','AO':'a o','OTA':'o te a','R1':'erre uno','mm':'milímetros','cm':'centímetros','kg':'kilogramos','GPa':'gigapascales','MPa':'megapascales','ATLS':'a te ele ese','AP':'a pe','K':'ka'}.items():
  txt=re.sub(r'(?<!\w)'+re.escape(a)+r'(?!\w)',b,txt)
 return txt.replace('°',' grados').replace(' %',' por ciento')
class Locutor:
 def __init__(self):
  sys.path[:0]=[str(dv/'runtime'),str(dv/'lib')]
  import ctypes
  crtBase=max((pathlib.Path(os.environ["ProgramFiles(x86)"])/"Microsoft"/"Edge"/"Application").glob("*/msvcp140.dll")).parent
  self.crtDll=ctypes.WinDLL(str(crtBase/"msvcp140.dll"))
  import numpy as np, onnxruntime as ort,soundfile as sf
  from piper_tts import PiperVoice,SynthesisConfig
  from piper_tts.config import PiperConfig
  ort.set_seed(9184)
  cfg=ort.SessionOptions()
  cfg.intra_op_num_threads=3
  cfg.inter_op_num_threads=1
  cfg.add_session_config_entry('session.intra_op.allow_spinning','0')
  cfg.add_session_config_entry('session.inter_op.allow_spinning','0')
  fn=dv/'piper/es/es_MX/claude/high/es_MX-claude-high.onnx'
  ses=ort.InferenceSession(str(fn),sess_options=cfg,providers=['CPUExecutionProvider'])
  self.motor=PiperVoice(config=PiperConfig.from_dict(json.loads(pathlib.Path(str(fn)+'.json').read_bytes())),session=ses)
  self.np=np;self.sf=sf;self.config=SynthesisConfig
 def decir(self,s):
  np=self.np
  n=s['kind']
  tempo={'apertura':1.073,'pregunta':1.106,'caso':1.092,'capitulo':1.051,'respuesta':1.078,'cierre':1.101,'paso':1.092,'opcion':1.078}.get(n,1.067)
  if re.search(r'milímetros|por ciento|centímetros|grados|newton',s['say']):tempo+=.029
  config=self.config(length_scale=tempo,noise_scale=.55,noise_w_scale=.54,volume=.73,sentence_silence=.265)
  arreglo=[]
  for ch in self.motor.synthesize(s['say'],syn_config=config):
   trozo=ch.audio_float_array
   if not len(trozo):continue
   arreglo.append(trozo)
  y=np.concatenate(arreglo)
  indices=np.where(np.abs(y)>.004)[0]
  assert indices.size>20,s
  y=y[max(indices[0]-1750,0):indices[-1]+1900]
  dur=len(y)/22050
  if dur<.55 or (len(s['say'])>36 and len(s['say'])/dur>25) or dur>60:
   print("Revisar pista",s['key'],round(dur,2),s['say'][:90],flush=True)
  assert np.max(np.abs(y))<1.02 and dur>.24
  f=audio/(s['key']+'.wav')
  temp=f.with_name(str(os.getpid())+'.part.wav')
  self.sf.write(temp,y,22050,subtype='PCM_16')
  temp.replace(f)
  return dur

def voz(slugs,precargar=False):
 locutor=None
 for slug in slugs:
  t,_,_=getlesson(slug)
  escenas=draft(t)
  te=time.perf_counter()
  n=0; segundos=0
  for i,s in enumerate(escenas):
   if precargar and s['kind'] in ('capitulo','apertura','cierre'):continue
   wav=audio/(s['key']+'.wav')
   if wav.exists():
    with wave.open(str(wav)) as w:segundos+=w.getnframes()/w.getframerate()
    continue
   if not locutor:locutor=Locutor()
   segundos+=locutor.decir(s)
   n+=1
   if n%30==0:print(slug,i+1,'/',len(escenas),n,round(segundos),'s',flush=True)
  if not precargar:
   (rdir/('aula-'+slug+'.json')).write_bytes(json.dumps(escenas,ensure_ascii=False,indent=1).encode())
  print(slug,'sintetizadas',n,'de',len(escenas),'audio',round(segundos,2),'en',round(time.perf_counter()-te,1),'s',flush=True)
if __name__=='__main__':
 if sys.argv[1:2]==['inicial']:
  todo=[t['slug'] for b in (1,2,3,4) for t in json.loads((p/f'tyo-r1-b{b}.json').read_bytes())]
  voz(todo,True)
 else:voz(sys.argv[1:])
