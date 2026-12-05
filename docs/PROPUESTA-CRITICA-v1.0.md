# Propuesta: UCI Assist (Medicina Crítica) v1.0 (arquitecto, 4 dic 2026)

> **Aprobada por el médico el 4 dic 2026 (chat).** Decisiones: nombre «UCI Assist · Medicina Crítica» (id `uci`, especialidad del puente `medicina_critica`), sin Recetario ni análisis de fotos, solo adultos ≥ 16 años; diluciones de Urg más dexmedetomidina de Anest, editables y guardadas en `ra_v1_uci_diluciones`; noradrenalina 0.01–1.0 mcg/kg/min (avisos en 0.25 y 0.5), propofol 5–50 mcg/kg/min (aviso arriba de 4 mg/kg/h), dexmedetomidina 0.2–0.7 mcg/kg/h sin bolo; SOFA 1996, APACHE II sin % de mortalidad, SDRA global 2023 con corrección por altitud; prono ≥ 16 h con P/F < 150; hidrocortisona 200 mg/día con noradrenalina ≥ 0.25 por ≥ 4 h; sin esquemas de antibiótico; potasio solo con la regla periférica de MI; nutrición 25 kcal/kg con ajuste ASPEN por obesidad. Lo no aprobado o no verificado queda como POR PRECISAR.


> Estado: **propuesta**. No se construye nada hasta que el médico apruebe las decisiones de la sección 3.
> No cambia dosis de otras apps. Lo no verificado dice **POR PRECISAR**. **Solo adultos** (≥ 16 años) en la v1.0.

## 0. Qué es y por qué (resumen)
Una app de guardia para terapia intensiva, hecha como ORL: plantilla A, offline, Base44 «Suave».
A las 3 a. m. resuelve cinco cosas sin hojas de cálculo:
- SOFA, APACHE II, RASS y CAM-ICU;
- SDRA y ventilación protectora;
- bombas en mL/h;
- la primera hora de la sepsis;
- sodio, potasio y gasometría.
Las fórmulas que ya existen y están aprobadas se copian de MI (gasometría, sodio, potasio, SOFA), Urg (sepsis, bombas) y Anest (peso predicho, presión de distensión). Lo nuevo se presenta como decisión.
**No se integra a «Emitir en Recetario»:** en UCI casi todo es intravenoso e intrahospitalario, y la receta del RIS art. 29–30 no aplica.

## 1. Id, nombre y prefijos
**Propuesta: id `uci`** (no `critica`). Razones:
1. El Hub ya anuncia la tarjeta próxima con `id: "uci"`, «Medicina Crítica (UCI)» y «UCI Assist»: el médico ya la vio así y no hay que renombrar nada.
2. Es corto como `mg`, `cx` y `orl`. En la clave (`ra_v1_uci_fichas`) y en la URL (`/apps/uci/`) no lleva acento.
3. «Crítica Assist» se lee raro en español (suena a «crítica» como reseña). «UCI» se entiende en todo México, aunque el IMSS diga a menudo «UTI»; el puente acepta los dos.
4. El nombre de la especialidad en el puente es `medicina_critica`, independiente del id.

| Campo | Valor |
|---|---|
| id / carpeta | `uci` → `apps/uci/` |
| Nombre visible | «UCI Assist»; tarjeta del Hub: «Medicina Crítica (UCI)» |
| `APP_META` | `{ id: "uci-assist", name: "UCI Assist", specialty: "medicina_critica", version: "1.0", prefix: "ra_v1_" }` |
| `APP_KEY` | `"uci"` |
| Claves propias | `ra_v1_uci_fichas`, `ra_v1_uci_active_ficha`, `ra_v1_uci_history`, `ra_v1_uci_modules`. Si el médico aprueba las diluciones editables (decisión 1), una nueva: `ra_v1_uci_diluciones` (JSON por fármaco, sin datos del paciente) |
| Claves compartidas | Solo las de CLAUDE.md vía `K()` |
| `CACHE_NAME` | `uci-assist-v1.0`; la limpieza solo borra `startsWith("uci-assist-")` |
| Plantilla | A, **derivada de ORL v1.5**, quitando la receta y el emisor al Recetario (ver 4.1) |

