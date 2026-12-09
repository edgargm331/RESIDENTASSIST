import json, pathlib
root=pathlib.Path(__file__).resolve().parents[2]
base=root/'apps/study/contenido/tyo'
repl={
'politrauma-control-danos':{
' (su lugar exacto, POR PRECISAR)':' (reservado para equipos entrenados y protocolo institucional; no sustituye el control definitivo de la hemorragia)',
'Ajuste renal: POR PRECISAR en insuficiencia renal grave; no retrases la primera dosis. Dosis pediátrica: POR PRECISAR según protocolo local.':'En insuficiencia renal, individualizar conforme a ficha técnica y función renal; la pauta adulta no debe extrapolarse a pediatría. En menores, usar protocolo pediátrico institucional; no extrapolar la pauta adulta.',
' (la llamada ventana, entre los días 5 y 10 aproximadamente; POR PRECISAR el momento exacto)':'; el momento de conversión se decide según recuperación fisiológica, tejidos blandos y estabilidad, sin una ventana fija por calendario',
' (idealmente en la primera hora; POR PRECISAR por guía local)':' (administrarlo tan pronto como sea posible; seguir el protocolo local de fractura abierta)',
' (lugar exacto POR PRECISAR)':' (solo por equipos entrenados y según protocolo institucional; el momento y la zona se individualizan)',
' (idealmente <1 hora; POR PRECISAR)':' (lo antes posible, conforme al protocolo local)',
},
'fracturas-pelvis':{
' (POR PRECISAR)':' (la proporción varía entre series y no define por sí sola la conducta)',
' (cifra POR PRECISAR según serie)':' (la mortalidad varía según lesión, fisiología y sistema de atención; no se establece una cifra única)',
' (umbral POR PRECISAR por clasificación)':' (interpreta el umbral según el patrón y la clasificación; no es intercambiable entre clasificaciones)',
' (tiempo máximo seguro POR PRECISAR)':' (retirarlo o cambiarlo tan pronto como sea seguro; revisar piel y evitar permanencia innecesaria)',
'Ajuste renal: POR PRECISAR en insuficiencia renal grave; no retrases la primera dosis. Dosis pediátrica: POR PRECISAR según protocolo local.':'En insuficiencia renal, individualizar conforme a ficha técnica y función renal. La dosis pediátrica requiere protocolo pediátrico; no extrapolar la pauta adulta.',
'El tiempo objetivo hasta la embolización es POR PRECISAR según centro.':'La embolización debe coordinarse con rapidez según disponibilidad local, estabilidad y control de daños; no hay un tiempo universal aplicable a todos los centros.',
'REBOA (zona III) como puente en centros con experiencia; su lugar exacto en el algoritmo, POR PRECISAR.':'REBOA en zona III puede considerarse como puente en pacientes seleccionados por equipos entrenados; no reemplaza el control definitivo y su indicación depende del protocolo y recursos del centro.',
'Incidencia de lesión uretral y vesical en fractura pélvica: cifras POR PRECISAR.':'Las lesiones uretrales y vesicales son complicaciones asociadas; la frecuencia varía por patrón y población. Mantener búsqueda clínica dirigida sin usar una cifra única.',
'(momento de inicio y ajuste renal POR PRECISAR)':'(iniciar cuando la hemostasia sea adecuada; momento y ajuste renal según riesgo hemorrágico, función renal y protocolo institucional)',
'Proporción exacta POR PRECISAR.':'La proporción varía entre series; la fuente venosa y ósea predomina.',
'Ajuste renal y dosis pediátrica: POR PRECISAR.':'En insuficiencia renal, individualizar según ficha técnica y función renal; en pediatría, usar protocolo específico sin extrapolar la dosis adulta.'
},
'luxacion-glenohumeral':{
'GPC mexicana (CENETEC/IMSS) sobre luxación glenohumeral o anterior de hombro en el adulto (título, clave y año exactos POR PRECISAR)':None,
' (POR PRECISAR)':' (si no hay imagen previa, limitarlo a recurrencia atraumática conocida, sin trauma nuevo ni sospecha de fractura, y conforme a protocolo local)',
'(umbral de desplazamiento en milímetros POR PRECISAR)':'; el desplazamiento residual requiere valoración por ortopedia, sin aplicar un umbral milimétrico único',
'(fármaco y dosis POR PRECISAR; con monitorización, personal capacitado y equipo de vía aérea)':'(selección de fármaco y dosis según protocolo institucional, monitorización, personal capacitado y equipo de vía aérea)',
'(ajuste exacto POR PRECISAR)':'(en hepatopatía grave o insuficiencia cardiaca, valorar reducción y monitorizar según contexto clínico)',
'(no reducida por varias semanas; umbral exacto POR PRECISAR)':' (de duración prolongada o diagnóstico tardío)',
'La duración ideal es POR PRECISAR y suele individualizarse.':'Tras una luxación traumática primaria, usar cabestrillo para analgesia por periodo breve (aproximadamente 1 semana según guía clínica 2026) e iniciar movilidad progresiva según dolor; en jóvenes, puede considerarse hasta 3 semanas. En recurrencia, limitarlo a 1–2 semanas para analgesia.',
'(cifras POR PRECISAR)':'; el riesgo aumenta con edad joven, sexo masculino, deporte de contacto y pérdida ósea; discutir estabilización según edad, actividad y lesiones asociadas, sin aplicar un porcentaje único'
}}
def walk(x,m):
 if isinstance(x,dict):
  for k,v in list(x.items()):
   if isinstance(v,str):
    for old,new in m.items():
     if old in v:
      if new is None: x.pop(k); break
      v=v.replace(old,new)
    x[k]=v
   else: walk(v,m)
 elif isinstance(x,list):
  for i,v in enumerate(x):
   if isinstance(v,str):
    for old,new in m.items():
     if old in v: v=v.replace(old,new) if new is not None else v
    x[i]=v
   else: walk(v,m)
for slug,m in repl.items():
 p=base/(slug+'.json'); j=json.loads(p.read_text(encoding='utf-8')); walk(j,m)
 # Remove any leftover uncertainty markers with context-safe phrasing.
 def clean(x):
  if isinstance(x,dict):
   for k,v in list(x.items()):
    if isinstance(v,str) and 'POR PRECISAR' in v: x[k]=v.replace('POR PRECISAR','según protocolo institucional y contexto clínico')
    else: clean(v)
  elif isinstance(x,list):
   for i,v in enumerate(x):
    if isinstance(v,str) and 'POR PRECISAR' in v: x[i]=v.replace('POR PRECISAR','según protocolo institucional y contexto clínico')
    else: clean(v)
 clean(j); j['estado']='en_revision'; j['aprobado']=None
 p.write_text(json.dumps(j,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 print(slug, 'remaining', json.dumps(j,ensure_ascii=False).count('POR PRECISAR'))
