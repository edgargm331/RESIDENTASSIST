titles=json.loads((p/'tyo.json').read_text(encoding='utf8'))[0]['temas']
blocks='\n\n'.join((d/f'lessons{i}.txt').read_text(encoding='utf8').strip() for i in ['','2']).split('\n\n')
alltopics=[]
scripts=[]
for i,b in enumerate(blocks):
 lines=b.splitlines()
 slug,hook,intro=lines[0].split('|')
 slug='bases-'+slug
 secs=[dict(titulo=x.split('|')[0],puntos=x.split('|')[1:]) for x in lines[1:4]]
 facts=[x.split('|') for x in lines[5:17]]
 cards=[dict(id=f't{j+1}',f=f,r=(a+'. ' if not a.lower() in r.lower() and j!=1 or i!=4 and j==1 else '')+r) for j,(a,f,r) in enumerate(facts)]
 questions=[]
 for j,line in enumerate(lines[17:25]):
  k,q=line.split('|')
  k=int(k)-1
  opts=[dict(t=facts[l][0],ok=l==k,e=facts[l][2]) for l in range(k//4*4,k//4*4+4)]
  questions.append(dict(id=f'p{j+1}',pregunta=q,opciones=opts))
 c=lines[25].split('|')
 assert len(c)==12
 nodes={}
 for j in range(2):
  a=1+j*5
  nodes['n'+str(j)]=dict(texto=c[a],opciones=[dict(t=c[a+1+2*l],fb=c[a+2+2*l],ir='fin' if j else 'n1',ok=j==l) for l in range(2)])
 nodes['fin']=dict(fin=True,texto=c[-1])
 refs=[]
 for x in lines[26:]+(['2018|Recent updates for biomaterials used in total hip arthroplasty|PMC6280401'] if i==4 else []):
  year,name,key=x.split('|')
  url=('https://pmc.ncbi.nlm.nih.gov/articles/' if key.startswith('PMC') else 'https://www.ncbi.nlm.nih.gov/books/' if key.startswith('NBK') else 'https://pubmed.ncbi.nlm.nih.gov/')+key+'/'
  refs.append(dict(nombre=name,anio={'NBK547735':2024,'NBK544247':2022}.get(key,int(year)),url=url))
 title=titles[i].split(':')[0]
 alltopics.append(dict(esquema=1,slug=slug,titulo=title,anio='R1',bloque=1,numero=i+1,minutos=4,estado='borrador',aprobado=None,guias=refs,resumen=dict(intro=intro,secciones=secs,perlas=[lines[4]]),preguntaInicial=hook,tarjetas=cards,preguntas=questions,caso=dict(titulo=c[0],inicio='n0',nodos=nodes)))
 scripts.append(dict(slug=slug,scenes=[[hook,intro]]+[[sec['titulo'],*sec['puntos']] for sec in secs]+[['Para recordar',lines[4]]]))
(p/'tyo-r1-b1.json').write_text(json.dumps(alltopics,indent=2,ensure_ascii=False)+'\n',encoding='utf8')
(d/'scripts.json').write_text(json.dumps(scripts,ensure_ascii=False),encoding='utf8')