Ninguna clave existente empieza con `ra_v1_uci` ni con `ra_v1_critica` (verificado con Grep). No hay migración.

## 2. Contenido de la v1.0
Pestañas: **Inicio (escalas) · Urgencias (choque, sepsis y SDRA) · Infusiones · Notas · Más (metabólico, nutrición, historial, rol y ajustes)**.
Atajos de la tira: SOFA · P/F · SDRA · VT 6 mL/kg · Noradrenalina · Sepsis 1 h · Gasometría · Sodio · RASS/CAM-ICU.

### 2.1 Inicio: escalas
| Escala | Contenido | Origen | Fuente |
|---|---|---|---|
| **SOFA** | 6 órganos de 0 a 4 (0–24). Sepsis-3: aumento ≥ 2 puntos. Cardiovascular con noradrenalina ≤ 0.1 / > 0.1 mcg/kg/min | **copiar `calcSofa` de MI** (y comparar con el de Urg) | Vincent, Intensive Care Med 1996; Sepsis-3 (Singer, JAMA 2016) |
| **qSOFA** | FR ≥ 22, PAS ≤ 100 y alteración mental; ≥ 2 = riesgo. Aviso fijo: «SSC 2021 recomienda **no** usar qSOFA como única herramienta de tamizaje» | MG/GyO/Geri ya la tienen | SSC 2021 (Evans, Crit Care Med 2021) |
| **APACHE II** | 12 variables (el peor valor en 24 h) + edad + enfermedad crónica (0–71). Oxigenación: con FiO₂ ≥ 0.5 usa A-aDO₂; si no, PaO₂. Creatinina con doble puntaje si hay IRA | **nueva** | Knaus, Crit Care Med 1985 |
| **GCS** | O + V + M; en el intubado V = «T» (se reporta O+M+T, sin sumar V); «NV» si no es valorable | — | Teasdale, Lancet Neurol 2014 |
| **RASS** | −5 a +4; meta habitual −2 a 0 (sedación ligera) | Psiq/Anest ya la tienen | Sessler, AJRCCM 2002; PADIS 2018 |
| **CAM-ICU** | Solo si RASS ≥ −3. Delirio = 1 (inicio agudo o fluctuante) + 2 (inatención) + [3 (RASS ≠ 0) o 4 (pensamiento desorganizado)] | **nueva** | Ely, JAMA 2001; versión en español (Tobar, Med Intensiva 2010; la secuencia de letras está POR PRECISAR) |
| **CPOT** | 4 dominios de 0 a 2 (0–8); > 2 = dolor | **nueva** | Gélinas, Am J Crit Care 2006; PADIS 2018 |
| Renal (CG y CKD-EPI 2021) | Se conserva | ya aprobada | — |

### 2.2 Urgencias: choque, sepsis, SDRA y ventilación
- **Sepsis, primera hora** (lista con cronómetro «hora cero» guardado en la ficha):
  - lactato (repetir si > 2 mmol/L);
  - hemocultivos antes del antibiótico;
  - antibiótico de amplio espectro en ≤ 1 h si hay choque o sepsis probable, o en ≤ 3 h si la sepsis es solo posible y sin choque;
  - **30 mL/kg de cristaloide balanceado en las primeras 3 h si hay hipotensión o lactato ≥ 4** (**copiado de Urg**), con reevaluación (llenado capilar);
  - noradrenalina de primera línea con meta PAM ≥ 65 mmHg (la vía periférica es aceptable para iniciar);
  - vasopresina si la noradrenalina va en 0.25–0.5 mcg/kg/min;
  - hidrocortisona 200 mg/día si la noradrenalina va en ≥ 0.25 mcg/kg/min por ≥ 4 h (decisión 3).
  - **Sin esquemas empíricos de antibiótico en la v1.0**: dependen de la epidemiología local (decisión 3).
  - Fuente: Surviving Sepsis Campaign 2021 (Evans, Crit Care Med / Intensive Care Med 2021); paquete de la hora 1 (Levy, Crit Care Med 2018).
  - Marco nacional: GPC IMSS de sepsis y choque séptico en el adulto (clave y año POR PRECISAR; probablemente anterior a SSC 2021).
  - Verificar si hay una actualización de SSC posterior a 2021 (POR PRECISAR).
