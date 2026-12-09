# Dosis canónicas de Resident Assist

> **Regla (PLAN-MAESTRO b.3):** si un fármaco ya existe en otra app, su dosis se copia de esta tabla; no se reescribe.
> Cada fila cita su aprobación en `docs/DECISIONES-MEDICO.md`. Sin aprobación, la casilla dice «POR PRECISAR».
> La prueba `pruebas/dosis-cruzadas.test.cjs` lee el código de las apps y falla si alguna se aparta de esta tabla.
> Para cambiar un valor:
> 1. Nueva fila en la bitácora.
> 2. Se edita esta tabla.
> 3. Se edita la prueba.
> 4. Se cambian las apps, una versión por app.

| Fármaco | Indicación / población | Dosis | Tope por toma | Tope por día | Renal | Embarazo | Adulto mayor | Fuente | Decisión | Apps |
|---|---|---|---|---|---|---|---|---|---|---|
| Amoxicilina (dosis alta) | OMA pediátrica | 80–90 mg/kg/día c/12 h (Pedi usa 85, ORL 90) | 2,000 mg | 4,000 mg | Ajustar intervalo con TFG < 30 mL/min | Compatible | — | AAP 2013 (Lieberthal, Pediatrics 2013;131:e964). El origen del tope de 4 g/día está POR PRECISAR (¿IDSA/PIDS 2011?) | Filas 9b y 25 | Pedi (`amoxi_500_oma`), ORL (protocolo OMA), Recetario (plantilla OMA; tope de alerta de 4 g/día solo en < 18 años, adulto 3 g/día) |
| Amoxicilina-clavulanato (relación 14:1) | OMA pediátrica resistente | 90 mg/kg/día de amoxicilina c/12 h | 2,000 mg | 4,000 mg (adulto 3,000 mg/d) | TFG < 30 mL/min: ajustar intervalo y evitar 875/125 | Compatible | — | AAP 2013 (relación 14:1 600/42.9 mg/5 mL limita clavulanato) | Fila 114 | Pedi v1.26 (`amoxiclav_oma`), ORL v1.17 (`amoxiclav_susp`), Recetario v1.30 |
| Paracetamol | Pediatría (fiebre o dolor) | 15 mg/kg por toma c/6–8 h | 1,000 mg | 75 mg/kg/día, nunca > 4,000 mg (Recetario < 18 años aplica `min(4,000, peso × 75)`; adulto < 50 kg conserva 2,000 mg) | — | Compatible | — | AAP «Fever and Antipyretic Use in Children» 2011; Recetario v1.30 | Filas 9, 26 y 114 | Pedi (gotas y jarabe, c/6 h), ORL (`paraPedMl`, c/8 h), Recetario v1.30 (alertas y plantillas) |
| Metocarbamol | Lumbalgia aguda del adulto con espasmo (MG, Recetario) | 1,500 mg c/6 h × 3 días | 1,500 mg | 6,000 mg (4,000–6,000 mg/día en fase aguda; uso corto) | Evitar la forma parenteral (vehículo PEG) | POR PRECISAR | ⚠️ Aviso Beers 2023 en ≥ 65 años, sin bloqueo, **en MG y Recetario v1.30** | ACP 2017 (indicación); ficha técnica (dosis); AGS Beers 2023 | Filas 9b, 28 y 114 | MG v1.13, Recetario v1.30 |
| Metocarbamol | Lumbalgia y cervicalgia (TyO) | 1 tableta c/8 h PRN × 3 días (500–750 mg) | 750 mg | — | — | — | Sin aviso de Beers | Ficha técnica | Fila 27 (se conserva) | TyO |
| Atorvastatina | Dislipidemia | Según intensidad (ACC/AHA 2026) | — | 80 mg | ⛔ Máx. 20 mg/día con TFG < 30 mL/min. KDIGO 2013 da 20 mg en G3a–G5; el umbral de < 30 es criterio del médico | Evitar | — | KDIGO 2013 (lípidos en ERC) | Filas 17 y 29 | MG (`tfgTope`), Recetario (alerta renal y catálogo) |
| Rosuvastatina | Dislipidemia | Según intensidad (ACC/AHA 2026) | — | 40 mg | ⛔ Máx. 10 mg/día con TFG < 60 mL/min (KDIGO 2013); con TFG < 30 iniciar 5 mg y máx. 10 mg/día (FDA EE. UU.; ficha europea UE contraindica con DCr < 30) | Evitar | — | KDIGO 2013; ficha FDA EE. UU. / UE | Filas 17, 29 y 114 | MG v1.13 (`tfgTope`), Recetario v1.30 (alerta renal y catálogo) |
| Tramadol (y tramadol con paracetamol) | Dolor | Según app | — | 400 mg (300 mg en > 75 años) | Espaciar con TFG < 30 mL/min (máx. 200 mg/día) | Evitar | Tope de 300 mg/día en > 75 años | LGS art. 226 y 245; reforma DOF 15 ene 2026 | Filas 6, 30 y 31 | **Grupo II:** MG, Cx, GyO, MI, Pedi, Geri, Anest, Urg (v1.8), Recetario y TyO |
| Labetalol | HTA en el embarazo (primera línea) | 100–200 mg c/12 h (MG precarga 100 mg c/12 h) | — | 2,400 mg | — | Indicado | — | ACOG Practice Bulletin 203, 2019 | Filas 33 y 34 | MG v1.6.8 |
| Nifedipino de liberación prolongada | HTA en el embarazo (alternativa) | 30–60 mg c/24 h, sin partir ni masticar | — | 120 mg | — | Indicado | — | ACOG Practice Bulletin 203, 2019 | Filas 33 y 34 | MG v1.6.8 (catálogo; no se precarga) |
| Prednisona | Arteritis de células gigantes | 1 mg/kg/día VO en dosis única matutina | — | 60 mg (no 80 de ACR/VF 2021) | Sin ajuste | — | Vigilar glucosa y PA | EULAR 2018 (40–60 mg/día) | Fila 35 | Oftalmo v1.6 (`prednisonaMg`); duración y reducción POR PRECISAR |
| Acetazolamida | Cierre angular agudo (adulto) | 500 mg VO/IV, luego 250 mg c/6 h | 500 mg | 1,250 mg el día 1; 1,000 mg/24 h después | TFG 10–50: c/12 h; < 10: evitar | Evitar en el 1.er trimestre salvo beneficio claro | — | Ficha FDA 2026; PDR/Aronoff | Fila 42 | Oftalmo v1.8 |
| Acetazolamida | Glaucoma / PIO aguda (< 18 años) | 2.5 mg/kg 2–3 veces al día; luego 5–7 mg/kg 2–3 veces al día; 12–17 años 250 mg 2–4 veces al día | — | 750 mg | — | — | — | BNFc 2024-25 (copia secundaria: verificar) | Fila 42 | Oftalmo v1.8 |
| Manitol 20 % | Cierre angular agudo | Adulto 1.5 g/kg IV en ≥ 30 min; niños 1–2 g/kg en 30–60 min (5 mL por g) | 2 g/kg | — | ⛔ TFG < 30 o anuria (regla de la app) | — | — | Ficha FDA de manitol | Fila 43 | Oftalmo v1.9 |
| Ácido acetilsalicílico | Enfermedad de Kawasaki | 80–100 mg/kg/día en 4 dosis hasta 48 h sin fiebre; luego 3–5 mg/kg/día en una dosis 6–8 semanas | — | Tope en mg de la dosis baja POR PRECISAR | — | — | — | GPC IMSS-395-10; AHA 2024 (acepta 30–50 mg/kg/día) | Fila 45 | ENARM v1.2 |
| Ácido acetilsalicílico | Prevención de preeclampsia (alto riesgo) | 150 mg/día por la noche, semana 12 (antes de la 16) a la 36 | — | 150 mg | — | Indicado | — | GPC-IMSS-028-22 (2022); FIGO/ISSHP | Filas 46 y 47 | ENARM v1.2, GyO v1.11 |
| Hidrocortisona IV | Premedicación acelerada por reacción previa a contraste, < 18 años | 2 mg/kg 5 h y 1 h antes | 200 mg | — | — | — | — | ACR Manual on Contrast Media 2024 (tabla pediátrica urgente) | Fila 38 | Radio v1.5 |
| Difenhidramina IV | Premedicación acelerada, < 18 años | 1 mg/kg 1 h antes (la VO electiva usa 1.25 mg/kg) | 50 mg | — | — | — | — | ACR Manual on Contrast Media 2024 | Fila 38 | Radio v1.5 |
| Prednisona | Hipoacusia súbita neurosensorial (adulto) | 1 mg/kg/día días 1–10; luego bajar 10 mg cada 2 días hasta suspender | 60 mg | 60 mg | Sin ajuste | — | — | AAO-HNSF 2019 (esquema de ejemplo); IMSS-416-10 | Fila 40 | ORL v1.8 (`hsnDosis`, `hsnReduccion`) |
| Prednisona | Parálisis de Bell < 16 años (solo si se decide con los padres, ≤ 72 h) | 1 mg/kg/día × 10 días, sin reducción | 50 mg | 50 mg | Sin ajuste | — | — | BellPIC, Neurology 2022; AAO-HNSF 2013 | Fila 41 | ORL v1.9 (`bellPedDosis`) |
| Adrenalina IM | Anafilaxia | 0.01 mg/kg (1 mg/mL) | 0.3 mg en < 12 años; 0.5 mg en adulto | — | — | Indicada | — | WAO 2020 | Fila 14 | Urg (`calcAnaPure`), Pedi v1.11 (`computeAnaIm`, hoja PALS), Derma, Study, ENARM |

