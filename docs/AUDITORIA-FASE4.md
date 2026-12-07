# Auditoría clínica — Fase 4 (6 dic 2026)

Apps revisadas: **Cx v1.12, GyO v1.12, MI v1.12, Pedi v1.14, Anest v1.10, Geri v1.10**.
La hicieron dos agentes `auditor-clinico` (solo lectura) contra `docs/DECISIONES-MEDICO.md` y `docs/DOSIS-CANONICAS.md`.

**Regla:** nada de esta lista se cambia en las apps hasta que el médico apruebe cada punto. Cada punto aprobado se convierte en una fila nueva de `DECISIONES-MEDICO.md`. Los valores que no se pudieron verificar en la fuente original quedan como **POR PRECISAR**. Las cifras de la columna «Propuesta» son un borrador: antes de escribir la fila se verifican contra la guía original citada.

Prioridad: **Alta** = puede llevar a una dosis o conducta equivocada en guardia. **Media** = falta un tope, un ajuste o una cita. **Baja** = redacción o cita.

---

## Prioridad alta (para decidir primero)

**Estado (6 dic 2026):** los 12 aprobados por el médico («Sí, apruébalos», filas 50–61) y aplicados en Cx v1.13, GyO v1.13, MI v1.13, Pedi v1.15, Anest v1.11 y Geri v1.11. Pendiente: verificar en el original de RAPM las cifras de ASRA 2025 (fila 61). Los puntos de prioridad media y baja siguen esperando decisión.

| # | App | Línea | Hallazgo | Propuesta |
|---|---|---|---|---|
| A1 | Cx | 845, 2090 | **Parkland:** con ≥ 7 h transcurridas da todo el volumen de las primeras 8 h en 1 hora. No resta lo ya administrado. Usa 4 mL/kg/%SCQ. | Restar el volumen ya dado y repartir el resto en las horas que quedan. Usar 2 mL/kg/%SCQ en adultos (ATLS 10.ª/11.ª) y 3 mL/kg en niños. |
| A2 | GyO | 2148 | **Oxitocina** 20–40 UI IV sin dilución indicada (hemorragia posparto). | Indicar la dilución (p. ej. 20–40 UI en 1,000 mL a infusión) y prohibir el bolo IV rápido (FIGO/OMS 2023). |
| A3 | GyO | 2426 | **Sulfato de magnesio** sin ajuste en falla renal u oliguria. | Mantenimiento 1 g/h, o suspender, con creatinina > 1.1 o diuresis < 30 mL/h. Vigilar reflejos y FR (ACOG 2020). |
| A4 | MI | 2355 | **Nitrofurantoína** ofrecida en pielonefritis. | Quitarla de pielonefritis: no alcanza niveles en el riñón (IDSA 2025). |
| A5 | MI | 2375 | **Metformina 1,700 mg** con TFG 30–44. | Máximo 1,000 mg/día con TFG 30–44; no iniciar en ese rango (ADA 2026, KDIGO 2022). |
| A6 | MI | 3560 | **EHH y CAD:** la app usa glucosa > 320 para EHH y «y» entre criterios de CAD. El consenso ADA/EASD 2024 usa osmolalidad efectiva > 300 y «y/o». Hay una prueba del autodiagnóstico que fija el criterio viejo. | El médico decide si se pasa al consenso 2024. |
| A7 | Pedi | 2300–2302, 1742 | **Azitromicina en OMA con alergia:** 10 mg/kg/día durante 10 días en < 2 años, unas 3 veces la dosis total habitual. | 10 mg/kg el día 1 y 5 mg/kg los días 2–5 (máx. 500/250 mg), o 10 mg/kg × 3 días. AAP 2013 prefiere cefalosporina si la alergia no es grave. |
| A8 | Pedi | 2308–2309 | **Azitromicina en NAC con alergia:** 10 mg/kg/día × 5 días. | 10 mg/kg el día 1 y 5 mg/kg los días 2–5 (IDSA/PIDS 2011). |
| A9 | Geri | 2485, 4403, 3601 | **TFG prellenada en 65** en la receta: los candados renales pasan en verde y la receta imprime «TFG: 65» sin medición. | Campo vacío. Sin TFG: aviso «candado renal no evaluado» y no imprimir la TFG. |
| A10 | Geri | 4164, 3521, 2934 | **Ortogeriatría:** TFG 55 por defecto; propone enoxaparina 40 mg sin TFG real. | Igual que A9. |
| A11 | Anest | 759, 765–774 | **Peso ideal de Devine en niños** (piso de 10 kg, no válido < 152 cm): subdosifica relajantes. Ej.: 20 kg y 110 cm → rocuronio ISR 12 mg en vez de 24 mg. | Aviso o bloqueo en < 18 años o talla < 152 cm; usar peso real en pediatría (Miller 9.ª ed.). |
| A12 | Anest | 936–948, 1161 | **Ventanas de anticoagulantes** de ASRA 2018 con cita «2018/2025». La 5.ª ed. (2025) separa dosis baja y alta y cambia el reinicio tras retirar el catéter (≥ 24 h en dosis alta; la app dice 6 h). | Actualizar a ASRA 5.ª ed. 2025. Revisar los valores en el original: la fuente usada fue secundaria (POR PRECISAR). |

