# Propuesta: MG Assist v1.6.3 «Crónicos · Seguimiento de hipertensión» (5 dic 2026)

> **DECISIONES DEL MÉDICO (por escrito, 5 dic 2026). Implementadas en MG v1.6.4.**
> La v1.6.3 ya la ocupó la biblioteca CIE-10 (commit f5d51db), así que esta función se publica como **v1.6.4** (script `herramientas/parches/patch_mg_v1.6.4.py`).
> 1. **Meta:** < 130/80, alentando PAS < 120. Casilla «frágil o ≥ 85 años»: con ella la meta es individualizada, «tan baja como se tolere» (AHA/ACC 2025 §5.2.7). La edad ≥ 85 activa la casilla sola.
> 2. **Etapa 1 sin ECV, DM ni ERC:** se inicia fármaco si el riesgo **PREVENT de ECV total es ≥ 7.5 %**, capturado a mano en «Riesgo PREVENT ECV total (%)» con la nota «calcúlelo en la calculadora oficial de la AHA; integración POR PRECISAR». No se usa `computePrevent` (es de ASCVD). Con < 7.5 %: estilo de vida 3–6 meses y reevaluar.
> 3. **Etapa 2 (≥ 140/90):** combinación inicial de losartán o enalapril + amlodipino. El tercer fármaco es clortalidona, y se adelanta si hay retención de líquidos.
> 4. **HTA resistente:** espironolactona como 4.º fármaco solo con TFG ≥ 45 y K ≤ 4.5; 25 mg c/24 h, máximo 50 mg; K y creatinina a las 2–4 semanas. Si no cumple los criterios: referir.
>
> **Pendientes para una versión siguiente (fuera del alcance de la v1.6.4):**
> - `calcHta()` dice «Grado 1/2»; AHA/ACC 2025 dice «etapa» (nota 1.a).
> - `buildProtocolData("hta")` ofrece amlodipino en embarazo; AHA/ACC 2025 prefiere labetalol o nifedipino de liberación prolongada (nota 1.c).
> - Corte de K > 5.5, periodicidad de UACR y cita ya controlado cada 3 meses: siguen POR PRECISAR.
> - Combinaciones en dosis fija (Recetario) y PREVENT ECV total integrado (coeficientes de Khan 2024).

> Estado: **propuesta**. No se construye nada hasta que el médico apruebe las decisiones de la sección 3.
> No cambia dosis ni criterios que ya existen en MG. Lo no verificado dice **POR PRECISAR**.
> En la hoja de ruta (`docs/Resident-Assist-plan.md`, punto 10) esto aparecía como «v1.6.2: seguimiento de HTA». La v1.6.2 se usó para estatinas y glucosa del adulto mayor, así que este bloque pasa a ser la **v1.6.3**.

## 0. Resumen para el médico
En consulta de seguimiento, la pantalla nueva hace lo siguiente:
1. Promedia las tomas de casa (AMPA) o captura el MAPA, y las compara con el umbral equivalente al de consultorio.
2. Clasifica la presión y da la meta del paciente.
3. Con los fármacos que ya toma y la TA, sugiere el siguiente paso: iniciar, subir dosis, agregar un 2.º o 3.º fármaco, agregar espironolactona o referir.
4. Dice qué laboratorio pedir y cuándo.
5. Avisa en estos casos: K > 5.5 con IECA, ARA2 o espironolactona; caída de TFG > 30 %; embarazo con IECA o ARA2; tos con IECA; HTA resistente.
6. «Copiar a nota» copia solo números. «Llevar a Recetas» arma la receta con fármacos de `MG_DRUGS`.

Todo se calcula en el teléfono y nada va a la IA.

---

## 1. Lo que MG ya tiene de HTA (inventario con Grep, v1.6.2)

> Las líneas son aproximadas: después del commit del design system `ra-ds-1.0.css` (f34731a) se recorrieron +1 (p. ej., `#cron-subnav` l. 772, `#hta-ref` l. 975, `losartan` l. 2889, prueba v1.6 l. 5995). El parche las ubica por texto con `rep()`, no por número. El panel nuevo usa las clases de `ra-ds-1.0.css` que ya cargan los paneles de Crónicos; no se agrega CSS propio salvo lo mínimo.

