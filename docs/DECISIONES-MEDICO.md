# Bitácora de decisiones del médico

> **Regla (PLAN-MAESTRO c.7):** sin una fila aquí no se cambia ninguna dosis ni criterio. Lo que diga un agente no cuenta como aprobación.
> Cada decisión nueva es una fila nueva al final; las filas viejas no se editan. Si una decisión se revoca, se agrega otra fila que lo diga.
> Responsable clínico: Dr. Edgar Leonardo Garduño Martínez.
>
> **Columna «Decisión»:** entre comillas «…» van las palabras literales del médico. Sin comillas va el resumen fiel de lo que eligió entre las opciones que se le dieron; la fuente es el documento o commit indicado.
> **Reconstrucción:** las filas del 2 al 5 dic 2026 se reconstruyeron el 5 dic 2026 desde los commits, `docs/Resident-Assist-plan.md`, `docs/TRASPASO.md` y las propuestas. Desde la Fase 0, cada fila se escribe el mismo día de la decisión.

| # | Fecha | App | Pregunta | Decisión | Versión que la aplica | Fuente |
|---|---|---|---|---|---|---|
| 1 | 2 dic 2026 | Cx | ¿Qué define la clase ATLS de choque? | La tabla de signos manda; el índice de choque ≥ 1.4 ya no sube a clase IV y se muestra como aviso de transfusión masiva (Mutschler 2013). El resto del índice (≥ 0.9 / ≥ 1.0) sigue pendiente | Cx v1.2 | Resident-Assist-plan.md |
| 2 | 2 dic 2026 | Anest | ¿Se conserva el botón SOS al homologar? | Sí, como píldora roja con sirena | Anest v1.2 | Resident-Assist-plan.md |
| 3 | 2 dic 2026 | TyO | Mudanza de TyO | Datos migrados por el médico a `apps/tyo/`; el original queda solo como respaldo propio | Hub (tarjeta `./apps/tyo/`) | Resident-Assist-plan.md |
| 4 | 3 dic 2026 | Puente | ¿Está desplegado el v33? | Confirmado en Cloudflare | Puente v33 (ae09d06) | CLAUDE.md |
| 5 | 3 dic 2026 | Todas | Tipografía clásica (Stitch) | Refinamiento propio del médico. Después se aplicó como sistema de diseño `ra-ds-1.0.css` (Crimson Pro + Commissioner, fuentes locales OFL) | Hub y 17 apps (f34731a, otra sesión) | Memoria y commit |
| 6 | 4 dic 2026 | Recetario y apps con receta | Grupos de controlados (LGS art. 226) | Tramadol y benzodiacepinas en Grupo II; fenobarbital en Grupo III; metilfenidato y buprenorfina en Grupo I (bloqueados). Zolpidem como II y tapentadol como I: POR PRECISAR | Recetario v1.2, MG v1.5.5, Cx v1.8, GyO/MI/Pedi v1.7, Psiq v1.6, Geri v1.5, Anest v1.6. **Falta TyO** | TRASPASO.md |
| 7 | 4 dic 2026 | Recetario | Plantillas por padecimiento | Faringoamigdalitis con Centor ≥ 4 o prueba positiva; OMA del adulto con amoxicilina-clavulanato; valaciclovir opcional en Bell; lumbalgia según ACP 2017, sin paracetamol y con omeprazol opcional | Recetario v1.11 | TRASPASO.md |
| 8 | 4 dic 2026 | MG | Cita de la guía de HTA | AHA/ACC 2025 (sustituye a ACC/AHA 2017); ESC 2024 | MG v1.5.8 | TRASPASO.md |
| 9 | 4 dic 2026 | Recetario | Plantillas pediátricas por peso | Paracetamol 15 mg/kg c/6 h (tope 1,000 mg por toma; 2,000 mg/día si < 50 kg); amoxicilina faringo 50 mg/kg/día c/12 h; OMA 85 mg/kg/día; azitromicina 12 mg/kg/día × 5 (tope 500 mg) | Recetario v1.12 | PLAN-RECETARIO.md |
| 9b | 4 dic 2026 | Recetario | Pendientes clínicos de v1.12 | Amoxicilina en OMA pediátrica: tope de 2,000 mg por toma y 4,000 mg/día (AAP 2013); prednisolona en asma con tope GINA por edad (20 / 30 / 40 mg/día); faringo en niños solo con prueba positiva; metocarbamol en lumbalgia del adulto 1,500 mg c/6 h × 3 días; citas de IVU (AAP 2011) y piel (IDSA 2014) | Recetario v1.13 | PLAN-RECETARIO.md |
| 10 | 4 dic 2026 | Todas | Estilo visual | «Suave», con la misma paleta y las mismas fuentes | Recetario v1.16, Hub v0.10 y las demás | Resident-Assist-plan.md |
| 11 | 5 dic 2026 | MG | Lípidos | «Sí, apruebo lípidos». Después eligió migrar de ACC/AHA 2018 a ACC/AHA 2026 con PREVENT | MG v1.6.1 | 5d7ff6c, PROPUESTA-MG-v1.6.1-ACC2026.md |
| 12 | 5 dic 2026 | Derma | Alcance de la app | Con Recetario y foto con IA; «Apruebo esquemas Derma» | Derma v1.0 | PROPUESTA-DERMA-v1.0.md |
| 13 | 5 dic 2026 | UCI | Alcance de la app | Sin Recetario; «Apruebo criterios UCI» | UCI v1.0 | PROPUESTA-CRITICA-v1.0.md |
| 14 | 5 dic 2026 | Urg, Derma | Tope pediátrico de adrenalina IM en anafilaxia | 0.3 mg en menores de 12 años (WAO 2020) | Urg v1.7, Derma v1.1 | 34b6fdb, 9ded9c8 |
| 15 | 5 dic 2026 | Recetario, Derma | Corticoide de potencia media para la dermatitis moderada | Agregar mometasona 0.1 % crema; sin edad capturada, la app propone potencia baja | Recetario v1.18, Derma v1.1 | f5bb22f, 9ded9c8 |
| 16 | 5 dic 2026 | UCI | Rangos de midazolam y fentanilo en perfusión | Mantener los rangos de Urg, como criterio del médico | UCI v1.1 | 19f97c6 |
| 17 | 5 dic 2026 | MG | Estatinas en ERC | Tope renal según KDIGO 2013 (bloqueo ⛔ por TFG) | MG v1.6.2 | caa49de |
| 18 | 5 dic 2026 | MG | Metas de glucosa del adulto mayor | ADA 2026 Tabla 13.1, en ayuno: 80–130 / 90–150 / 100–180 mg/dL según estrato | MG v1.6.2 | caa49de |
| 19 | 5 dic 2026 | MG | Meta de PA en seguimiento de HTA | < 130/80, alentando PAS < 120; casilla «frágil o ≥ 85 años» para meta individualizada | MG v1.6.4 | PROPUESTA-MG-v1.6.3-HTA.md |
| 20 | 5 dic 2026 | MG | Etapa 1 sin ECV, DM ni ERC | Fármaco si PREVENT de ECV total ≥ 7.5 % (captura manual) | MG v1.6.4 | PROPUESTA-MG-v1.6.3-HTA.md |
| 21 | 5 dic 2026 | MG | Etapa 2 | Combinación inicial IECA/ARA2 + amlodipino; clortalidona como tercer fármaco | MG v1.6.4 | PROPUESTA-MG-v1.6.3-HTA.md |
| 22 | 5 dic 2026 | MG | HTA resistente | Espironolactona solo con TFG ≥ 45 y K ≤ 4.5; 25 mg, máx. 50 mg | MG v1.6.4 | PROPUESTA-MG-v1.6.3-HTA.md |
| 23 | 5 dic 2026 | Study | Síndrome compartimental y rescate en casos | «Corazón y no cuenta»: extremidad a la altura del corazón; corregir tras un error no cuenta como acierto | Study v0.1.1 | Resident-Assist-plan.md |
| 24 | 5 dic 2026 | Todas | Plan maestro | «Sí, arranca Fase 0» | Fase 0 (docs) | Esta sesión |
| 25 | 5 dic 2026 | Pedi, ORL, Recetario | Tope de amoxicilina en OMA pediátrica | «Apruebo las 6» → 2,000 mg por toma y 4,000 mg/día (AAP 2013), igual que el Recetario v1.13 | Fase 1 | PLAN-MAESTRO d) F1-1 |
| 26 | 5 dic 2026 | Pedi, ORL | Paracetamol pediátrico | «Apruebo las 6» → 15 mg/kg por toma, máx. 1,000 mg por toma, 75 mg/kg/día, nunca > 4 g/día | Fase 1 | PLAN-MAESTRO d) F1-2 |
| 27 | 5 dic 2026 | TyO | Metocarbamol | «Apruebo las 6» → TyO conserva 500–750 mg c/8 h (otra indicación) y se documenta | Fase 1 (solo documentación) | PLAN-MAESTRO d) F1-3 |
| 28 | 5 dic 2026 | MG | Metocarbamol en mayores de 65 años | «Apruebo las 6» → aviso de Beers 2023, sin bloqueo | Fase 1 | PLAN-MAESTRO d) F1-4 |
| 29 | 5 dic 2026 | Recetario | Estatinas en ERC en el catálogo | «Apruebo las 6» → el catálogo adopta la regla renal de MG (fila 17) | Fase 1 | PLAN-MAESTRO d) F1-5 |
| 30 | 5 dic 2026 | TyO | Grupo del tramadol | «Apruebo las 6» → Grupo II (LGS, reforma DOF 15 ene 2026), igual que las demás apps | Fase 1 | PLAN-MAESTRO d) F1-6 |
| 31 | 5 dic 2026 | Urg | ¿Tramadol de Urg a Grupo II? | «Sí, Urg a Grupo II» → Grupo II con los requisitos del art. 226 fr. II (receta retenida, vigencia 30 días, máx. 2 presentaciones), igual que el Recetario | Urg v1.8 | Revisión de la Fase 1 |
| 32 | 5 dic 2026 | MG | ¿«Grado» → «Etapa» en la calculadora de PA? | «Apruebo ambas» → «Etapa 1/2» (AHA/ACC 2025) | MG v1.6.6 | PLAN-MAESTRO d) F2-1 |
| 33 | 5 dic 2026 | MG | HTA en el embarazo | «Apruebo ambas» → labetalol primero; nifedipino de liberación prolongada como alternativa; no amlodipino | MG v1.6.7 | PLAN-MAESTRO d) F2-2 |
| 34 | 5 dic 2026 | MG | Dosis de labetalol y nifedipino LP en HTA del embarazo | «Sí, apruebo» → labetalol 100–200 mg c/12 h, máx. 2,400 mg/día; nifedipino LP 30–60 mg c/24 h, máx. 120 mg/día (ACOG Practice Bulletin 203, 2019). MG precarga labetalol 100 mg c/12 h | MG v1.6.8 | DOSIS-CANONICAS pendiente 13 |
| 35 | 5 dic 2026 | Oftalmo | Prednisona en arteritis de células gigantes | «Sí, apruebo» → 1 mg/kg/día VO, máx. 60 mg/día (dentro del rango de 40–60 mg/día de EULAR 2018); no se usa el tope de 80 mg de ACR/VF 2021. Duración y reducción siguen POR PRECISAR | Oftalmo v1.6 | PLAN-MAESTRO d) F2-3 |
| 36 | 5 dic 2026 | ENARM | Potasio mínimo para iniciar insulina en CAD | «Sí, apruebo» → K ≥ 3.5 mEq/L; con K < 3.5 se repone primero y se difiere la insulina (consenso ADA/EASD/JBDS 2024; ADA 2009 usaba 3.3). Límite superior para agregar K a las soluciones: POR PRECISAR | ENARM v1.1 | PLAN-MAESTRO d) F2-4 |
| 37 | 5 dic 2026 | MI, Urg | Candado de potasio para insulina en CAD | «Sí, MI y Urg» → el corte de la fila 36 (K < 3.5 mEq/L bloquea la insulina) también en MI y Urg; el tramo para agregar K a las soluciones pasa a 3.5–5.2 (límite superior de 5.2 sin cambio) | MI v1.10, Urg v1.9 | DOSIS-CANONICAS pendiente 14 |
| 38 | 5 dic 2026 | Radio | Premedicación IV acelerada pediátrica (< 18 años) | «APROBADO TODO» → propuesta del auditor según la tabla pediátrica urgente del ACR Manual on Contrast Media 2024: hidrocortisona 2 mg/kg IV (máx. 200 mg) 5 h y 1 h antes + difenhidramina 1 mg/kg IV (máx. 50 mg) 1 h antes; sin metilprednisolona IV en < 18 años. Página exacta del ACR: POR PRECISAR | Radio v1.5 | PLAN-MAESTRO d) F2 |
| 39 | 5 dic 2026 | UCI | SOFA-2 y claves de GPC | «Sí, apruebo» → calculadora SOFA-2 (Ranzani et al., JAMA 2025, tabla 2 y notas) junto al SOFA original de 1996, que sigue definiendo sepsis (Sepsis-3); GPC IMSS-084-08 (sepsis, 2009) e IMSS-818-17 (nutrición del paciente crítico, 2017). SDRA y sedación sin GPC IMSS encontrada (POR PRECISAR) | UCI v1.2 | PLAN-MAESTRO d) F2 |
| 40 | 6 dic 2026 | ORL | Reducción de prednisona en hipoacusia súbita | «Sí, apruebo» → 1 mg/kg/día (máx. 60 mg) días 1–10; después bajar 10 mg cada 2 días hasta suspender (con 60 mg: 50, 40, 30, 20, 10; unos 20 días). AAO-HNSF 2019 (esquema de ejemplo); IMSS-416-10 usa 10–20 días (texto exacto POR PRECISAR) | ORL v1.8 | Auditoría 5 dic 2026 |
| 41 | 6 dic 2026 | ORL | Parálisis de Bell en menores de 16 años | «Sí, apruebo» → decisión individual con los padres (AAO-HNSF 2013); si se decide tratar en las primeras 72 h: prednisona 1 mg/kg/día, máx. 50 mg, × 10 días, sin reducción (dosis del ensayo BellPIC, Neurology 2022, no concluyente). Prednisolona en solución en México: POR PRECISAR | ORL v1.9 | Auditoría 5 dic 2026 |
| 42 | 6 dic 2026 | Oftalmo | Acetazolamida (cierre angular agudo) | «Sí, apruebo» → adulto sin cambio: 500 mg VO/IV y luego 250 mg c/6 h, hasta 1,250 mg el día 1 y 1,000 mg/24 h después (ficha FDA 2026: más de 1 g/24 h no da mayor efecto; permite c/4 h). Renal: TFG 10–50 c/12 h; < 10 evitar (PDR/Aronoff). Pediatría: 2.5 mg/kg 2–3 veces al día al inicio, luego 5–7 mg/kg 2–3 veces al día, máx. 750 mg/día; 12–17 años 250 mg 2–4 veces al día (BNFc 2024-25, leído en copia secundaria: verificar en el original). Embarazo: evitar en el 1.er trimestre salvo beneficio claro (teratógena en animales, ficha FDA). Vía VO principal; frasco ámpula IV 500 mg (CNIS 010.000.2303.00) con disponibilidad por confirmar (proyecto de exclusión, sep 2025) | Oftalmo v1.8 | Auditoría 6 dic 2026 |
| 43 | 6 dic 2026 | Oftalmo | Manitol 20 % (cierre angular agudo) | «Sí, apruebo» → adulto 1.5 g/kg IV en ≥ 30 min como dosis inicial (ficha FDA: 1.5–2 g/kg), tope 2 g/kg por dosis; niños 1–2 g/kg en 30–60 min, tope 2 g/kg, más riesgo de líquidos y electrolitos en < 2 años. Se conserva como regla propia el bloqueo con TFG < 30 (la ficha no da corte de TFG) y con insuficiencia cardiaca (la ficha la pone como advertencia); se agrega bloqueo con sangrado intracraneal activo (ficha FDA) | Oftalmo v1.9 | Auditoría 6 dic 2026 |
| 44 | 6 dic 2026 | ENARM | Volumen del Plan B de hidratación | «Sí, apruebo» → se enseña Vida Suero Oral 50–100 mL/kg en 4 horas, en tomas cada 30 minutos (NOM-031-SSA2-1999, numeral 7.2.6.2.1, modificado DOF 26 sep 2006); la OMS calcula 75 mL/kg. Ya no 100 mL/kg fijo. GPC de diarrea: SSA-156-08 (actualización GPC-SS-156-24, texto POR PRECISAR) | ENARM v1.2 | Auditoría 6 dic 2026 |
| 45 | 6 dic 2026 | ENARM | Aspirina en enfermedad de Kawasaki | «Sí, apruebo» → AAS 80–100 mg/kg/día en 4 dosis hasta 48 h sin fiebre (GPC IMSS-395-10; la AHA 2024 acepta 30–50 mg/kg/día); después 3–5 mg/kg/día en una dosis por 6–8 semanas si no hay daño coronario. Tope en mg de la dosis baja: ninguna guía lo fija (en la práctica 81–100 mg/día), queda POR PRECISAR | ENARM v1.2 | Auditoría 6 dic 2026 |
| 46 | 6 dic 2026 | ENARM | AAS para prevenir preeclampsia | «Sí, apruebo» → se enseña 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la 36, con ≥ 1 factor alto o ≥ 2 moderados (GPC-IMSS-028-22, 2022; igual que FIGO e ISSHP). Se mencionan IMSS-020-08 (2017: 100 mg/día antes de la semana 16) y ACOG/USPSTF (81 mg) | ENARM v1.2 | Auditoría 6 dic 2026 |
| 47 | 6 dic 2026 | GyO | AAS para prevenir preeclampsia en la calculadora de riesgo | «Sí, alinea GyO» → igual que la fila 46: 150 mg/día por la noche desde la semana 12 (antes de la 16) hasta la 36 (GPC-IMSS-028-22). Ya no 100–150 mg. El catálogo de receta (tope 150 mg) no cambia | GyO v1.11 | Fila 46 |

## Pendientes de decisión (no aplicar hasta que haya fila arriba)

- **Fase 0:** ¿v34 y v35 del puente en «Success» en Cloudflare?
- **Nuevos de la revisión de la Fase 1:**
  - Rosuvastatina con TFG < 30: citar FDA o bloquear según la ficha UE.
  - Paracetamol entre 44.5 y 50 kg: Pedi frente al Recetario.
  - Amoxicilina-clavulanato en OMA pediátrica: topes de Pedi y ORL.
  - Más pendientes en `docs/DOSIS-CANONICAS.md` → «Pendientes de unificar».
- **Arrastrados:**
  - Cx: resto del índice de choque.
  - Oftalmo: antibiótico del Cuadro Básico (prednisona en ACG: fila 35; acetazolamida y manitol: filas 42 y 43).
  - ENARM: edades CENSIA (potasio en CAD: filas 36 y 37; Plan B, Kawasaki y AAS en preeclampsia: filas 44–46).
  - Zolpidem y tapentadol.