## Pendientes de unificar (no se tocan sin decisión del médico)
1. ~~**Urg, tramadol en Grupo III**~~ resuelto en Urg v1.8 (fila 31).
2. ~~**Rosuvastatina con TFG < 30:**~~ resuelto en MG v1.13 y Recetario v1.30 (fila 114): ambos citan ficha FDA EE. UU. (iniciar 5 mg, máx. 10 mg/día) y advierten contraindicación en ficha europea UE con DCr < 30 mL/min, manteniendo tope 10 mg/día con TFG < 60 (KDIGO 2013).
3. ~~**Paracetamol entre 44.5 y 50 kg:**~~ resuelto en Recetario v1.30 (fila 114): con edad `< 18 años` y peso `> 0` usa `min(4,000, round(peso * 75))` en sintonía con Pedi y ORL; en adulto `< 50 kg` o hepatopatía conserva el tope de `2,000 mg/día`.
4. ~~**Amoxicilina-clavulanato en OMA pediátrica:**~~ resuelto en Pedi v1.26, ORL v1.17 y Recetario v1.30 (fila 114): `amoxiclav_oma` / `amoxiclav_susp` (relación 14:1 600/42.9) topan en `2,000 mg/toma` y `4,000 mg/día`, y Recetario fija `4,000 mg/día` en `< 18 años` y `3,000 mg/día` en adulto.
5. ~~**Amoxicilina en el Recetario:**~~ resuelto en Recetario v1.30 (fila 114): aviso amarillo `⚠️ RENAL` con TFG `< 30 mL/min` para amoxicilina y amoxiclav (500 mg c/12 h si TFG 10–30; c/24 h si `< 10`; evitar 875/125 en amoxiclav).
6. **ORL, volumen de amoxicilina:** con la suspensión de 250 mg/5 mL, el tope de 2,000 mg son 40 mL por toma. Pregunta para el médico: ¿suspensión de 500 mg/5 mL o tabletas en ≥ 40 kg?
7. **Pravastatina y simvastatina en ERC:** el catálogo conserva su texto anterior. KDIGO 2013 da topes propios: POR PRECISAR.
8. **Amoxicilina en el adulto:** ORL usa 500 mg c/8 h (máx. 3,000 mg/día) en la OMA del adulto (POR PRECISAR). El Recetario v1.11 usa amoxicilina-clavulanato.
9. **Tramadol, requisitos de surtido:** la app pide «receta retenida, vigencia 30 días, máx. 2 presentaciones». Algunos avisos de COFEPRIS hablan de receta sellada y registrada. POR PRECISAR: confirmar con el texto del DOF.
10. ~~**Metocarbamol, aviso de Beers en el Recetario:**~~ resuelto en Recetario v1.30 (fila 114): `evalRecetaAlerts` dispara aviso amarillo `⚠️ BEERS (Metocarbamol)` en `edad >= 65` años y catálogo fija `6,000 mg/día` sin `POR PRECISAR` en tope.
11. **Anafilaxia pediátrica, líquidos y adyuvantes:** Pedi v1.11 solo da la dosis de adrenalina IM. El bolo de cristaloide, los antihistamínicos y los esteroides quedan POR PRECISAR. Urg usa dosis de adulto, como la difenhidramina de 25–50 mg.
12. **AHA PALS 2025:** la hoja PALS de Pedi sigue citando AHA PALS 2020. POR PRECISAR: confirmar que las dosis de RCP no cambiaron.
13. ~~**Dosis de labetalol y nifedipino LP**~~ resueltas en MG v1.6.8 (fila 34). Quedan POR PRECISAR: la GPC mexicana de preeclampsia (clave y año) como cita principal, si hay labetalol oral de 100 mg en México y si ACOG ya sustituyó el Practice Bulletin 203.
14. ~~**Potasio para iniciar insulina en CAD**~~ resuelto: K < 3.5 mEq/L bloquea la insulina en ENARM v1.1, MI v1.10 y Urg v1.9 (filas 36 y 37). Sigue POR PRECISAR el límite superior para agregar K a las soluciones (MI y Urg usan 5.2, de ADA 2009).