| Pieza | Dónde (`apps/mg/index.html`) | Qué hace | En v1.6.3 |
|---|---|---|---|
| Tile `data-calc="hta"` en **`#calc-subnav`** (no en Crónicos) | l. 762 | Abre `#calc-hta` | Se queda igual |
| Panel `#calc-hta` (`hta-pas`, `hta-pad`, `hta-pam`, `hta-pp`, `hta-res`, `btn-hta-crisis`, `btn-hta-note`) | l. 956–976 | TA, PAM, presión de pulso y categoría; salta a crisis (`cr-pas`/`cr-pad`) | Se queda igual. El panel nuevo **no** reutiliza estos ids |
| `calcHta()` | l. 2211–2230 | Clasifica: ≥ 180/120 crisis; ≥ 140/90 «Grado 2»; ≥ 130/80 «Grado 1»; ≥ 120 elevada | Sin cambio. Ver la nota 1.a |
| `#hta-ref` | l. 974 | «AHA/ACC 2025 (sustituye a ACC/AHA 2017); ESC 2024; GPC IMSS-076-08…» | Ver la nota 1.b |
| `#cron-subnav` | l. 771–780 | 2 tiles: `dm2` y `lipidos`; encabezado «Crónicos (2)» | Se agrega el tile `htaseg`; el encabezado pasa a «Crónicos (3)» |
| `buildProtocolData("hta")` | l. 3019–3023 | Losartán 50 mg c/24 h × 30 días, o amlodipino si hay embarazo; meta < 130/80; bitácora AMPA 7 días | Se extiende con el esquema elegido en el panel (sección 4.4) |
| Tile de Recetas `data-proto="hta"` «HTA Ambulatoria» | l. 1314 | Abre el protocolo | Se agrega `#rx-extra-hta` (igual que `#rx-extra-lipidos`) |
| `MG_DRUGS.losartan` | l. 2888 | 50 mg, máx. 100, `pregAvoid` | Se reutiliza |
| `MG_DRUGS.amlodipino` | l. 2889 | 5 mg, máx. 10 | Se reutiliza (se agrega `pm: [5, 10]`) |
| `validateReceta` | l. 3102 | Dosis máxima, `pregAvoid`→«⛔ EMBARAZO», `minTfg`, `tfgTope`, duplicidad de AINE | Se agregan reglas de HTA (sección 4.4) |
| Prueba «Receta alerta embarazo con losartán» | l. 5422 | — | Se conserva |
| Prueba «v1.5.8: cita de HTA corregida» | l. 5918 | Exige `AHA/ACC 2025` y `ESC 2024` en `#hta-ref` | Se conserva |
| Prueba v1.6 (DM2) | l. 5991–5994 | Exige `e.length === 2 && e[1] === "lipidos"` en `#cron-subnav` | **Se tiene que ajustar** a 3 tiles con `rep(...)`, sin borrar la prueba |
| `computePrevent(...)` | l. 2669 | **PREVENT-ASCVD** a 10 años (modelo base) | **No sirve tal cual** para el umbral de HTA. Ver la decisión 2 |
| `lipState` | l. 2652 | Estado del panel de lípidos | Puede prellenar edad, sexo, DM, TFG y PREVENT |

**Fármacos antihipertensivos en `MG_DRUGS` hoy:** solo **losartán** y **amlodipino**.
- **Faltan en MG:** enalapril, clortalidona, hidroclorotiazida y espironolactona.
- **En el catálogo del Recetario** (`apps/receta/catalogo.js`) están los seis con el mismo id (`losartan`, `enalapril`, `amlodipino`, `clortalidona`, `hidroclorotiazida`, `espironolactona`). También están telmisartán, valsartán, captopril, nifedipino, indapamida, metoprolol, carvedilol, prazosina, hidralazina y metildopa.
- Por eso **no hacen falta alias nuevos en `RX_ALIAS`**: `mapBorradorItem` encuentra el `catId` directo.
- **No hay combinaciones en dosis fija (SPC)** en el catálogo del Recetario: ni losartán/HCTZ, ni losartán/amlodipino, ni telmisartán/amlodipino. Ver la sección 4.5.

**Notas para corregir en otra versión** (la regla es una versión = un cambio; no se tocan en la v1.6.3):
- **1.a** `calcHta()` muestra «HTA Grado 2 (AHA) / HTA» y «HTA Grado 1 (AHA) / Normal-alta». AHA 2025 dice «etapa» (*stage*), no «grado». Propongo cambiarlo a «Etapa 1 / Etapa 2 (AHA/ACC 2025)» en una v1.6.4, o dentro de esta versión si el médico lo autoriza.
- **1.b** `#hta-ref` cita **GPC IMSS-076-08**. La vigente es **GPC-IMSS-076-21** (actualización 2021, ver la sección 2.3). El panel nuevo cita IMSS-076-21. Si `#hta-ref` se actualiza, la prueba v1.5.8 sigue en verde porque solo exige AHA/ACC 2025 y ESC 2024.
- **1.c** En embarazo, `buildProtocolData("hta")` ofrece **amlodipino**. AHA/ACC 2025 prefiere **labetalol o nifedipino de liberación prolongada** y contraindica IECA, ARA2 y ARM. Se lo paso al auditor clínico.

---

## 2. Lo que dicen las guías (fuentes primarias)

### 2.1 AHA/ACC 2025: guía de presión arterial alta
- **Cita:** Jones DW, et al. *2025 AHA/ACC/AANP/AAPA/ABC/ACCP/ACPM/AGS/AMA/ASPC/NMA/PCNA/SGIM Guideline for the Prevention, Detection, Evaluation and Management of High Blood Pressure in Adults.*
- **Dónde salió:** Hypertension 2025;82:e212–e316 (DOI 10.1161/HYP.0000000000000249). También en Circulation (DOI 10.1161/CIR.0000000000001356) y en JACC (DOI 10.1016/j.jacc.2025.05.007). Publicada en línea el 14 ago 2025.
- **Cómo se verificó:** leí el texto completo (PDF de JACC). Las secciones y tablas son las del documento.