- **SDRA** (decisión 4):
  - PaO₂/FiO₂ y SpO₂/FiO₂ (válida solo con SpO₂ ≤ 97 %).
  - **Definición global 2023:**
    - Intubado: P/F 200–300 leve, 100–200 moderado, ≤ 100 grave, o S/F 235–315, 148–235 y ≤ 148, con PEEP ≥ 5.
    - No intubado: P/F ≤ 300 o S/F ≤ 315 con cánula de alto flujo ≥ 30 L/min o VNI/CPAP con PEEP ≥ 5.
    - La radiografía, la TC o el ultrasonido sirven para ver opacidades bilaterales.
  - Berlín 2012 se muestra como referencia.
  - **Altitud:** P/F × (presión barométrica / 760) cuando la altitud supera 1,000 m. Importa en el Bajío y en el centro del país (decisión 4).
  - Fuente: Matthay, AJRCCM 2024 (consenso global de 2023); ARDS Definition Task Force, JAMA 2012.
- **Ventilación protectora:**
  - Peso predicho: hombre 50 + 0.91 × (talla − 152.4); mujer 45.5 + 0.91 × (talla − 152.4) (**fórmula copiada de Anest**, `calcVentilacion`).
  - VT de 6 mL/kg (rango 4–8).
  - Pplat ≤ 30 cmH₂O y presión de distensión (Pplat − PEEP) ≤ 15, con distensibilidad = VT/ΔP.
  - Prono ≥ 16 h/día si P/F < 150 con FiO₂ ≥ 0.6 y PEEP ≥ 5.
  - Tabla PEEP/FiO₂: no va en la v1.0 (decisión 4).
  - Fuente: ARDSNet, NEJM 2000; Guerin (PROSEVA), NEJM 2013; ESICM 2023 (Grasselli, Intensive Care Med 2023); ATS 2024 (Qadir, AJRCCM 2024).
  - Marco nacional: GPC IMSS de SDRA o ventilación mecánica (clave POR PRECISAR).

### 2.3 Infusiones (mcg/kg/min o mcg/kg/h ↔ mL/h, en las dos direcciones)
- **Fórmula:** mL/h = dosis × peso × 60 ÷ concentración (por minuto) o dosis × peso ÷ concentración (por hora).
- **La concentración siempre es editable:** el preset solo la propone. Se muestra también la dosis absoluta (mcg/min o mg/h).
- **Peso para dosificar:** el real, con un aviso en obesidad (el propofol usa el peso ajustado, como en Anest).
- **Botón «Copiar a la nota»:** escribe el texto de la infusión en Notas. No hay receta.

| Fármaco | Preset propuesto | Unidad | Rango habitual | Avisos | Origen | Fuente |
|---|---|---|---|---|---|---|
| Noradrenalina | 8 mg/250 mL (32 mcg/mL); otros: 4 mg/250, 16 mg/250, 4 mg/50 | mcg/kg/min | 0.01–1.0 | ≥ 0.25: «agregar vasopresina; valorar hidrocortisona»; > 0.5: «dosis alta»; > 1.0: «fuera de rango, verificar» | Urg (preset y máximo 1.0); el de Anest es 4 mg/50 mL y llega a 0.5 | SSC 2021 |
| Vasopresina | 20 U/100 mL (0.2 U/mL) | U/min (sin peso) | 0.03 fija | > 0.04: alerta | **Urg** | SSC 2021 |
| Dobutamina | 250 mg/250 mL (1,000 mcg/mL) | mcg/kg/min | 2.5–20 | > 20: alerta | **Urg** | SSC 2021 |
| Propofol | 10 mg/mL sin diluir | mcg/kg/min | 5–50 (0.3–3 mg/kg/h) | > 4 mg/kg/h o > 48 h: riesgo de síndrome por infusión de propofol; triglicéridos; aporta 1.1 kcal/mL (se suma en nutrición) | **Urg** | Barr (PAD), Crit Care Med 2013; PADIS 2018 |
| Midazolam | 100 mg/100 mL (1 mg/mL) (POR PRECISAR) | mg/kg/h | 0.02–0.1 | Aviso: PADIS prefiere propofol o dexmedetomidina sobre benzodiacepinas | **nueva** | Barr 2013; PADIS 2018 |
| Fentanilo | 1,000 mcg/100 mL (10 mcg/mL) (POR PRECISAR) | mcg/kg/h | 0.7–10 | «Analgesia primero» (analgosedación) | **nueva** | Barr 2013; PADIS 2018 |
| Dexmedetomidina | 200 mcg/50 mL (4 mcg/mL) | mcg/kg/h | 0.2–0.7 (hasta 1.5: POR PRECISAR) | Sin bolo en UCI; bradicardia e hipotensión | **Anest** (preset y rango) | Barr 2013; ficha técnica |

