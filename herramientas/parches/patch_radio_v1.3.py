import re,io
P='apps/radio/index.html'; S='apps/radio/sw.js'
h=open(P,encoding='utf-8',newline='').read(); s=open(S,encoding='utf-8',newline='').read()
def rep(txt,v,n,veces):
    assert txt.count(v)==veces,(v[:70],txt.count(v),veces)
    return txt.replace(v,n)
cit={
"birads":("ACR BI-RADS Atlas, 5.ª edición (2013).","Marco nacional: NOM-041-SSA2-2011 (DOF 09/06/2011; exige reporte BI-RADS) e IMSS-232-09 Cáncer de mama, 2.º y 3.er nivel (año POR PRECISAR)."),
"tirads":("ACR TI-RADS 2017 (Tessler et al., J Am Coll Radiol 2017).","Marco nacional: IMSS-354-09 Nódulo tiroideo (2009); esa guía no usa TI-RADS, se cita solo como marco."),
"lirads":("ACR CT/MRI LI-RADS v2018.","Sin GPC mexicana; marco nacional: II Consenso Mexicano de carcinoma hepatocelular, Rev Gastroenterol Mex 2022."),
"lungrads":("ACR Lung-RADS v2022 (tamizaje con TC de baja dosis).","Marco nacional: GPC-IMSS-030-19 Cáncer pulmonar de células no pequeñas (2019; tamizaje con TC de baja dosis; URL POR PRECISAR)."),
"pirads":("ACR/ESUR PI-RADS v2.1 (Turkbey et al., Eur Urol 2019).","Marco nacional: GPC-IMSS-140-08 Cáncer de próstata (actualización 2018)."),
"orads":("ACR O-RADS US v2022.","Marco nacional: GPC-SS-511-2022 Tumores anexiales benignos (POR PRECISAR)."),
"bosniak":("Clasificación de Bosniak 2019 (Silverman et al., Radiology 2019).","Sin GPC mexicana."),
"fleischner":("Fleischner Society 2017: nódulos pulmonares incidentales (MacMahon et al., Radiology 2017).","Sin GPC mexicana."),
"yod":("ACR–NKF Consensus Statement 2020 sobre contraste yodado y función renal (Davenport et al., Radiology 2020); metformina según ACR Manual on Contrast Media (versión web vigente, 2026).","Sin GPC mexicana."),
"pre":("ACR Manual on Contrast Media (versión web vigente, 2026): premedicación por reacción alérgica previa (esquemas electivos y acelerado).","Sin GPC mexicana."),
"gd":("ACR Manual on Contrast Media (versión web vigente, 2026): grupos de agentes (I y II; gadoxetato reclasificado a II por el ACR en abril de 2024) y fibrosis sistémica nefrogénica (FSN).","Sin GPC mexicana."),
"emb":("ACOG Committee Opinion 723 (2017), tabla 2, y ACR–SPR Practice Parameter for Imaging Pregnant or Potentially Pregnant Patients with Ionizing Radiation (2018).","Marco nacional: NOM-229-SSA1-2002 (DOF 15/09/2006; num. 18.18: investigar embarazo); vigencia 2026 POR PRECISAR."),
}
for k,(o,c) in cit.items():
    h=rep(h,'<strong>Guía vigente:</strong> '+o+'</div>','<strong>Guía vigente:</strong> '+o+' '+c+'</div>',1)
    h=rep(h,'"'+o+'"]','"'+o+' '+c+'"]',1)
for a,b,n in [
 ('Radio Assist v1.2 · Tema','Radio Assist v1.3 · Tema',1),
 ('RAD · v1.2','RAD · v1.3',1),
 ('<strong>Radio Assist v1.2</strong>','<strong>Radio Assist v1.3</strong>',1),
 ('Ajustes · Radio Assist v1.2','Ajustes · Radio Assist v1.3',1),
 ('version: "1.2"','version: "1.3"',1),
 ('(52 pruebas)','(53 pruebas)',1),
 ('Ejecutar pruebas (52)','Ejecutar pruebas (53)',1),
 ('& 52 PRUEBAS','& 53 PRUEBAS',1),
 ('// 52 Pruebas','// 53 Pruebas',1)]:
    h=rep(h,a,b,n)
nueva='''          ["v1.3: marco nacional — BI-RADS cita NOM-041-SSA2-2011, embarazo cita NOM-229-SSA1-2002 y ninguna fuente contiene cenetec-difusion", () => GUIAS.birads[1].indexOf("NOM-041-SSA2-2011") !== -1 && GUIAS.emb[1].indexOf("NOM-229-SSA1-2002") !== -1 && Object.keys(GUIAS).every((k) => GUIAS[k][1].indexOf("cenetec-difusion") === -1) && document.documentElement.innerHTML.indexOf("cenetec-" + "difusion") === -1],
'''
anchor='          ["CACHE_NAME de sw.js es radio-assist-v'
h=rep(h,anchor,nueva+anchor,1)
s=rep(s,'Radio Assist v1.2','Radio Assist v1.3',1)
s=rep(s,'"radio-assist-v1.2"','"radio-assist-v1.3"',1)
open(P,'w',encoding='utf-8',newline='').write(h); open(S,'w',encoding='utf-8',newline='').write(s)
print('ok')