| Tema | Lo que dice (sección / tabla, COR-LOE) |
|---|---|
| **Categorías** | Igual que en 2017: normal < 120/80; elevada 120–129/< 80; **etapa 1** 130–139 **o** 80–89; **etapa 2** ≥ 140 **o** ≥ 90. «Hipertensión grave» (antes «urgencia») ≈ ≥ 180/120 sin daño agudo a órgano blanco (Tabla 1, «What is new») |
| **Cuándo empezar fármaco** (§5.2.2, Figura 6) | ≥ 140/90: en todos (COR 1, A). Etapa 1 (≥ 130/80) con ECV clínica, DM, ERC o **PREVENT a 10 años ≥ 7.5 %**: iniciar (COR 1; C-LD para la PAD). Etapa 1 con PREVENT < 7.5 %: iniciar si sigue ≥ 130/80 **después de 3–6 meses de estilo de vida** (COR 1, B-R). PREVENT aquí es **ECV total** (incluye insuficiencia cardiaca), no solo ASCVD. Nota de la Figura 6: en el adulto mayor frágil o con expectativa de vida limitada, decidir con el paciente |
| **Meta** (§5.2.7) | Riesgo aumentado (PREVENT ≥ 7.5 %): «PAS **< 130** mmHg, **alentando < 120**» (COR 1, A); PAD < 80 (COR 1, B-R). Sin riesgo aumentado: la misma meta es «razonable» (COR 2b, B-NR). Con fragilidad, expectativa de vida limitada o institucionalización: meta por decisión compartida. **No hay una meta numérica distinta para el frágil** |
| **Combinación inicial** (§5.2.4, Tabla 14) | Etapa 2: **2 fármacos de primera línea de clases distintas, de preferencia en una sola tableta (SPC)** (COR 1, B-R). La evidencia apoya **IECA/ARA2 + tiazida o + calcioantagonista dihidropiridínico**. Candidatos: «no frágiles» que estén ≥ 20/10 mmHg por arriba de la meta. Nunca IECA + ARA2 |
| **Seguimiento** (§5.3.10, «Follow-up after initial BP evaluation») | Con tratamiento nuevo o intensificado: **cada mes hasta controlar** (COR 1, B-R). **«Cada 3–6 meses ya controlado» no aparece literal en el texto que leí**: viene de la Figura de seguimiento de 2017 y de la GPC 2021. POR PRECISAR |
| **AMPA/MAPA** (§3.1.3, Figura 4, **Tabla 7**) | AMPA o MAPA para confirmar el diagnóstico y para titular. Tabla 7 (consultorio → AMPA → MAPA diurno → MAPA nocturno → MAPA 24 h): **120/80 → 120/80 → 120/80 → 100/65 → 115/75**; **130/80 → 130/80 → 130/80 → 110/65 → 125/75**; **140/90 → 135/85 → 135/85 → 120/70 → 130/80**; **160/100 → 145/90 → 145/90 → 140/85 → 145/90**. La técnica viene en la Figura 4, que es una imagen y no se pudo leer como texto (ver la sección 5) |
| **Laboratorio** (§5.2.8 y §5.2.9; §5.3.8) | Al diagnóstico: química básica (Na, K, Cr/TFG), glucosa/HbA1c, perfil de lípidos, EGO y **UACR (nuevo como rutina)**. **K, Na y Cr/TFG 2–4 semanas después de iniciar o titular** un diurético, IECA, ARA2 o ARM. Con IECA o ARA2 se espera una caída de TFG de **hasta 30 %**, y no es motivo para suspender. Si cae **> 30 %** o hay hiperkalemia, reducir o suspender y estudiar |
| **HTA resistente** (§5.6, Figura 8) | **Definición:** por arriba de la meta con 3 fármacos de mecanismo complementario, incluido un diurético a dosis máxima tolerada, **o** controlada con ≥ 4. **Antes de diagnosticarla**, descartar pseudorresistencia (técnica, bata blanca con AMPA/MAPA, adherencia) y fármacos que interfieren (Tabla 17: AINE, descongestionantes). **Esquema:** IECA/ARA2 + CCB + tiazida (de preferencia clortalidona o indapamida). Si TFG ≥ 45, **agregar un ARM** (COR 1, B-R), **espironolactona 25–50 mg/día** (PATHWAY-2). Si no se tolera: eplerenona o amilorida 10–20 mg |
| **Aldosteronismo primario** (§3.2.3.1) | **Tamizar** (COR 1, C-EO) en: HTA resistente (**aunque el K sea normal**), hipokalemia espontánea o por diurético, apnea del sueño, incidentaloma suprarrenal, o historia familiar de HTA temprana o EVC < 40 años. En **etapa 2** «puede considerarse» (COR 2b). **Prueba:** aldosterona plasmática, actividad de renina y cociente aldosterona/renina (COR 1, C-LD). El corte más usado es **30** (ng/dL entre ng/mL/h), con aldosterona ≥ 10 ng/dL y renina suprimida < 1. Para la toma: sal libre, K normal e, idealmente, sin ARM 4 semanas. Los demás fármacos se pueden continuar |
| **Embarazo** | IECA, ARA2, ARM e inhibidores directos de renina: **contraindicados**. Se prefieren labetalol o nifedipino de liberación prolongada |
| **Dosis** (**Tabla 13**, rango habitual mg/día) | Clortalidona 12.5–25; HCTZ 25–50; indapamida 1.25–2.5; enalapril 5–40 (1–2 tomas); captopril 12.5–150; losartán 50–100; telmisartán 20–80; valsartán 80–320; amlodipino 2.5–10; espironolactona: ver la sección 2.4. Comentario de ARM: «**evitar con TFG < 45**», no combinar con suplementos de K |

### 2.2 ESC 2024 (solo lo que cambia)
- **Cita:** McEvoy JW, et al. *2024 ESC Guidelines for the management of elevated blood pressure and hypertension.* Eur Heart J 2024;45:3912–4018 (DOI 10.1093/eurheartj/ehae178).
- **Cambios:**
  - Nueva categoría de **«PA elevada»**: 120–139/70–89. La HTA sigue siendo ≥ 140/90.
  - **Meta: PAS 120–129** si se tolera (I, A). Si no se tolera, **«tan baja como sea razonablemente posible» (ALARA)**. Se admite una meta menos estricta con fragilidad, edad **≥ 85 años**, hipotensión ortostática sintomática o expectativa de vida limitada. PAD 70–79 (IIb).
  - Tratamiento inicial: **combinación de dosis bajas en una sola tableta** de IECA/ARA2 + CCB o tiazida en la mayoría con HTA confirmada. En el frágil y en ≥ 85 años puede empezarse con un solo fármaco.
  - **Espironolactona** en HTA resistente.
  - Umbral de AMPA: 135/85.
- **Aldosteronismo:** la ESC 2024 recomienda tamizar a **todos los adultos con HTA confirmada**. Se cita de memoria; la clase y el nivel están POR PRECISAR.