Revisar si hay una actualización enfocada de PADIS posterior a 2018 (POR PRECISAR).
Marco nacional: GPC IMSS de sedación y analgesia en el adulto en UCI (clave POR PRECISAR).

### 2.4 Notas
- Nota de evolución de UCI **por sistemas** (neurológico, hemodinámico, ventilatorio, renal-metabólico, infeccioso, hematológico, nutricional y dispositivos), conforme a NOM-004-SSA3-2012 y NOM-025-SSA3-2013 (UCI; vigencia por verificar).
- IA con la especialidad `medicina_critica`.
- La entrega de guardia ya existe en la plantilla: solo iniciales, edad, sexo y diagnóstico.
- **No usar el número de cama junto con las iniciales en lo que va a la IA:** la combinación identifica al paciente dentro del hospital (riesgo R4).

### 2.5 Más: metabólico y nutrición
- **Gasometría:** AG = Na − (Cl + HCO₃); AG corregido = AG + 2.5 × (4 − albúmina); Winter = 1.5 × HCO₃ + 8 ± 2; Δ/Δ = (AGc − 12)/(24 − HCO₃) con los cortes < 1, 1–2 y > 2. **Copiado tal cual de MI** (incluidos sus cortes y sus pruebas). Fuente: Berend, NEJM 2014; Kraut, Clin J Am Soc Nephrol 2007.
- **Sodio (copiado de MI):**
  - Adrogué-Madias con NaCl al 3 %, 0.9 % y Hartmann.
  - Tope de corrección: 6–8 mEq/L en 24 h (4–6 con alto riesgo de desmielinización osmótica).
  - Hiponatremia sintomática grave: bolo de 100–150 mL de NaCl 3 % en 20 min.
  - Déficit de agua libre en la hipernatremia, sin bajar más de 8–10 mEq/L en 24 h.
  - Fuente: Adrogué & Madias, NEJM 2000; Spasovski, Eur J Endocrinol 2014.
- **Potasio (copiado de MI):**
  - KCl periférico ≤ 10 mEq/h con concentración ≤ 40 mEq/L; corregir el magnesio.
  - Hiperkalemia: gluconato de calcio 10 % 1 g IV en 3–5 min, insulina con glucosa, etc., tal como está en MI.
  - **Lo nuevo en UCI:** el ritmo por vía central, hasta 20 mEq/h con monitor (decisión 5).
- **Nutrición** (decisión 6):
  - Meta de 25 kcal/kg/día (peso real), avanzando ≤ 70 % los primeros 3 días.
  - Proteína de 1.2–2.0 g/kg/día.
  - Obesidad (ASPEN): IMC 30–50 → 11–14 kcal/kg de peso real; IMC > 50 → 22–25 kcal/kg de peso ideal. Proteína de 2.0 g/kg de peso ideal (IMC 30–40) o 2.5 (IMC ≥ 40).
  - Resta las kcal del propofol (1.1 kcal/mL) y de la dextrosa (3.4 kcal/g). Aviso de realimentación (fósforo).
  - Fuente: ASPEN/SCCM 2022 (Compher, JPEN 2022); ESPEN 2023 (Singer, Clin Nutr 2023).
  - Marco nacional: GPC IMSS de nutrición en el paciente crítico (clave POR PRECISAR).