---

## Cx Assist v1.12

| # | Hallazgo | Propuesta | Prioridad |
|---|---|---|---|
| 1 | Parkland (ver A1). | — | Alta |
| 2 | Tramadol sin tope en > 75 años ni con TFG < 30. | Máx. 300 mg/día en > 75 años; TFG < 30: c/12 h, máx. 200 mg/día (DOSIS-CANONICAS). | Media |
| 3 | Sin aviso renal en amoxicilina-clavulanato 875, cefalexina y ciprofloxacino. | Agregar el ajuste por TFG. | Media |
| 4 | Piperacilina-tazobactam sin ajuste renal. | 2.25–3.375 g c/6–8 h según TFG. | Media |
| 5 | HDA variceal sin dosis de terlipresina u octreótido. | Agregar dosis (Baveno VII 2022). | Media |
| 6 | Índice de choque (fila 1 abierta). | Citar ATLS 11.ª ed. | Media |
| 7 | Vancomicina profiláctica sin dosis. | 15 mg/kg IV, 60–120 min antes (ASHP 2013). | Media |
| 8 | Enoxaparina sin fila canónica. | Crear fila (dosis por peso y TFG). | Media |
| 9 | Ketorolaco: el ajuste por edad debe aplicar desde los 65 años. | ≥ 65 años: 15 mg, máx. 60 mg/día. | Media |
| 10 | Diverticulitis: corte de drenaje en 4 cm. | 3 cm (WSES 2020 / ASCRS 2020). | Baja |
| 11 | Citas sin año. | Agregar año. | Baja |

## GyO Assist v1.12

| # | Hallazgo | Propuesta | Prioridad |
|---|---|---|---|
| 1 | Oxitocina sin dilución (ver A2). | — | Alta |
| 2 | MgSO4 sin ajuste renal (ver A3). | — | Alta |
| 3 | Hidralazina y labetalol: topes distintos a ACOG. | Alinear con ACOG 2020 (hidralazina máx. 20 mg acumulado por ciclo; labetalol máx. 300 mg). | Media |
| 4 | Aviso de AINE desde la semana 30. | Desde la semana 20 (FDA 2020, oligohidramnios). | Media |
| 5 | Ectópico: corte de 4 cm para metotrexato. | 3.5 cm (ACOG 2018). | Media |
| 6 | Lista RCOG de riesgo de ETV incompleta; enoxaparina sin dosis por peso. | Completar (RCOG GTG 37a 2015). | Media |
| 7 | Tramadol sin aviso en lactancia ni topes. | Aviso (FDA 2017) y topes. | Media |
| 8 | SGB con cultivo positivo condicionado a ≥ 18 h de ruptura. | Con cultivo positivo, profilaxis siempre (ACOG 2020). | Media |
| 9 | Vancomicina sin dosis; gentamicina sin ajuste renal. | Agregar. | Media |
| 10 | Nifedipino sin máximo; corticoides no excluyen DM pregestacional como precaución. | Agregar máximo y aviso. | Media |
| 11 | Sepsis: líquidos a 30 mL/kg. | En embarazo, bolos de 1–2 L con reevaluación (SMFM 2023). | Media |
| 12 | Ganancia de peso IOM en gemelar con bajo peso. | Sin rango IOM: POR PRECISAR. | Baja |
| 13 | Citas por actualizar. | — | Baja |
| 14 | Solo existe la tableta de AAS 100 mg: no se puede armar 150 mg. | Agregar presentación o indicación 150 mg. | Baja |