### 2.3 GPC mexicana vigente
- **Cita:** **GPC-IMSS-076-21.** *Promoción, Prevención, Diagnóstico y Tratamiento de la Hipertensión Arterial en el Primer Nivel de Atención.* Actualización 2021. Publicada por CENETEC el 26/02/2021; Catálogo Maestro en `www.gob.mx/salud/cenetec`.
- Sustituye a IMSS-076-08 (2008 y su actualización de 2014). Se leyó el documento de Evidencias y Recomendaciones completo.
- **Metas:**
  - Menores de 80 años: < 140/90 «a corto plazo» (A).
  - Con ECV conocida o riesgo a 10 años ≥ 10 %: **< 130/80** (A).
  - DM + HTA: < 130/80.
  - **Fragilidad: monoterapia, con meta < 140/90 en frágiles > 65 años o en > 80 años** (B).
- **AMPA («MDPA»):** 2 veces al día (mañana y tarde) durante **10 días**. Umbral **135/85**; la HTA etapa 1 por MDPA es 130–139/81–89 (Algoritmo 1).
- **Algoritmo 2: tratamiento paso a paso.**
  - **Paso 1, terapia dual:** IECA o BRA + BCC (**se prefiere** con síndrome metabólico, obesidad o DM2), o IECA o BRA + diurético (sin riesgo metabólico o con retención hídrica).
  - **Paso 2, triple:** IECA/BRA + BCC + diurético. Con depuración de Cr < 30, usar diurético de asa.
  - **Paso 3:** triple + **espironolactona**. Con depuración < 30 no se sugiere espironolactona: usar alfabloqueador, BB o simpaticolítico.
  - Si no llega a la meta, **enviar a subespecialidad**.
  - Revalorar a las **2 semanas** de cada paso. Ya controlado, **seguimiento cada 3 meses**.
- **Referencia a 2.º nivel** (Pregunta 10):
  - HTA de difícil control con buena adherencia, refractaria o resistente a terapia triple confirmada con MAPA o MDPA;
  - sospecha de HTA secundaria (en < 40 años, buscarla de forma intencionada);
  - urgencia hipertensiva mayor;
  - preeclampsia o eclampsia.
  - Debe acompañarse de bitácora domiciliaria, esquema y laboratorio.
- **Aldosteronismo:** tamizar con los mismos criterios que AHA y enviar a endocrinología.
- **Sospecha renovascular:** creatinina sube > 0.7 o > 30 % en la semana siguiente a controlar la PA con IECA/ARA2 (PBP).
- **Enlace:** no se enlaza `cenetec-difusion.com`. Se cita el código y el Catálogo Maestro de CENETEC en gob.mx.

### 2.4 NOM-030-SSA2-2009
- **Publicación:** DOF 31 may 2010. Sigue vigente: el PROY-NOM-030-SSA2-2017 (DOF 19 abr 2017) **nunca se publicó como definitivo** (SINEC lo marca «Proyecto»).
- **Clasificación:** óptima < 120/80; normal 120–129/80–84; limítrofe 130–139/85–89; HTA 1: 140–159/90–99; HTA 2: 160–179/100–109; HTA 3: ≥ 180/≥ 110; sistólica aislada ≥ 140/< 90.
- **Control:** < 140/90; < 130/80 con DM o enfermedad coronaria; < 125/75 con proteinuria > 1 g.
- **En la app:** la clasificación principal es AHA 2025 y la NOM aparece como equivalencia en la nota (decisión técnica por defecto, igual que en Lípidos).
- **Dosis de espironolactona:** la Tabla 13 de AHA 2025 no se pudo alinear bien en el texto extraído. Uso la dosis del texto de §5.6 (**25–50 mg/día**).

---

## 3. DECISIONES para el médico (4 preguntas)

**1. Meta en el adulto mayor frágil (o ≥ 85 años, con ortostatismo sintomático o expectativa de vida limitada)**
- **A (recomendada):** igual que todos, **< 130/80**, con un checkbox «frágil» que cambia el texto a «meta individualizada; tan baja como se tolere (ESC 2024 ALARA)». Mantiene AHA 2025 y no inventa una cifra.
- B: **< 140/90** con el checkbox «frágil» (GPC-IMSS-076-21: frágil > 65 años o > 80 años) y monoterapia inicial.
- C: < 130/80 para todos, sin checkbox.

**2. Umbral para iniciar fármaco en etapa 1 (130–139/80–89) sin ECV, DM ni ERC**
- **A (recomendada):** **PREVENT-ECV total ≥ 7.5 %**, como pide AHA 2025. Hay que agregar los coeficientes del modelo base de **ECV total** de PREVENT, porque MG hoy solo tiene ASCVD. Mientras no estén verificados, el campo es manual: «Riesgo PREVENT-ECV a 10 años (%)». Con < 7.5 %: 3–6 meses de estilo de vida y fármaco si persiste ≥ 130/80.
- B: usar el **PREVENT-ASCVD** de Lípidos (`computePrevent`) con el corte de 7.5 %. Es más fácil, pero **subestima** el riesgo y deja sin tratar a algunos.
- C: criterio de la GPC 2021: riesgo ≥ 10 % (cualquier calculadora) o > 2 factores de riesgo.

**3. Combinación inicial preferida en etapa 2 (o etapa 1 de alto riesgo, a ≥ 20/10 de la meta)**
- **A (recomendada):** **ARA2 o IECA + amlodipino** por defecto. Con el checkbox «sin síndrome metabólico / con retención hídrica», cambia a **+ clortalidona**. Es el algoritmo de la GPC 2021 y concuerda con AHA 2025; amlodipino no necesita K de control ni tiene problema con TFG baja.
- B: **ARA2/IECA + clortalidona** por defecto (más potente, pero requiere K y Na a 2–4 semanas).
- C: dejar que el médico elija cada vez, sin default.
- En todas, el ARA2 por defecto es **losartán 50 mg** (ya está en MG) y el IECA es **enalapril**. Si hay tos con IECA, se pasa a ARA2.