- Historial, Rol y Ajustes (puente y respaldo cifrado), como en ORL. **Vision IA:** decisión P1.

## 3. Decisiones para el médico
### Clínicas (máximo 8; agrupables en 2 preguntas: «infusiones» y «escalas y criterios»)
1. **Diluciones estándar:**
   - Por defecto: los presets de la tabla 2.3 (los de Urg, más la dexmedetomidina de Anest), siempre editables y **guardados** en `ra_v1_uci_diluciones`, para que cada residente deje las de su hospital.
   - Alternativa A: el médico dicta las diluciones de su hospital y quedan fijas.
   - Alternativa B: editables, pero sin guardar.
2. **Rangos y avisos de las infusiones:**
   - Por defecto, como en la tabla:
     - Noradrenalina en **mcg/kg/min**, de 0.01 a 1.0, con avisos en 0.25, 0.5 y 1.0.
     - Propofol de 5 a 50 mcg/kg/min, con aviso de síndrome por infusión arriba de 4 mg/kg/h.
     - Midazolam de 0.02 a 0.1 mg/kg/h y fentanilo de 0.7 a 10 mcg/kg/h.
     - Dexmedetomidina de 0.2 a 0.7 mcg/kg/h, sin bolo.
   - Alternativa: noradrenalina en mcg/min sin peso, como en algunas UCI de México. *SSC 2021; Barr 2013; PADIS 2018.*
3. **Sepsis:**
   - Por defecto:
     - 30 mL/kg de peso real si hay hipotensión o lactato ≥ 4 (como Urg), con aviso de reevaluar en insuficiencia cardiaca, ERC u obesidad.
     - Hidrocortisona 50 mg IV c/6 h (200 mg/día) si la noradrenalina va en ≥ 0.25 mcg/kg/min por ≥ 4 h.
     - **Sin esquemas empíricos de antibiótico.**
   - Alternativa: agregar esquemas empíricos (requiere el antibiograma local; POR PRECISAR). *SSC 2021.*
4. **SDRA y ventilación:**
   - Por defecto:
     - **Definición global 2023**, con Berlín 2012 como referencia.
     - Corrección por altitud con un campo de presión barométrica (760 al inicio, editable, sin guardar). Se muestran el P/F crudo y el corregido.
     - VT de 6 mL/kg de peso predicho; Pplat ≤ 30 y ΔP ≤ 15.
     - Prono ≥ 16 h si P/F < 150.
     - Sin tabla PEEP/FiO₂.
   - Alternativa A: solo Berlín 2012.
   - Alternativa B: agregar la tabla PEEP/FiO₂ «baja» de ARDSNet.
   - *Matthay 2024; ESICM 2023; PROSEVA 2013.*
5. **Potasio por vía central:**
   - Por defecto: **solo la regla periférica de MI** (≤ 10 mEq/h, ≤ 40 mEq/L); por vía central, el texto «según el protocolo institucional» (POR PRECISAR).
   - Alternativa: hasta 20 mEq/h por vía central con monitor continuo.
6. **Nutrición:**
   - Por defecto: 25 kcal/kg/día de peso real (≤ 70 % los primeros 3 días) y proteína de 1.2–2.0 g/kg/día, con el ajuste por obesidad de ASPEN y descontando las kcal del propofol y la dextrosa.
   - Alternativa: 25 kcal/kg fijo, sin ajuste por obesidad ni progresión. *ASPEN 2022; ESPEN 2023.*
7. **SOFA y APACHE II:**
   - Por defecto: **SOFA original de 1996**, que es el que usa Sepsis-3; SOFA-2 (JAMA 2025) queda POR PRECISAR para la v1.1. APACHE II **solo con su puntaje**, sin porcentaje de mortalidad: ese porcentaje requiere el peso por categoría diagnóstica y se presta a malinterpretarse.
   - Alternativa: mortalidad aproximada por banda (Knaus 1985).