## MI Assist v1.12

| # | Hallazgo | Propuesta | Prioridad |
|---|---|---|---|
| 1 | Nitrofurantoína en pielonefritis (ver A4). | — | Alta |
| 2 | Metformina 1,700 mg con TFG 30–44 (ver A5). | — | Alta |
| 3 | Cortes de EHH y CAD (ver A6). | — | Alta |
| 4 | TEP: clases de riesgo. | Alinear con ESC 2019 (bajo, intermedio-bajo, intermedio-alto, alto). | Media |
| 5 | Gluconato de calcio 10 mL vs 30 mL. | 30 mL al 10 % en hiperkalemia con cambios en ECG (KDIGO/UK Kidney 2023). | Media |
| 6 | CHA₂DS₂-VASc. | ESC 2024 usa CHA₂DS₂-VA (sin sexo). | Media |
| 7 | Ajustes renales faltantes en la receta; atorvastatina. | Agregar. | Media |
| 8 | MgSO4 sin ajuste renal. | Agregar. | Media |
| 9 | NaCl 3 % en bolo sin condicionar a síntomas. | Solo con síntomas moderados o graves (ESE 2014). | Media |
| 10 | Azitromicina: duración. | 500 mg × 3 días o 500/250 × 5. | Media |
| 11 | Umbral de transfusión en SCA. | Hb < 10 en IAM (MINT 2023). | Media |
| 12 | Albúmina sin máximo. | Agregar. | Baja |
| 13 | Enoxaparina sin fila canónica. | Crear fila. | Media |
| 14 | Citas (GOLD 2026 y otras). | Actualizar. | Baja |

## Pedi Assist v1.14

Ya cumple: amoxicilina en OMA (fila 25), paracetamol (fila 26), adrenalina IM (fila 14). Siguen pendientes de antes: paracetamol entre 44.5 y 50 kg y el tope de `amoxiclav_oma`.