**4. Espironolactona como 4.º fármaco (HTA resistente confirmada)**
- **A (recomendada):** proponerla solo con **TFG ≥ 45 y K ≤ 4.5**: 25 mg/día, máximo 50 mg/día, K y Cr a 2–4 semanas. Con TFG 30–44 o K 4.6–5.0: no la propone y sugiere **referir**. Con TFG < 30 o K > 5.0: ⛔, y alfabloqueador o BB (GPC) con referencia.
- B: TFG ≥ 30 y K ≤ 5.0, como el umbral de la GPC (no la sugiere solo con depuración < 30).
- C: no sugerirla en primer nivel; toda HTA resistente se refiere (GPC, paso 3 → subespecialidad).

---

## 4. Alcance y piezas técnicas (plantilla A)

### 4.1 Tile y panel
- **Tile:** `<button type="button" class="tile" data-calc="htaseg" data-mod="calc-htaseg">` en `#cron-subnav`, después de `lipidos`.
  - Icono `#i-activity`, valor `tile-htaseg-val`.
  - Título «Hipertensión» y subtítulo «Tomas en casa · meta · siguiente paso».
  - El encabezado cambia de «Crónicos (2)» a «Crónicos (3)».
  - El id `htaseg` es para **no chocar** con `data-calc="hta"`, que ya existe en `#calc-subnav`.
- **Panel `#calc-htaseg`** (todos los ids con el prefijo `hs-`). Mismo estilo que `#calc-dm2` y `#calc-lipidos`.
- **Paciente:** `hs-edad` y `hs-sexo`. Checkboxes: `hs-dm`, `hs-erc`, `hs-ecv`, `hs-fragil`, `hs-embarazo`, `hs-metab` (síndrome metabólico u obesidad), `hs-tos` (tos con IECA) y `hs-adher` (adherencia confirmada). Campo `hs-prevent` (%).
  - Si `lipState` tiene datos, prellena edad, sexo, DM y TFG.
- **Toma en consultorio:** `hs-pas` y `hs-pad`.
- **Tomas en casa:** `hs-casa`, un textarea con una toma por renglón («134/86»), checkbox `hs-descartar1` («descartar el primer día») y selector `hs-fuente` (AMPA / MAPA 24 h / MAPA diurno / MAPA nocturno).
  - Con MAPA se capturan los promedios `hs-mapa-pas` y `hs-mapa-pad`.
- **Fármacos actuales**, cada uno con un checkbox y su dosis en mg/día:
  - IECA: enalapril `hs-enal`;
  - ARA2: losartán `hs-losa`;
  - CCB: amlodipino `hs-amlo`;
  - tiazida: clortalidona `hs-ctd` o HCTZ `hs-hctz`;
  - ARM: espironolactona `hs-espi`;
  - otro (texto libre que no se interpreta).
- **Laboratorio:** `hs-k`, `hs-tfg`, `hs-tfg0` (TFG antes de iniciar IECA/ARA2), `hs-uacr` y `hs-na`.
- **Salidas:**
  - categoría y meta (badge);
  - promedio de casa con su equivalente de consultorio;
  - «Siguiente paso»;
  - laboratorio con fecha sugerida;
  - alertas (`alert danger/warn`);
  - criterios de resistente y referencia.
- **Botones:** «Copiar a nota» (`btn-hs-note`) y «Llevar a Recetas» (`btn-hs-rx`).
- **Referencia** `#htaseg-ref`: «AHA/ACC 2025 (Jones DW, Hypertension 2025;82:e212, Tablas 7, 13 y 14); ESC 2024; GPC-IMSS-076-21; NOM-030-SSA2-2009. Sin IA: todo se calcula en el teléfono.»
- **Datos:** **no se crea ninguna clave nueva en `localStorage`** (por defecto, como el panel de TA). Si el médico quiere guardar la bitácora, en otra versión se usaría `ra_v1_mg_hta` (cifrada en el respaldo).

### 4.2 Funciones puras (sin DOM; todas probables)
| Función | Entrada → salida |
|---|---|
| `htaParseTomas(txt)` | Texto → `[{pas, pad}]`. Ignora renglones inválidos y valores fuera de 60–260 / 30–160 |
| `htaPromedio(tomas, {descartar1, porDia})` | → `{n, pas, pad, suficiente}`. `suficiente` = n ≥ 12 (≈ 3 días × 2 tomas × 2). POR PRECISAR: AHA (Figura 4) frente a GPC (10 días) |
| `HTA_EQUIV` | Tabla 7 tal cual: `{ofic:[120/80,130/80,140/90,160/100], ampa:[…], dia:[…], noche:[…], h24:[…]}` |
| `htaUmbral(fuente, nivel)` | Ej. `("ampa", "140/90")` → `{pas:135, pad:85}`; `("h24", "130/80")` → `{125, 75}` |
| `htaClasificar(pas, pad, fuente)` | Convierte a la escala de consultorio con `HTA_EQUIV` y regresa `normal / elevada / etapa1 / etapa2 / grave` (≥ 180/120), más la equivalencia NOM-030 |
| `htaMeta(ctx)` | → `{pas:130, pad:80, alentada:120, txt}`, según la decisión 1 |
| `htaIndicaFarmaco(ctx)` | → `{si, motivo}`, según §5.2.2 y la decisión 2 |
| `htaEscalon(ctx)` | Fármacos actuales + TA vs. meta → `{accion, items, txt}`, en este orden: ① sin fármaco → iniciar (mono en etapa 1 o frágil; SPC/2 fármacos en etapa 2 o a ≥ 20/10 de la meta; decisión 3); ② fuera de meta con algún fármaco por debajo de su máximo → **titular** ese fármaco; ③ 1 fármaco al máximo → **agregar el 2.º** de otra clase; ④ 2 → **agregar el 3.º** (IECA/ARA2 + CCB + tiazida); ⑤ 3 al máximo y adherencia confirmada → **HTA resistente**: espironolactona según la decisión 4 y tamizaje de aldosteronismo; ⑥ ≥ 4 o fuera de los límites de la decisión 4 → **referir**. Nunca propone IECA + ARA2 |
| `htaLabs(ctx)` | → lista `[{estudio, cuando}]` (sección 4.3) |
| `htaAlertas(ctx)` | → `[{nivel, txt}]` (sección 4.3) |
| `htaResistente(ctx)` y `htaReferir(ctx)` | → `{si, motivos[]}` |
| `htaNota(st)` | Solo números y siglas, sin nombre ni datos que identifiquen al paciente. Ej.: «TA consultorio 148/92. AMPA 141/88 (n = 24; equivale a ≥ 140/90). Etapa 2 AHA 2025. Meta < 130/80. Tx: losartán 50 mg/d. K 4.6, TFG 72 (basal 80, −10 %). Plan: losartán 100 mg/d; K/Cr en 2–4 sem; cita en 1 mes.» |