8. **Población:** por defecto, adultos de 16 años o más; con menos edad se bloquean las calculadoras con aviso «usar Pedi». Alternativa: 18 años o más.

### De privacidad y visibles
- **P1. Vision IA en UCI:**
  - Por defecto: **sin Vision IA en la v1.0.** Las fotos de monitores, gasometrías y radiografías portátiles casi siempre traen impresos el nombre y el expediente, y para la guardia aporta poco.
  - Alternativa: como en ORL, con recorte obligatorio y solo para radiografía de tórax.
- **P2. Nombre:**
  - Por defecto: id `uci`, «UCI Assist», tarjeta «Medicina Crítica (UCI)».
  - Alternativa A: id `critica`, «Crítica Assist».
  - Alternativa B: tarjeta «Terapia Intensiva (UTI)».
- **P3. Recetario:**
  - Por defecto: **no se integra** (sin botón «Emitir en Recetario»; `uci` no entra a `BORR_APPS`).
  - Alternativa: integrarlo solo para la receta de egreso de la UCI. Es poco útil, porque de la UCI se egresa a piso, no a casa.

## 4. Piezas técnicas
### 4.1 App (`apps/uci/`)
- **Generador:** `herramientas/parches/build_uci_v10.py`, con el método de `build_orl_v10.py` (`one`, `cut`, `rep` con conteos).
  - **Fuente: `apps/orl/index.html` v1.5 y `apps/orl/sw.js`**; el script afirma que el `APP_META` de ORL dice `version: "1.5"`.
  - Los `build_*_v10.py` viejos cortan de MG v1.3, que ya no existe.
- **Se conserva:** estructura Base44 «Suave», fichas, historial, rol, respaldo cifrado, RACore 1.1, `aiGuard` `ra-estricto` con vista previa, entrega de guardia y renal.
- **Se quita:**
  - La receta del RIS: el constructor de `tab-rx`, `buildProtocolData`, `validateReceta`, `formatRxItem`, `buildRecetaText`, el PDF o impresión de la receta y `ORL_DRUGS`.
  - El emisor: `raBuildBorrador`, `raSendToRecetario` y `#btn-receta-recetario`.
  - PediDose (solo adultos), Vision IA (si se aprueba el P1 por defecto) y todo el contenido ORL.
  - **Si al quitar la receta aparece algún acoplamiento** (por ejemplo, la nota que lee el plan de la receta), **el programador lo reporta en lugar de improvisar.**
- **Se agrega:**
  - `tab-rx` pasa a ser **Infusiones** (`data-tab="tab-inf"`, con un ícono que ya exista en el sprite, verificado con Grep).
  - `UCI_TOPICS`, `UCI_INFUSIONES`, `UCI_GLOSSARY` (SDRA, VMI, PEEP, Pplat, PAM, CVC, TRR, RASS, CAM-ICU…) y las plantillas de nota por sistemas.
- **Obligatorio:** los 4 usos de `"orl-legacy"` (`apps/orl/index.html` ~2529, ~2753, ~3558 y ~3559) pasan a **`"mg"`**. El generador afirma 0 apariciones.
- `callAiBridge` → `specialty: "medicina_critica"` (vía `APP_META.specialty`).
- `manifest.json` y `sw.js`: `uci-assist-v1.0`, `startsWith("uci-assist-")` y «UCI Assist sin conexión».