| # | Línea | Hallazgo | Propuesta | Prioridad |
|---|---|---|---|---|
| 0 | 879 | Anafilaxia: líquidos y adyuvantes POR PRECISAR. | Cristaloide 10–20 mL/kg repetible si hay hipotensión (EAACI 2021; PALS). Difenhidramina 1 mg/kg IV, máx. 50 mg, solo para piel. Esteroide no rutinario (AAAAI/ACAAI 2023). | Media |
| 1 | 2300–2302 | Azitromicina en OMA (ver A7). | — | Alta |
| 2 | 2308–2309 | Azitromicina en NAC (ver A8). | — | Alta |
| 3 | 2022, 2051 | Hoja PALS: D10 2.5 mL/kg, pero cita PALS 2020 (0.5–1 g/kg = 5–10 mL/kg). | El médico decide: 2 mL/kg (APLS) y cambiar cita, o 5 mL/kg. | Media |
| 4 | 2181–2183 | Ictericia < 24 h: «fototerapia intensiva inmediata» sin bilirrubina. | Bilirrubina urgente y fototerapia según umbral (AAP 2022). | Media |
| 5 | 2186–2189 | Umbral de bilirrubina simplificado (17.5 fijo, sin < 35 SDG, exanguino = umbral + 4). | Tabla AAP 2022 por hora y SDG; valores POR PRECISAR. | Media |
| 6 | 1747, 2081, 2326 | Prednisolona con tope 40–60 mg sin corte por edad. | GINA: < 2 años 20 mg, 2–5 años 30 mg, 6–11 años 40 mg (como el Recetario, fila 9b). | Media |
| 7 | 2080 | Metilprednisolona sin máximo; ipratropio sin dosis. | Máx. 60 mg/día; ipratropio 250 mcg c/20 min × 3 (GINA 2025). | Media |
| 8 | 1746 | Metronidazol 30 mg/kg/día para giardia y amiba. | Giardia 15 mg/kg/día (máx. 250 mg/dosis); amiba 35–50 mg/kg/día (máx. 750 mg/dosis) (Red Book 2024). | Media |
| 9 | 2330–2332 | IVU < 3 meses: dice hospitalizar pero sale la receta oral. | Bloquear la receta en < 3 meses (AAP 2011/2016). | Media |
| 10 | 2293–2296 | Faringitis: azitromicina 10 mg/kg y receta sin prueba positiva. | 12 mg/kg × 5 días, máx. 500 mg (IDSA 2012); solo con prueba positiva (filas 9 y 9b). | Media |
| 11 | 1772–1775 | Fármaco «Personalizado» sin tope y c/8 h fijo. | Pedir tope e intervalo, o aviso «sin tope verificado». | Media |
| 12 | 2296–2338 | Protocolos sin guía ni año. | Agregar citas; claves GPC POR PRECISAR. | Media |
| 13 | 654, 879, 2011 | Cita PALS 2020; ya hay AHA 2025. | Confirmar dosis con AHA 2025. | Media |
| 14 | 1993–1997 | «Neumococo 13v»; PRONAM 2025 usa la de 20 serotipos. | Esquema POR PRECISAR (CeNSIA). | Baja |
| 15 | 698 | Clave GPC de diarrea y Plan B 75–100 mL/kg. | Clave SSA-156-08 y 50–100 mL/kg (fila 44, NOM-031). | Baja |
| 16 | 943, 637, 923 | Citas imprecisas (Wood-Downes atribuida a AAP; GPC sin clave; GINA 2024). | AAP 2014 (Ralston), claves y GINA 2025. | Baja |
| 17 | 1756 | Doxiciclina bloqueada en < 8 años. | Red Book 2024 la permite ≤ 21 días (rickettsiosis). Decide el médico. | Baja |
| 18 | 3073 | Privacidad: la imagen va a la IA sin aviso de recorte. | Aviso obligatorio de recorte, como Anest. | Media |

## Anest Assist v1.10

| # | Línea | Hallazgo | Propuesta | Prioridad |
|---|---|---|---|---|
| 1 | 759, 765–774 | Peso ideal en niños (ver A11). | — | Alta |
| 2 | 936–948 | ASRA 2018 (ver A12). | — | Alta |
| 3 | 789 | Lidocaína IV hasta 2 mg/kg/h. | Bolo ≤ 1.5 mg/kg y perfusión ≤ 1.5 mg/kg/h por peso ideal, máx. 24 h (Foo, Anaesthesia 2021). | Media |
| 4 | 1201–1202 | Equianalgesia con buprenorfina (×30) y nalbufina (×3). | Quitar o avisar (CDC 2022; la nalbufina precipita abstinencia). | Media |
| 5 | 899–904 | Líquidos: repone 50 % del ayuno en 1 h y «tercer espacio» 2–6 mL/kg/h. | Balance cercano a cero (ERAS; ASA Fasting 2023). | Media |
| 6 | 1395 | Tramadol sin tope en > 75 años; bloquea con TFG < 30. | Alinear con DOSIS-CANONICAS (c/12 h, máx. 200 mg/día). | Media |
| 7 | 1390–1399 | Sin candado de edad: ketorolaco, diazepam, clonazepam en ≥ 65 años. | Aviso Beers 2023; ketorolaco 15 mg, máx. 60 mg/día. | Media |
| 8 | 742–751, 1465 | Sin ficha activa, la receta usa al paciente DEMO (Cr 0.9, 75 kg). | Desactivar la receta sin ficha real. | Media |
| 9 | 925 | Reversión: atropina = 0.5 × neostigmina; neostigmina en bloqueo moderado. | Solo en bloqueo mínimo (TOFR 0.4–0.9); atropina 0.015–0.02 mg/kg (ASA 2023). | Baja |
| 10 | 1354, 1359 | Cesárea: GPC sin clave; oxitocina 5–10 UI/h. | Bolo 1–3 UI e infusión 2.5–7.5 UI/h (Heesen 2019). | Baja |
| 11 | 1239, 1280 | DAS 2015 y «ACLS 2020/2025». | DAS 2025 y AHA 2025 (verificar). | Baja |
| 12 | 1789–1791 | Privacidad: `aiKnown()` vacío; el nombre de la receta no se pasa como dato conocido. | Pasar `rx-px-name` a `known.nombre`. | Media |

