# ORL Assist v1.3: cita de la GPC mexicana como «Marco nacional». Solo citas; sin cambios clínicos.
import io
R = r"C:\Users\52445\residentassist\apps\orl"
def rd(p): return io.open(p, encoding="utf-8", newline="").read()
h = rd(R + r"\index.html"); s = rd(R + r"\sw.js")
def rep(txt, viejo, nuevo, veces):
    n = txt.count(viejo); assert n == veces, (viejo[:70], n, veces)
    return txt.replace(viejo, nuevo)
# versión
h = rep(h, 'ORL Assist v1.2 · Tema', 'ORL Assist v1.3 · Tema', 1)
h = rep(h, 'ORL · v1.2</span>', 'ORL · v1.3</span>', 1)
h = rep(h, '<strong>ORL Assist v1.2</strong>', '<strong>ORL Assist v1.3</strong>', 1)
h = rep(h, 'Ajustes · ORL Assist v1.2', 'Ajustes · ORL Assist v1.3', 1)
h = rep(h, 'version: "1.2", prefix', 'version: "1.3", prefix', 1)
# contador
h = rep(h, '(67 pruebas)', '(68 pruebas)', 1)
h = rep(h, 'Ejecutar pruebas (67)', 'Ejecutar pruebas (68)', 1)
h = rep(h, '& 67 PRUEBAS', '& 68 PRUEBAS', 1)
h = rep(h, '// 67 Pruebas Determinísticas', '// 68 Pruebas Determinísticas', 1)
# citas
h = rep(h, 'AAO-HNSF VPPB, actualización 2017. GPC CENETEC: POR PRECISAR."', 'AAO-HNSF VPPB, actualización 2017. Marco nacional: GPC IMSS-410-10 VPPB en el adulto (2010); solo cubre VPPB, para HINTS no hay GPC mexicana."', 1)
h = rep(h, 'Otolaryngol Head Neck Surg 2020. GPC CENETEC: POR PRECISAR."', 'Otolaryngol Head Neck Surg 2020. Marco nacional: GPC IMSS-180-09 Epistaxis (2009)."', 1)
h = rep(h, 'GPC CENETEC Otitis media aguda: clave y año POR PRECISAR."', 'Marco nacional: GPC IMSS-496-11 Otitis media aguda en la edad pediátrica (2011); URL oficial: POR PRECISAR."', 1)
h = rep(h, '(actualización 2022: POR PRECISAR confirmar). GPC CENETEC: POR PRECISAR."', '(actualización 2022: POR PRECISAR confirmar). Marco nacional: GPC IMSS-438-11 Otitis externa aguda en adultos (2011). Dosis según AAO-HNSF 2014; la GPC IMSS-438-11 usa otro esquema."', 1)
h = rep(h, 'GPC CENETEC Faringoamigdalitis aguda: clave y año POR PRECISAR."', 'Marco nacional: GPC IMSS-073-08 Faringoamigdalitis aguda (2009; revisión 2014: POR PRECISAR). Dosis según IDSA 2012; la GPC IMSS-073-08 usa otro esquema."', 1)
h = rep(h, 'Clin Otolaryngol 2012 (revisiones). GPC CENETEC: POR PRECISAR."', 'Clin Otolaryngol 2012 (revisiones). Marco nacional: GPC IMSS-326-10 Absceso profundo de cuello (2009); que cubra el absceso periamigdalino a detalle: POR PRECISAR."', 1)
h = rep(h, 'Pediatrics 2013. GPC CENETEC: POR PRECISAR."', 'Pediatrics 2013. Marco nacional: GPC IMSS-080-08 Sinusitis aguda en el adulto (año POR PRECISAR) e IMSS-261-10 en niños (2010). Dosis según AAO-HNSF 2015; la GPC IMSS-080-08 usa otro esquema."', 1)
h = rep(h, 'House y Brackmann, Otolaryngol Head Neck Surg 1985."', 'House y Brackmann, Otolaryngol Head Neck Surg 1985. Marco nacional: GPC IMSS-066-08 Parálisis de Bell (2008; actualización 2010: POR PRECISAR). Dosis según AAO-HNSF 2013; la GPC IMSS-066-08 usa otro esquema."', 1)
h = rep(h, 'Chandrasekhar et al., Otolaryngol Head Neck Surg 2019."', 'Chandrasekhar et al., Otolaryngol Head Neck Surg 2019. Marco nacional: GPC IMSS-416-10 Hipoacusia sensorineural súbita idiopática (2010)."', 1)
h = rep(h, 'promedio de 500, 1000, 2000 y 4000 Hz del mejor oído)."', 'promedio de 500, 1000, 2000 y 4000 Hz del mejor oído). Sin GPC mexicana. Grados según OMS 2021 (IMSS-416-10 usa otros cortes)."', 1)
# prueba nueva
t = '''["v1.3: cada protocolo con GPC mexicana la cita como Marco nacional con clave IMSS-xxx y año; ninguna fuente menciona el sitio de CENETEC", () => {
            const con = ["hints", "epistaxis", "oma", "oea", "faringo", "apa", "rsa", "bell", "hsn"];
            const okGpc = con.every((k) => /Marco nacional: GPC IMSS-\d{3}-\d{2}[^.]*\(\d{4}/.test(ORL_TOPICS[k].fuente));
            const okDom = Object.keys(ORL_TOPICS).every((k) => ORL_TOPICS[k].fuente.toLowerCase().indexOf("cenetec") === -1);
            const okDif = ["oea", "faringo", "rsa", "bell"].every((k) => /Dosis según [^;]+; la GPC IMSS-\d{3}-\d{2} usa otro esquema/.test(ORL_TOPICS[k].fuente)) && ORL_TOPICS.audio.fuente.indexOf("Grados según OMS 2021 (IMSS-416-10 usa otros cortes)") !== -1;
            return okGpc && okDom && okDif;
          }],
          '''
h = rep(h, '["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {', t + '["Cada tema muestra su fuente visible con guía y año (o POR PRECISAR)", () => {', 1)
s = rep(s, 'ORL Assist v1.2', 'ORL Assist v1.3', 1)
s = rep(s, '"orl-assist-v1.2"', '"orl-assist-v1.3"', 1)
io.open(R + r"\index.html", "w", encoding="utf-8", newline="").write(h)
io.open(R + r"\sw.js", "w", encoding="utf-8", newline="").write(s)
print("ok")