### 4.3 Reglas de laboratorio y alertas
**Laboratorio:**
- **Basal** (si falta): Na, K, Cr/TFG, glucosa o HbA1c, perfil de lípidos, EGO + UACR (AHA §5.2.8). TSH y ECG: POR PRECISAR en 2025.
- **2–4 semanas** después de iniciar o titular IECA, ARA2, tiazida o espironolactona: K, Na y Cr/TFG (AHA §5.2.8–§5.2.9).
- **Paciente estable y controlado:** cada año K, Cr/TFG, UACR, lípidos y HbA1c. La periodicidad anual es POR PRECISAR: AHA no la fija y KDIGO/ADA la piden al menos una vez al año en DM/ERC.

**Citas:** cada mes hasta controlar (AHA §5.3.10). Ya controlado, cada 3 meses (GPC 2021) o cada 3–6 meses. POR PRECISAR.

**Alertas:**
- ⛔ **K > 5.5** con IECA, ARA2 o espironolactona: «Reducir o suspender y repetir K».
  - El corte de 5.5 no viene en AHA 2025, que solo dice «hiperkalemia». Lo propone el médico; POR PRECISAR la fuente: KDIGO 2024 ERC / ESC IC 2021.
  - ⚠️ K 5.1–5.5: vigilar.
- ⛔ **Caída de TFG > 30 %** (o Cr > 30 % sobre la basal) después de iniciar IECA/ARA2: «Reducir o suspender; descartar estenosis renal bilateral» (AHA §5.3.8; GPC PBP).
  - Caída ≤ 30 %: aviso informativo «esperable, no suspender».
- ⛔ **Embarazo** con IECA, ARA2 o espironolactona: suspender y referir a GyO. Ya existe `pregAvoid` en losartán; se agrega a enalapril y espironolactona.
- ⚠️ **Tos con IECA:** cambiar a ARA2 (losartán).
- ⛔ **IECA + ARA2 juntos** (AHA §5.2.8).
- ⚠️ **Tiazida con TFG < 30:** baja eficacia; valorar un diurético de asa (GPC).
- ⚠️ **Espironolactona** fuera de los límites de la decisión 4.
- ⚠️ **TA ≥ 180/120:** remite a `btn-hta-crisis` (reusa el módulo de crisis).

**HTA resistente** (AHA §5.6):
- Fuera de meta con 3 clases (IECA/ARA2 + CCB + tiazida a dosis máxima tolerada), **con adherencia confirmada y AMPA/MAPA** (sin AMPA/MAPA dice «aparente»), **o** controlada con ≥ 4.
- Siempre sugiere **tamizaje de aldosteronismo**: aldosterona, renina y cociente.
- Recuerda revisar AINE y descongestionantes.

**Referir a 2.º nivel** (GPC 2021, P10):
- resistente o refractaria;
- sospecha de HTA secundaria: < 40 años, hipokalemia, aldosterona/renina positiva, caída de TFG > 30 %;
- daño a órgano blanco (retinopatía → oftalmología);
- embarazo con HTA crónica;
- TFG < 30 con necesidad de un 4.º fármaco.

### 4.4 Recetas («Llevar a Recetas»)
- `btn-hs-rx` copia edad, TFG y embarazo a `rx-*`, y el esquema a `#rx-extra-hta`.
  - `rx-hta-esq` es un selector (losartán / enalapril / + amlodipino / + clortalidona / + HCTZ / + espironolactona), con dosis por fármaco.
  - Después llama a `selectProtocol("hta")` y `switchTab("tab-rx")`, igual que Lípidos (l. 2865).