## Geri Assist v1.10

Ya cumple: enoxaparina 20 mg con TFG < 30 (fila 48).

| # | Línea | Hallazgo | Propuesta | Prioridad |
|---|---|---|---|---|
| 1 | 2485, 4403, 3601 | TFG prellenada en 65 (ver A9). | — | Alta |
| 2 | 4164, 3521 | Ortogeriatría con TFG 55 por defecto (ver A10). | — | Alta |
| 3 | 3701, 2071 | ACB: quetiapina con 1 (la escala le da 3); tramadol con 2 no está en la escala. | Quetiapina = 3; tramadol POR PRECISAR. | Media |
| 4 | 3712–3713 | Tramadol y clonazepam: «Fracción III» en la presentación contra «Grupo II» en `ctrl`. | Quitar «Fracción III». | Media |
| 5 | 3712 | Tramadol sin máximo diario. | 300 mg/día en > 75 años; TFG < 30: c/12 h, máx. 200 mg/día. | Media |
| 6 | 3383–3389, 3669 | Metas por CFS: HbA1c 8.0–8.5 % y PA 140–150/90 sin fila aprobada. | Alinear con ADA 2026 sec. 13 y AHA/ACC 2025, o fila nueva. | Media |
| 7 | 3719–3792, 1828 | Protocolos sin guía ni año; «CENETEC GPC VGI» sin clave. | Citar Beers 2023, STOPP/START v3 2023; claves GPC POR PRECISAR. | Media |
| 8 | 3700, 3703, 3716 | Avisos Beers incompletos (sertralina, donepezilo, sulfonilureas). | Completar textos. | Baja |
| 9 | 3440, 3537 | TUG «> 12 s» (STEADI: ≥ 12 s); Hb > 9 en cardiopatía isquémica. | Ajustar corte; Hb < 10 en IAM (MINT 2023). | Baja |
| 10 | 4806–4808, 5116 | Privacidad: `aiKnown()` vacío; la imagen no se revisa. | Pasar `px.nombre` y aviso de recorte. | Media |

---

## Privacidad (resumen)

- **Cx, GyO y MI:** bien. Las fotos dependen de la casilla `vision-pii-confirm`.
- **Pedi:** falta el aviso de recorte antes de mandar una imagen.
- **Anest y Geri:** el nombre del paciente de la receta no se pasa como «dato conocido» al filtro; hoy depende solo del detector general. Geri tampoco avisa antes de mandar imagen.

Estos tres arreglos de privacidad no cambian dosis ni criterios: se pueden hacer sin fila clínica, pero van como versión propia de cada app.

## Fuentes citadas por los auditores

- ASRA 5.ª ed. (Kopp, RAPM 2025).
- PRONAM Vacunación a lo largo de la vida (DOF 2025).
- Lineamientos de la temporada invernal 2025-2026 (SSA).
- Las demás guías se citan en cada fila; todo valor sin verificar en el original queda POR PRECISAR.