### 4.2 Pruebas del autodiagnóstico (meta ≥ 58; mínimo 50)
- **Se heredan unas 33:** renal, PII, iniciales, prefijos, puente, `sw.js`, contador, RACore y modo sin núcleo, centinela, bloqueo, negativo clínico, falla cerrada, chip y estilo Suave.
- **Se retiran unas 18:** PediDose, receta, Vision y borrador.
- **Nuevas (≈ 26):**
  - SOFA igual al de MI en un caso de 14 puntos; qSOFA.
  - APACHE II: todo normal a los 40 años = 0; a los 70 años = 5; con FiO₂ 0.6 usa A-aDO₂.
  - GCS intubado = «O3 M5 T», sin sumar V. RASS −4: CAM-ICU no valorable. CAM-ICU positivo y negativo. CPOT 3 = dolor.
  - P/F 80/0.5 = 160 (moderado). S/F 94/0.5 = 188 (moderado). S/F con SpO₂ 98 % no es válida. Altitud: Pb 610 → P/F corregido 128.
  - Peso predicho: hombre de 170 cm = 66.0 kg (VT 396 mL); mujer de 160 cm = 52.4 kg (VT 314 mL).
  - ΔP 18 y Pplat 32: alertas.
  - **Bombas**, iguales a las pruebas de Urg donde existen:
    - noradrenalina 0.1 mcg/kg/min, 70 kg, 32 mcg/mL = 13.13 mL/h, y a la inversa;
    - vasopresina 0.03 U/min = 9 mL/h;
    - dobutamina 5 = 21 mL/h;
    - propofol 25 = 10.5 mL/h;
    - midazolam 0.05 mg/kg/h = 3.5 mL/h;
    - fentanilo 1 mcg/kg/h = 7 mL/h;
    - dexmedetomidina 0.5 = 8.75 mL/h.
  - Aviso de vasopresina con noradrenalina 0.3. Aviso de síndrome por infusión con propofol 70 mcg/kg/min.
  - Sepsis: 30 mL/kg × 70 kg = 2,100 mL; la hidrocortisona solo aparece con noradrenalina ≥ 0.25.
  - Gasometría y sodio con los **mismos casos de las pruebas de MI** (Adrogué con NaCl 3 %; agua libre con Na 160 = 6.0 L).
  - Nutrición: 70 kg = 1,750 kcal y 84–140 g de proteína; IMC 35 con ajuste; 10 mL/h de propofol = 264 kcal/día descontadas.
  - Con menos de 16 años se bloquea.
  - Puente: `specialty` `medicina_critica`, sin datos del paciente.
  - **No existe `raSendToRecetario` y nunca se escribe `sessionStorage["ra_v1_receta_inbox"]`.**
  - Cada tema con fuente visible (o POR PRECISAR).
  - Negativo de PII: «PEEP 10, Pplat 28, NE 0.12 mcg/kg/min, RASS −2, Glasgow 10T, Kirby 160, Winter» llega intacto.

### 4.3 Hub
- La tarjeta `id: "uci"` pasa de `"soon"` a `"live"`, con `href: "./apps/uci/"`, `icon`, `version: "v1.0"`, `desc`, `tags` (con «N pruebas») y `keywords` (que ya incluyen uci, terapia intensiva, ventilación, apache y rass; se agregan sofa, sdra, noradrenalina, sepsis y uti).
- **`BK_APP_IDS` y `BK_LABELS` (`index.html` ~1112–1113): agregar `uci: "UCI Assist"`.**
- La subida del Hub (v0.11) se comparte con Derma si salen juntas; si no, v0.11 y v0.12.

### 4.4 Recetario
- **Sin cambios por UCI.** La prueba nueva del Recetario v1.17 (propuesta de Derma) afirma que un borrador con `origen.app = "uci"` se rechaza.
- No hay que agregar fármacos IV al catálogo.

### 4.5 e2e (`pruebas/e2e_ra.cjs`) y núcleo
- `uci` en el bucle de enlaces del Hub (línea 16), en el bucle de apps nuevas (~140, con `uci-assist-v1.0` y `/UCI Assist/`) y en `extraA` (~181). Regex de tarjeta: `/Medicina Crítica/`.
- Restaurar un respaldo con `ra_v1_uci_fichas` lo agrupa como «UCI Assist».
- UCI no deja `ra_v1_receta_inbox` en `sessionStorage` ni crea claves sin prefijo.
- IA con `specialty: "medicina_critica"` → la respuesta trae `specialty` (puente v35 en `puente_local.mjs`).
- `pruebas/ra-core.test.cjs`: `uci` en `A_APPS` (línea 110) y `ra_v1_uci_x` en las claves.