- `buildProtocolData("hta", c)` arma los `items` según `c.htaEsq`. Sin esquema, se queda **exactamente como hoy** (losartán 50 mg c/24 h × 30 días).
- **`MG_DRUGS` nuevos** (se guardan con el mismo id que el catálogo del Recetario; no hace falta `RX_ALIAS`):
  - `enalapril: { gen:"Enalapril", pres:"tabletas de 10 mg", mg:10, pm:[5,10,20], uni:"tableta", via:"oral", max:40, pregAvoid:true, ieca:true, kUp:true }`
  - `clortalidona: { gen:"Clortalidona", pres:"tabletas de 25 mg", mg:25, uni:"tableta", via:"oral", max:25, tiaz:true, tfgAviso:{tfg:30, max:0, txt:"TFG < 30: menor eficacia de la tiazida; valorar diurético de asa"} }`. La dosis de 12.5 mg es ½ tableta (POR PRECISAR cómo se muestra, ver la sección 5).
  - `hidroclorotiazida: { gen:"Hidroclorotiazida", pres:"tabletas de 25 mg", mg:25, pm:[12.5,25], uni:"tableta", via:"oral", max:50, tiaz:true, tfgAviso:{…igual…} }`
  - `espironolactona: { gen:"Espironolactona", pres:"tabletas de 25 mg", mg:25, uni:"tableta", via:"oral", max:50, pregAvoid:true, kUp:true, minTfg:<según la decisión 4: 45 o 30> }`
  - `losartan`: se agregan `ara:true, kUp:true, pm:[50,100]`. `amlodipino`: se agrega `pm:[5,10]`.
- **Reglas nuevas en `validateReceta`:**
  - ⛔ un `ieca` y un `ara` en la misma receta;
  - ⛔ más de un `kUp` con `ctx.k > 5.0` (POR PRECISAR el corte);
  - ⚠️ duplicidad de tiazidas.
- Los `pregAvoid` de enalapril y espironolactona activan el «⛔ EMBARAZO» que ya existe.
- **Faltan en el Recetario** (para «Emitir en Recetario» en una versión aparte, Recetario v1.20; la v1.19, ya publicada, solo cambió la vista de escritorio y tampoco las trae):
  - las **combinaciones en dosis fija**: losartán/HCTZ 50/12.5 y 100/25, losartán/amlodipino 50/5 y 100/5, telmisartán/amlodipino 40/5 y 80/5, telmisartán/HCTZ 40/12.5 y 80/12.5;
  - su disponibilidad en México y en el Cuadro Básico están POR PRECISAR.
  - Mientras tanto, MG receta **2 tabletas separadas**. Es aceptable según AHA: el enfoque escalonado «puede ser efectivo si se ejecuta bien».

### 4.5 Tabla de dosis (inicio y máximo, con ajuste renal)

| Fármaco | Inicio | Máximo (HTA) | Renal | Fuente |
|---|---|---|---|---|
| **Losartán** (ARA2) | 50 mg c/24 h (25 mg con depleción de volumen o hepatopatía) | 100 mg/día (1–2 tomas) | Sin ajuste; K y Cr a 2–4 sem. Se puede continuar con TFG < 30 | AHA 2025 Tabla 13 (50–100); ficha técnica FDA (Cozaar); MG actual |
| **Enalapril** (IECA) | 5 mg c/24 h; **2.5 mg si TFG ≤ 30**, si toma diurético o es frágil | 40 mg/día (1–2 tomas) | TFG ≤ 30: iniciar con 2.5 mg y titular con K/Cr | AHA 2025 Tabla 13 (5–40); ficha técnica FDA (Vasotec); catálogo del Recetario («tope 40 mg/día») |
| **Amlodipino** (CCB-DHP) | 5 mg c/24 h (2.5 mg en frágil o hepatopatía) | 10 mg/día | Sin ajuste | AHA 2025 Tabla 13 (2.5–10); MG actual |
| **Clortalidona** (tiazida) | 12.5 mg c/24 h (½ tableta de 25 mg) | **25 mg/día** en HTA | TFG < 30: menor eficacia (GPC: diurético de asa). CLICK (Agarwal, NEJM 2021) mostró eficacia en ERC 4; decide el médico. POR PRECISAR | AHA 2025 Tabla 13 (12.5–25). El catálogo del Recetario dice «50–100 mg/día», que es tope de edema, no de HTA |
| **Hidroclorotiazida** (tiazida) | 12.5–25 mg c/24 h | 50 mg/día | Pierde eficacia con TFG < 30 | AHA 2025 Tabla 13 (25–50); Recetario («50 mg/día HTN») |
| **Espironolactona** (ARM, 4.º fármaco) | 25 mg c/24 h | 50 mg/día en HTA resistente | **No iniciar con TFG < 45** (AHA §5.6 y Tabla 13); límite de K según la decisión 4; K y Cr a 2–4 sem; evitar suplementos de K | AHA 2025 §5.6 (25–50 mg, PATHWAY-2); GPC-IMSS-076-21 (paso 3; no con depuración < 30) |

Pediatría: no aplica (adultos ≥ 18 años). Embarazo: los 6 se evitan o están contraindicados, salvo amlodipino (sin preferencia en AHA 2025; ver la nota 1.c).