### 4.6 Puente v35 (repo `tyoassist-v29`; el mismo commit que Derma)
- `SPECIALTY_PROMPTS.medicina_critica`: «Especialidad: Medicina Crítica y Terapia Intensiva del adulto en México (NOM-004-SSA3-2012, NOM-025-SSA3-2013 y RIS). Organiza por sistemas (neurológico, hemodinámico, ventilatorio, renal-metabólico, infeccioso, hematológico, nutricional y dispositivos), conserva cifras exactas con su unidad (mcg/kg/min, mL/h, PaO2/FiO2, PEEP, Pplat, balance hídrico, lactato) y escalas exactas (SOFA, APACHE II, RASS, CAM-ICU, Glasgow). Nunca cambies ni inventes dosis, infusiones ni parámetros ventilatorios. No incluyas datos que identifiquen al paciente (ni número de cama). Marca lo dudoso como POR PRECISAR y los faltantes como [NO REFERIDO].»
- `SPECIALTY_ALIASES`: `uci`, `uti`, `critica`, `medicina_critica`, `terapia_intensiva`, `cuidados_intensivos`, `medicina_intensiva` y `medicina_del_enfermo_en_estado_critico` → `medicina_critica`. `resolveSpecialty` ya quita acentos y cambia espacios por `_`.
- Pruebas: `VERSION` 35, un bloque `NUEVAS_V35` con todos los alias, y la prueba «sin especialidad = v31» intacta.
- `wrangler.toml` no cambia. Nunca se leen `.env` ni `.dev.vars`.
- Sin el v35 desplegado, la IA de UCI funciona igual por `candidates`, pero sin el prompt de especialidad. Desplegar el v35 también publica el v34, que sigue sin confirmarse.

### 4.7 Documentos
- CLAUDE.md: la fila `uci | UCI Assist | v1.0 | N | A (derivada de ORL, sin receta)` y `uci` en la lista de prefijos.
- `README.md`, `docs/Resident-Assist-plan.md`, `docs/TRASPASO.md` y el comando de selftest.

## 5. Orden y riesgo
**Orden:**
0. Esperar a que MG v1.6.1 quede con commit (archivos compartidos modificados).
1. Respuestas del médico; en paralelo, el `auditor-clinico` revisa las claves GPC, NOM-025-SSA3-2013 y SOFA-2.
2. Puente v35 (en paralelo).
3. UCI v1.0 (programador; solo `apps/uci/` y el generador), en paralelo con Derma v1.0.
4. Integración junto con Derma: Hub, e2e, `ra-core.test.cjs` y documentos.
5. Autodiagnóstico oscuro y claro, e2e, 390 px; diff revisado por el arquitecto y el **auditor clínico (obligatorio por las infusiones)**; commit.

**Riesgos:**
| # | Riesgo | Prueba |
|---|---|---|
| R1 | mL/h equivocado (gravedad alta) o confusión mg/mcg | Casos cruzados con las pruebas de Urg, cálculo inverso, unidad visible en cada campo y prueba de 1 mg/mL frente a 1,000 mcg/mL |
| R2 | Restaurar agrupa UCI como «shared» | e2e de restauración |
| R3 | Al quitar la receta se rompe Notas o la entrega | Autodiagnóstico + e2e sin errores de JS |
| R4 | Número de cama + iniciales hacia la IA | Prueba: la entrega y la vista previa de la IA no llevan «cama N»; si la nota lo trae, la vista previa lo muestra. **Sin cambio de núcleo en la v1.0.** Si se quiere quitar «cama N» de forma automática, es RACore 1.2 (otra versión) |
| R5 | Falsos positivos de PII con epónimos (Kirby, Richmond, Adrogué) | Negativo clínico; si falla, se documenta para RACore 1.2 |
| R6 | Heredar `orl-legacy` | El generador afirma 0 apariciones |
| R7 | Corrección por altitud mal aplicada | Se muestran el crudo y el corregido; prueba con Pb 610 |
| R8 | TyO cambia con el v35 | `puente.test.js` «sin especialidad = v31» |

**Riesgo global: medio.** Es una app nueva, sin migración ni cambios en otras apps fuera del `BK_APP_IDS` del Hub. Las bombas tienen gravedad alta si fallan: se cruzan con las pruebas de Urg y pasan por el auditor clínico.