### 4.6 Pruebas del autodiagnóstico (≥ 8; 90 → 98 o más)
1. `htaParseTomas("135/85\nx\n128/80")` → 2 tomas; `htaPromedio` → 131.5/82.5.
2. `HTA_EQUIV` y `htaUmbral("ampa","140/90")` = 135/85; `htaUmbral("noche","130/80")` = 110/65; `htaUmbral("h24","130/80")` = 125/75 (Tabla 7).
3. `htaClasificar`: 128/79 → elevada; 132/78 → etapa 1; 141/85 → etapa 2; 182/100 → grave. Un AMPA de 136/84 cuenta como ≥ 140/90.
4. `htaIndicaFarmaco`: 134/82 con DM → sí. Con PREVENT 5 % y sin comorbilidad → no (estilo de vida 3–6 meses). Con PREVENT 8 % → sí.
5. `htaEscalon`: sin fármaco y 152/96 → 2 fármacos (default de la decisión 3); losartán 50 y 138/84 → titular a 100; losartán 100 + amlodipino 10 + clortalidona 25, adherencia y AMPA fuera de meta → resistente, espironolactona (TFG 60, K 4.2) y tamizaje de aldosteronismo; con TFG 40 → no espironolactona, referir.
6. `htaAlertas`: K 5.7 + losartán → ⛔; TFG basal 80 → 52 (−35 %) con IECA → ⛔; 80 → 64 (−20 %) → informativo; embarazo + enalapril → ⛔; tos + enalapril → sugiere ARA2.
7. `validateReceta`: enalapril + losartán → ⛔ «IECA + ARA2»; espironolactona con TFG 25 → ⛔ RENAL; clortalidona 2 tabletas/día → ⛔ excede 25 mg.
8. `htaNota` no contiene el nombre de la ficha activa, CURP ni fecha de nacimiento, y sí contiene «Meta < 130/80».
9. Estructura: `#cron-subnav` tiene `["dm2","lipidos","htaseg"]`; existen `#calc-htaseg`, `#rx-extra-hta` y `#htaseg-ref` con «AHA/ACC 2025» y «IMSS-076-21»; `JUMP_ITEMS` tiene «Hipertensión (seguimiento)».
10. Sin esquema, `buildProtocolData("hta", base)` sigue dando losartán 50 mg c/24 h × 30 (no hay regresión).
- Se ajusta la prueba v1.6 (l. 5994) de `e.length === 2` a `e.length === 3 && e[2] === "htaseg"` con `rep(viejo, nuevo, 1)`.

### 4.7 Lo de siempre en una versión
- `APP_META.version` "1.6.3" y versión visible.
- `CACHE_NAME` `mg-assist-v1.6.3` en `apps/mg/sw.js`.
- Contador de pruebas en todos los textos.
- Tarjeta MG en `SPECIALTIES` del Hub.
- CLAUDE.md: MG v1.6.3, N pruebas.
- Parche: `herramientas/parches/patch_mg_v1.6.3.py` con `rep()` y conteos.
- Antes del commit: autodiagnóstico al 100 % en tema oscuro y claro, `pruebas/e2e_ra.cjs` y pantalla de 390 px.
- Pasa por el auditor clínico (dosis y alertas) y por la aprobación escrita del médico.

---

## 5. POR PRECISAR (no se pudo verificar)
1. **Técnica de AMPA de AHA 2025 (Figura 4):** es una imagen en el PDF. Se asume la de 2017 (sentado 5 min, brazo a la altura del corazón, 2 tomas con 1 min de diferencia en la mañana antes de los fármacos y en la noche antes de cenar, ≈ 7 días). La GPC 2021 pide 2 al día por **10 días**. ESC 2024 pide ≥ 3 días, idealmente 6–7. Hay que definir el «mínimo suficiente» que usa `htaPromedio`.
2. **Seguimiento cada 3–6 meses ya controlado:** AHA 2025 solo dice «cada mes hasta controlar» (COR 1, B-R). Cada 3 meses viene de la GPC 2021.
3. **Corte de K > 5.5 para reducir o suspender:** no está en AHA 2025. Hay que confirmar la fuente (KDIGO 2024 ERC o ESC IC 2021: > 5.5 reducir a la mitad, > 6.0 suspender).
4. **K máximo para iniciar espironolactona:** se propone ≤ 4.5, como el criterio de PATHWAY-2, no verificado (decisión 4).
5. **Clortalidona con TFG < 30** (estudio CLICK) y cómo mostrar «½ tableta» en `formatRxItem`. Hoy `cant: 0.5` daría «Tomar 0.5 tabletas». Alternativa: HCTZ 12.5 mg, que sí existe en el catálogo del Recetario.
6. **Coeficientes de PREVENT-ECV total** (Khan 2024): no están en MG. Hay que verificarlos antes de calcular (decisión 2). Hasta entonces el campo es manual.
7. **Laboratorio anual** (K, Cr, UACR, lípidos y HbA1c): la periodicidad no viene en AHA 2025. TSH y ECG basales: no se confirmaron en el texto de 2025.
8. **ESC 2024 sobre aldosteronismo:** el tamizaje en toda HTA confirmada y su clase y nivel no se verificaron en la fuente primaria.
9. **Combinaciones en dosis fija disponibles en México y en el Cuadro Básico** (para el Recetario v1.20).
10. **Amlodipino en embarazo** en el protocolo actual de MG (nota 1.c): lo revisa el auditor clínico.
11. **Validez de PREVENT en población mexicana:** se repite el aviso `PREVENT_AVISO` que ya está en Lípidos.

## 6. Fuentes
- Jones DW, et al. 2025 AHA/ACC… High Blood Pressure Guideline. Hypertension 2025;82:e212–e316. https://www.ahajournals.org/doi/10.1161/HYP.0000000000000249 (también Circulation, DOI 10.1161/CIR.0000000000001356, y JACC, DOI 10.1016/j.jacc.2025.05.007).
- McEvoy JW, et al. 2024 ESC Guidelines for the management of elevated blood pressure and hypertension. Eur Heart J 2024;45:3912. https://academic.oup.com/eurheartj/article/45/38/3912/7741010
- ACC, «2024 ESC Guidelines for Management of Elevated BP and Hypertension: Key Points». https://www.acc.org/latest-in-cardiology/ten-points-to-remember/2024/09/05/14/11/2024-esc-guidelines-for-bp-esc-2024
- GPC-IMSS-076-21. Promoción, Prevención, Diagnóstico y Tratamiento de la Hipertensión Arterial en el Primer Nivel de Atención. CENETEC, 2021. Catálogo Maestro: https://www.gob.mx/salud/cenetec
- NOM-030-SSA2-2009 (DOF 31/05/2010). https://www.dof.gob.mx/nota_detalle.php?codigo=5144642&fecha=31/05/2010 · PROY-NOM-030-SSA2-2017 (nunca definitivo): https://www.dof.gob.mx/nota_detalle.php?codigo=5480159&fecha=19/04/2017
