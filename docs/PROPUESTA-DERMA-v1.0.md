# Propuesta: Derma Assist v1.0 (arquitecto, 4 dic 2026)

> **Aprobada por el médico el 4 dic 2026 (chat):** identidad «Derma Assist» (`derma`, especialidad `dermatologia`); «Emitir en Recetario»; análisis de foto por IA con recorte y casilla «sin rostro, genitales ni tatuajes»; corticoide tópico en 4 potencias (sin muy alta en < 12 años; clobetasol máx. 50 g/semana y 2 semanas; FTU); antihistamínico a dosis estándar sin esteroide automático; mupirocina c/12 h × 5 d; valaciclovir 1 g c/8 h × 7 d; permetrina repetida a los 7 d; ivermectina 200 mcg/kg solo con ≥ 15 kg y sin embarazo; tiña de la cabeza sin receta automática; doxiciclina hasta 12 semanas; isotretinoína solo con referencia.
>
> Estado: **propuesta**. No se construye nada hasta que el médico apruebe las decisiones de la sección 3.
> Nada de este documento cambia dosis de otras apps. Lo que no está verificado dice **POR PRECISAR**.

## 0. Qué es y por qué (resumen)
Una app nueva de guardia para Dermatología, hecha como ORL, Oftalmo y Radio: plantilla A, offline, estética Base44 «Suave».
Se enfoca en lo que urge de noche: reconocer SJS/NET y DRESS a tiempo (SCORTEN, RegiSCAR), urticaria con o sin anafilaxia y las infecciones de piel. También resuelve lo que se receta a diario en piel: corticoide tópico según zona y cantidad en unidades de punta de dedo (FTU).
Las dosis se copian de apps ya aprobadas (MG, Pedi, ORL, Urg) siempre que existan. Lo nuevo se le presenta al médico como decisión.

## 1. Id, nombre y prefijos
| Campo | Valor |
|---|---|
| id / carpeta | `derma` → `apps/derma/` (el Hub ya tiene la tarjeta «próxima» con `id: "derma"`) |
| Nombre visible | «Derma Assist»; tarjeta del Hub: «Dermatología» |
| `APP_META` | `{ id: "derma-assist", name: "Derma Assist", specialty: "dermatologia", version: "1.0", prefix: "ra_v1_" }` |
| `APP_KEY` | `"derma"` |
| Claves propias | `ra_v1_derma_fichas`, `ra_v1_derma_active_ficha`, `ra_v1_derma_history`, `ra_v1_derma_modules` (las mismas 4 que ORL usa con `KA()`; verificado: ORL solo llama `KA("fichas"/"active_ficha"/"history"/"modules")`) |
| Claves compartidas | Solo las de CLAUDE.md vía `K()`: `theme`, `med_*`, `conn_mode`, `proxy_url`, `proxy_token`, `apikey`, `model`, `hist_ttl`, `rol` |
| `CACHE_NAME` | `derma-assist-v1.0`; la limpieza solo borra `k.startsWith("derma-assist-")` |
| Plantilla | A, **derivada de ORL v1.5** (no de MG; ver 4.1) |

Ninguna clave existente empieza con `ra_v1_derma` (verificado con Grep). No hay migración.

## 2. Contenido de la v1.0 (guardia, 3 a. m.)
Cinco pestañas, igual que ORL: **Inicio · Urgencias · Recetas · Notas · Más**.
Atajos de la tira rápida: SCORTEN · RegiSCAR · Corticoide tópico · FTU · Urticaria · Celulitis · Escabiosis · Nota.

### 2.1 Inicio: escalas y calculadoras (todas deterministas, sin dosis)
| Herramienta | Qué calcula | Fuente |
|---|---|---|
| **SCORTEN** | 7 criterios de 1 punto: edad ≥ 40, cáncer, FC ≥ 120, desprendimiento > 10 % SCT, urea, glucosa > 252 mg/dL y HCO₃ < 20. Mortalidad: 0–1 = 3.2 %, 2 = 12.1 %, 3 = 35.3 %, 4 = 58.3 %, ≥ 5 = > 90 %. Calcular en las primeras 24 h y el día 3. | Bastuji-Garin, J Invest Dermatol 2000 |
| **SJS / superposición / NET** | Desprendimiento < 10 % = SJS; 10–30 % = superposición; > 30 % = NET | Bastuji-Garin, Arch Dermatol 1993 |
| **RegiSCAR (DRESS)** | Puntaje de −4 a 9: < 2 no es caso, 2–3 posible, 4–5 probable, > 5 definitivo | Kardaun, Br J Dermatol 2007 / 2013 |
| **% de SCT** | Palma del paciente con dedos ≈ 1 %; regla de los 9 en el adulto. Las tablas pediátricas (Lund-Browder) quedan para la v1.1. | Rhodes, Br J Dermatol 2013 (palma ≈ 0.8 %) |
| **PASI** | 4 regiones (cabeza 0.1, brazos 0.2, tronco 0.3, piernas 0.4); eritema, induración y escama de 0 a 4; área de 0 a 6. Rango 0–72; > 10 = moderada-grave («regla de los 10») | Fredriksson 1978; Finlay, Br J Dermatol 2005 |
| **SCORAD / oSCORAD** | A/5 + 7B/2 + C (máximo 103); < 25 leve, 25–50 moderada, > 50 grave. oSCORAD (sin C): < 15, 15–40, > 40 | European Task Force, Dermatology 1993; Kunz 1997 |
| **EASI** | Pesos de adulto (≥ 8 años) y de niño (0–7 años); 4 signos de 0 a 3; área de 0 a 6. Bandas: 1.1–7 leve, 7.1–21 moderada, 21.1–50 grave, > 50 muy grave | Hanifin, Exp Dermatol 2001; Leshem, Br J Dermatol 2015 |
| **ABCDE + «patito feo»** | Lista de cotejo, no puntaje. Con E (evolución) o con ≥ 1 criterio dudoso: referir a dermatología o dermatoscopia. **No se diagnostica melanoma.** | AAD; marco nacional: GPC de melanoma cutáneo del IMSS (clave POR PRECISAR) |
| Renal (CG y CKD-EPI 2021) y dosis pediátrica | Se conservan de la plantilla | ya aprobadas |

**Trampa de unidades en SCORTEN:** el criterio original es urea > 10 mmol/L, que equivale a **BUN > 28 mg/dL** o **urea > 60 mg/dL**. En México los laboratorios reportan las dos. Propuesta: el campo elige «BUN» o «urea» y convierte con urea = BUN × 2.14 (decisión 8).

### 2.2 Urgencias
- **SJS/NET:** SCORTEN y % de SCT; suspender el fármaco sospechoso (lista de alto riesgo: alopurinol, carbamazepina, lamotrigina, fenitoína, sulfonamidas, nevirapina, oxicams).
  - Criterios de UCI o de unidad de quemados: > 10 % de SCT o SCORTEN ≥ 2 (lo decide el médico, decisión 8).
  - **Sin dosis de inmunomoduladores en la v1.0** (ciclosporina, IgIV y esteroide son controvertidos): se manda a valoración. Fuente: UK guidelines SJS/TEN, BAD 2016 (Creamer, Br J Dermatol 2016); marco nacional: GPC IMSS de SJS/NET (clave POR PRECISAR).
- **DRESS:** RegiSCAR, órganos afectados (transaminasas, creatinina, eosinófilos) y suspender el fármaco. La dosis de esteroide sistémico queda **POR PRECISAR**: en la v1.0 se muestra solo como texto «valoración por dermatología/medicina interna».
- **Urticaria aguda, angioedema y anafilaxia:**
  - La anafilaxia usa la adrenalina IM **copiada de Urg** (0.01 mg/kg de 1 mg/mL; máximo 0.5 mg en el adulto) con su aviso de betabloqueador. Fuente: WAO 2020; marco nacional: GUIMA (Rev Alerg Mex; año POR PRECISAR).
  - Angioedema **sin ronchas** o con IECA: posible angioedema por bradicinina. Ni el antihistamínico ni el esteroide sirven: referir.
- **Infección grave de piel:** banderas rojas de fascitis necrosante (dolor desproporcionado, crepitación, bulas hemorrágicas, toxicidad, progresión en horas) → cirugía urgente. Sin LRINEC: su sensibilidad es baja y no descarta.
- **Zóster de riesgo:** oftálmico (signo de Hutchinson) → oftalmología el mismo día; diseminado o en inmunocomprometido → hospitalizar (aciclovir IV: dosis POR PRECISAR, sin receta automática).
- **Eritrodermia** (> 90 % SCT): hospitalizar; líquidos, temperatura y buscar la causa.

### 2.3 Recetas: protocolos (con «Emitir en Recetario»)
Regla: los fármacos usan **como clave el id exacto de `apps/receta/catalogo.js`**; así el Recetario los reconoce sin `RX_ALIAS`. Ids verificados: `hidrocortisona_topica`, `betametasona_topica`, `mometasona_topica`, `clobetasol`, `tacrolimus_topico`, `mupirocina`, `acido_fusidico`, `ketoconazol_topico`, `clotrimazol_topico`, `terbinafina_topica`, `terbinafina`, `permetrina`, `ivermectina`, `tretinoina_topica`, `peroxido_benzoilo`, `doxiciclina`, `aciclovir`, `valaciclovir`, `cefalexina`, `dicloxacilina`, `tmpsmx`, `clindamicina`, `cetirizina`, `loratadina`, `bilastina`, `fexofenadina`, `levocetirizina`, `prednisona`, `epinefrina`, `calamina`.

| Protocolo | Esquema propuesto (adulto salvo que se diga) | Origen de la dosis | Fuente |
|---|---|---|---|
| **Corticoide tópico por zona y potencia + FTU** | Calculadora: zona → potencia máxima permitida → gramos por aplicación y por semana. 1 FTU = 0.5 g (adulto). Total del cuerpo ≈ 40 FTU = 20 g por aplicación. Clobetasol: máximo 50 g/semana y ≤ 2 semanas continuas (tope que ya tiene el catálogo). | **nueva** (decisión 1) | Long & Finlay, Clin Exp Dermatol 1991; Long, Br J Dermatol 1998 (FTU pediátrica); BNF 2025 |
| **Urticaria aguda** | Antihistamínico H1 de 2.ª generación a dosis estándar: cetirizina 10 mg c/24 h (alternativas: loratadina 10, bilastina 20, fexofenadina 180, levocetirizina 5). Niño: cetirizina 0.25 mg/kg/día desde 6 meses (**copiada de Pedi**). Sin hidroxizina de rutina. | estándar del catálogo; Pedi | EAACI/GA²LEN/EuroGuiDerm/APAAACI 2021 (Zuberbier, Allergy 2022) |
| **Celulitis / erisipela** | No purulenta: cefalexina 500 mg c/6 h por 5 días. Purulenta: drenaje + TMP-SMX 160/800 c/12 h. Alergia a betalactámicos o embarazo (purulenta): clindamicina 300 mg c/8 h. Niño: cefalexina 50 mg/kg/día c/8 h (máximo 2 g/día). | **copiado de MG y de Pedi** (y plantilla `celulitis` del Recetario) | IDSA 2014 (Stevens, CID 2014) |
| **Impétigo** | Localizado: mupirocina 2 % c/12 h por 5 días. Extenso o bulloso: el esquema oral de celulitis por 7 días. | **nueva** (decisión 3) | IDSA 2014; NICE NG153 (2020) |
| **Herpes zóster** | Valaciclovir 1 g c/8 h por 7 días, idealmente en ≤ 72 h. Ajuste renal **copiado de ORL** (30–49: 1 g c/12 h; 10–29: 1 g c/24 h). Alternativa: aciclovir 800 mg 5 veces al día por 7 días. Niños sin receta automática. | ORL (Bell); nueva para zóster (decisión 4) | Dworkin, CID 2007; marco nacional: GPC IMSS de herpes zóster (clave POR PRECISAR) |
| **Escabiosis** | Permetrina 5 % del cuello a los pies (incluida la cabeza en < 2 años y adultos mayores), 8–12 h y repetir a los 7 días; desde los 2 meses. Alternativa: ivermectina 200 mcg/kg VO con alimento, repetir en 7 días; solo con ≥ 15 kg y sin embarazo ni lactancia. Contactos al mismo tiempo; ropa a 60 °C o en bolsa cerrada 72 h. Costrosa → referir. | **nueva** (decisión 5) | IUSTI/EADV 2016 (Salavastru, JEADV 2017); CDC 2024 |
| **Tiña del cuerpo, inguinal y pie** | Clotrimazol 1 % c/12 h por 2–4 semanas (seguir 1–2 semanas tras la curación) o terbinafina 1 % c/24 h por 1–2 semanas. **Tiña de la cabeza:** requiere tratamiento oral; en la v1.0 solo texto y referencia (decisión 6). | **nueva** | BAD 2014 tinea capitis (Fuller, Br J Dermatol 2014); IDSA/AAD |
| **Acné** | Leve: tretinoína 0.025–0.05 % por la noche + peróxido de benzoilo 2.5–5 % por la mañana. Moderado inflamatorio: además doxiciclina 100 mg c/24 h hasta 12 semanas (nunca en < 8 años ni en embarazo). Isotretinoína: **solo referencia**, nunca receta automática. | **nueva** (decisión 7) | AAD 2024 (Reynolds, JAAD 2024) |
| **Dermatitis atópica** | Emoliente diario (texto libre; no está en el catálogo); corticoide tópico según la calculadora de zona; cara y pliegues: tacrolimus 0.03 % c/12 h (de 2 a 15 años) o 0.1 % (≥ 16 años). Sin antihistamínico oral para el eccema. | **nueva** (decisión 7) | AAD 2023 (Sidbury/Davis, JAAD 2023) |

Cada protocolo muestra fuente y año visibles, y marco nacional (GPC del IMSS) cuando exista. **Todas las claves GPC de esta app están POR PRECISAR**: el `auditor-clinico` las verifica en el listado oficial del IMSS, igual que en `docs/AUDITORIA-GPC-ORL-OFT-RADIO.md`. Nunca se enlaza `cenetec-difusion.com`.

Fuera del catálogo del Recetario (se recetan como **medicamento libre**, sin verificación de alertas): adapaleno, pimecrolimus, griseofulvina, famciclovir y emolientes. Agregarlos al catálogo sería otra versión del Recetario, no parte de la v1.0.

### 2.4 Notas
- Nota dermatológica NOM-004 con la morfología: topografía, lesión primaria y secundaria, número, color, bordes, tamaño en mm/cm y distribución.
- Glosario `DERMA_GLOSSARY` (SJS, NET, DRESS, SCT, FTU, DA, PASI…).
- IA con la especialidad `dermatologia`.

### 2.5 Más
Vision IA (decisión de privacidad P1), Historial, Rol y Ajustes (puente y respaldo cifrado), como en ORL.

## 3. Decisiones para el médico
### Clínicas (máximo 8; agrupables en una sola pregunta «apruebo el paquete por defecto»)
1. **Corticoide tópico:**
   - Por defecto:
     - Clasificación en **4 grupos** (baja: hidrocortisona; media: POR PRECISAR, porque el catálogo no tiene un corticoide de potencia media pura; alta: betametasona, mometasona; muy alta: clobetasol).
     - Cara, párpados, pliegues, genitales y área del pañal: solo baja (media ≤ 2 semanas).
     - Muy alta potencia: no en < 12 años sin dermatólogo.
     - FTU de Long & Finlay 1991 y la FTU pediátrica por edad de Long 1998.
   - Alternativa: las 7 clases de EUA. *Cita: BNF 2025; AAD 2023.*
2. **Urticaria:**
   - Por defecto: H1 de 2.ª generación a dosis estándar. **Sin aumento automático hasta 4×**: rebasaría el tope del catálogo, así que se muestra solo como texto «a criterio del especialista, urticaria crónica».
   - Esteroide corto: **POR PRECISAR**. Por defecto, sin receta automática.
   - Alternativa: prednisona 0.5–1 mg/kg/día (máximo 50 mg) por 3–5 días (EAACI 2021 permite ≤ 10 días, sin fijar la dosis).
3. **Impétigo:** por defecto mupirocina 2 % c/12 h por 5 días (IDSA 2014). Alternativa: ácido fusídico 2 % c/8 h por 5–7 días (NICE NG153 2020).
4. **Zóster:** por defecto valaciclovir 1 g c/8 h por 7 días, con el ajuste renal de ORL; niños e inmunocomprometidos sin receta automática. Alternativa: aciclovir 800 mg 5 veces al día por 7 días. *Dworkin, CID 2007.*
5. **Escabiosis:**
   - Por defecto: permetrina 5 %, 2 aplicaciones separadas por 7 días (desde los 2 meses).
   - Ivermectina 200 mcg/kg, repetir en 7 días, por peso con tabletas de 6 mg: 15–24 kg = 3 mg, 25–35 = 6, 36–50 = 9, 51–65 = 12, 66–79 = 15, ≥ 80 = 200 mcg/kg.
   - Bloqueo con < 15 kg, embarazo o lactancia. *IUSTI 2016; CDC 2024.*
6. **Tiña de la cabeza:** por defecto **sin receta automática en la v1.0** (POR PRECISAR).
   - En México predomina *Microsporum canis*: la griseofulvina rinde más, pero no está en el catálogo. La terbinafina rinde menos contra *Microsporum*.
   - Alternativa: terbinafina por peso (10–20 kg 62.5 mg; 20–40 kg 125 mg; > 40 kg 250 mg) por 4 semanas. *BAD 2014.*
7. **Acné y dermatitis atópica:** por defecto como en la tabla: doxiciclina 100 mg/día ≤ 12 semanas e isotretinoína solo con referencia; tacrolimus 0.03 % de 2 a 15 años y 0.1 % desde 16. *AAD 2024; AAD 2023.*
8. **SJS/NET y DRESS:**
   - Por defecto:
     - SCORTEN con selector BUN/urea (BUN > 28 mg/dL equivale a urea > 60 mg/dL).
     - UCI o unidad de quemados con > 10 % de SCT o SCORTEN ≥ 2.
     - Sin dosis de inmunomodulador ni de esteroide en la v1.0 (POR PRECISAR).
   - *Creamer, BAD 2016; Kardaun 2013.*

### De privacidad y visibles
- **P1. Vision IA en Derma.**
  - Por defecto: **incluida, con el candado de ORL** (recorte obligatorio, JPEG ≤ 1600 px, la foto nunca va a `localStorage`).
  - El candado se refuerza con una casilla nueva: «sin rostro, genitales, tatuajes ni datos del paciente».
  - Solo pide **descripción morfológica**, sin diagnóstico de malignidad.
  - Alternativa: sin Vision IA en la v1.0.
  - Riesgo: en dermatología la foto puede mostrar zonas íntimas (dato sensible, LFPDPPP art. 3-VI).
- **P2. Nombre visible:** «Derma Assist» / «Dermatología» (ya anunciado en el Hub como próxima).

## 4. Piezas técnicas
### 4.1 App (`apps/derma/`)
- **Generador:** `herramientas/parches/build_derma_v10.py`, con el mismo método que `build_orl_v10.py`: `one()`, `cut()` y `rep(viejo, nuevo, veces)`; cada corte afirma su conteo.
  - **Fuente: `apps/orl/index.html` v1.5 y `apps/orl/sw.js`.** Los `build_*_v10.py` anteriores cortan de MG v1.3, que ya no existe: MG va en v1.6.1 y hoy tiene trabajo sin commit.
  - El script empieza afirmando que el `APP_META` de ORL dice `version: "1.5"`, para fallar si ORL cambia.
- **Se conserva de ORL:** encabezado y barra Base44 «Suave», hojas modales, fichas, historial con `hist_ttl`, rol, respaldo cifrado (600,000), RACore 1.1 (`../../core/ra-core-1.1.js` en `CORE_ASSETS`), `aiGuard` `ra-estricto` con vista previa, emisor `raBuildBorrador()` / `raSendToRecetario()` / `#btn-receta-recetario` y el candado de Vision.
- **Se sustituye:**
  - Contenido clínico: `ORL_TOPICS` / `ORL_DRUGS` / `ORL_GLOSSARY` / `RX_PROTOS` → `DERMA_TOPICS` / `DERMA_DRUGS` / `DERMA_GLOSSARY` / `RX_PROTOS`.
  - Atajos de la tira (`data-qact`), textos de marca, `spec-pill`, sprite `i-brand` (`orlBg`/`orlAu` → `dermaBg`/`dermaAu`) e `icon.svg`.
- **Obligatorio:** cambiar los 4 usos de `"orl-legacy"` (`apps/orl/index.html` ~2529, ~2753, ~3558, ~3559) por el perfil **`"mg"`**. `orl-legacy` es el perfil viejo y más débil de ORL v1.0 (un solo folio); una app nueva no debe heredarlo.
- `callAiBridge` ya manda `specialty: APP_META.specialty` → `"dermatologia"`. La prueba del cuerpo del puente (ORL ~3389) se ajusta a `dermatologia`.
- `manifest.json` (nombre, `short_name` «Derma Assist» y descripción) y `sw.js` (`derma-assist-v1.0`, `startsWith("derma-assist-")`, «Derma Assist sin conexión»).

### 4.2 Pruebas del autodiagnóstico (meta ≥ 60; mínimo 50)
- **Se heredan unas 40 de infraestructura:** renal, PediDose, PII, iniciales, prefijos, puente con `candidates`, Vision, `sw.js`, contador, RACore y modo sin núcleo, centinela, bloqueo, negativo clínico, falla cerrada, chip, borrador con lista blanca e ítems iguales a lo impreso, y estilo Suave.
- **Nuevas (≈ 22):**
  - Escalas: SCORTEN (0, 3 y 7 puntos; BUN 29 = 1 punto y urea 60 = 0 puntos); clasificación 9 %, 20 % y 35 %; RegiSCAR (caso definitivo > 5 y −4 mínimo); PASI 0 y 72, con un caso intermedio; SCORAD A/5 + 7B/2 + C; EASI con peso de niño frente a adulto.
  - FTU: adulto 40 FTU = 20 g; niño de 3–5 años por tabla.
  - Corticoide: muy potente en la cara bloquea; clobetasol > 50 g/semana avisa.
  - Escabiosis: permetrina en < 2 meses bloquea; ivermectina < 15 kg o embarazo bloquea; tabla de ivermectina por peso.
  - Valaciclovir: TFG 40 → 1 g c/12 h.
  - Doxiciclina: < 8 años o embarazo bloquea.
  - Celulitis igual a MG: cefalexina 500 c/6 h × 5 d.
  - Cada tema con fuente visible (o POR PRECISAR).
  - `DERMA_DRUGS`: cada clave es un id del catálogo o está en la lista de libres.
  - Negativo clínico de PII: «Signo de Nikolsky positivo, Auspitz, SCORTEN 3, Koebner» llega intacto (ver riesgo R4).

### 4.3 Hub (`index.html` y `sw.js` de la raíz)
- La tarjeta `id: "derma"` pasa de `status: "soon"` a `"live"`, con `href: "./apps/derma/"`, `icon: "./apps/derma/icon.svg"`, `version: "v1.0"`, `desc`, `tags` (con «N pruebas») y `keywords`.
- **`BK_APP_IDS` y `BK_LABELS` (index.html ~1112–1113): agregar `derma: "Derma Assist"`.** Sin esto, la hoja «Revisar antes de restaurar» agrupa las claves de Derma como «shared».
- Hub v0.11: `ver-pill`, comentario de cabecera y pie, y `CACHE_NAME = "resident-assist-hub-v0.11"`.

### 4.4 Recetario (requisito para «Emitir en Recetario»)
- **Recetario v1.17:** agregar `derma: "Derma Assist"` a `BORR_APPS` (`apps/receta/index.html:1167`).
  - **Sin esto, el Recetario rechaza el borrador con «App de origen no reconocida»** (línea ~4938), y `volverUrl` no regresa a Derma.
- `RX_ALIAS`: vacío para Derma si se cumple la regla de usar los ids del catálogo.
- +1 prueba: un borrador de `derma` se acepta y uno de `uci` se rechaza.
- `CACHE_NAME = "receta-assist-v1.17"`, contador 95 y tarjeta del Hub.
- No se agregan fármacos al catálogo en esta tanda.

### 4.5 e2e (`pruebas/e2e_ra.cjs`)
- `derma` en el bucle de enlaces del Hub (línea 16), en el bucle de apps nuevas (línea ~140, con `derma-assist-v1.0` y `/Derma Assist/`) y en `extraA` (~181: caché con `/core/ra-core-1.1.js`, sin red y con `/core/**` bloqueado).
- La regex de tarjetas ya incluye `/Dermatolog/`; el texto cambia a «Dermatología activa».
- Caché del Hub `resident-assist-hub-v0.11`.
- Flujo Derma → «Emitir en Recetario» → `#importar` → emitir: la receta queda cifrada, sin claves nuevas en `localStorage` y sin el borrador.
- Restaurar un respaldo con `ra_v1_derma_fichas` lo agrupa como «Derma Assist».
- IA: un POST con `specialty: "dermatologia"` responde con `specialty` (con el puente v35 en `puente_local.mjs`).
- `pruebas/ra-core.test.cjs`: agregar `derma` a `A_APPS` (línea 110) y `ra_v1_derma_x` a las claves.

### 4.6 Puente v35 (repo `tyoassist-v29`, commit propio; compartido con UCI)
- `VERSION = "35"`.
- `SPECIALTY_PROMPTS.dermatologia`: «Especialidad: Dermatología en México (NOM-004-SSA3-2012 y RIS). Describe lesiones con morfología dermatológica (topografía, lesión primaria y secundaria, número, color, bordes, tamaño en mm/cm y distribución), conserva escalas exactas (SCORTEN, RegiSCAR, PASI, SCORAD, EASI, % de superficie corporal) y no inventes hallazgos de dermatoscopia ni de biopsia. La descripción de imágenes es orientativa y no diagnostica malignidad. No incluyas datos que identifiquen al paciente (rostro, tatuajes o marcas distintivas). Marca lo dudoso como POR PRECISAR y los faltantes como [NO REFERIDO].»
- `SPECIALTY_ALIASES`: `derma`, `dermatologia`, `dermatologia_y_venereologia` → `dermatologia`.
- `puente.test.js`: las 5 líneas `assert.equal(d.version, "34")` pasan a `"35"`; un bloque `NUEVAS_V35` como `NUEVAS_V34` (alias → `ok`/`text`/`specialty`); la prueba «sin especialidad = igual que v31» se queda intacta.
- **Sin el v35 desplegado, la IA de Derma igual funciona:** el v34 no reconoce la especialidad, responde como a TyO (con `candidates`) y la app lee `candidates`. Solo falta el prompt de especialidad.
- **El v34 todavía no se confirma en Cloudflare:** desplegar el v35 publica los dos. El médico confirma «Success» en Deployments.

### 4.7 Documentos
- CLAUDE.md: fila de la tabla (`derma | Derma Assist | v1.0 | N | A (derivada de ORL)`) y `derma` en la lista de prefijos `ra_v1_<app>_*`.
- `README.md` (árbol), `docs/Resident-Assist-plan.md` y `docs/TRASPASO.md`; el comando de selftest con `derma`.

## 5. Orden y riesgo
**Orden:**
0. Esperar a que el trabajo de MG v1.6.1 quede con commit; hoy `index.html`, `pruebas/e2e_ra.cjs`, CLAUDE.md y el plan están modificados.
1. Respuesta del médico y, en paralelo, el `auditor-clinico` verifica las claves GPC.
2. Puente v35 (en paralelo; otro repo).
3. Recetario v1.17 (`BORR_APPS`).
4. Derma v1.0 (programador; solo `apps/derma/` y el generador). En paralelo con UCI v1.0.
5. Integración: Hub v0.11, e2e, `ra-core.test.cjs` y documentos. Es una sola llamada, porque los archivos son compartidos con UCI.
6. Pruebas: autodiagnóstico oscuro y claro, e2e, 390 px. Después, revisión del diff por el arquitecto y el auditor clínico, y commit.

**Riesgos y cómo se prueban:**
| # | Riesgo | Prueba |
|---|---|---|
| R1 | Claves sin prefijo o compartidas con otro nombre | Prueba heredada «Ninguna clave sin prefijo» + la regex del e2e para `ra_v1_fichas`, `ra_v1_history`, `ra_v1_modules` y `ra_v1_active_ficha` |
| R2 | Restaurar agrupa Derma como «shared» | e2e de restauración con `ra_v1_derma_fichas` |
| R3 | El Recetario rechaza el borrador | Prueba nueva del Recetario v1.17 + e2e del flujo |
| R4 | Falso positivo de PII con epónimos (Nikolsky, Auspitz, Koebner, Darier, Tzanck, Breslow): el envío a la IA se bloquea. **No es fuga, es estorbo.** La lista de términos no-nombre vive en `core/ra-core-1.1.js` (~536–544) y cambiarla sería RACore 1.2 (otra versión para todas las apps) | Prueba de negativo clínico. Si falla, se documenta POR PRECISAR para RACore 1.2; no se toca el núcleo en la v1.0 |
| R5 | Heredar `orl-legacy` (perfil débil) | El generador afirma 0 apariciones de `orl-legacy` en `apps/derma/index.html` |
| R6 | Fotos de zonas íntimas a la IA | Decisión P1 + candado con casilla nueva + prueba «sin recorte no hay fetch» |
| R7 | TyO cambia con el v35 | `puente.test.js` «sin especialidad = v31» y e2e de TyO |

**Riesgo global: bajo-medio.** Es una app nueva sin migración. Toca dos archivos compartidos: el `BK_APP_IDS` del Hub y el `BORR_APPS` del Recetario. El riesgo clínico se concentra en las decisiones 1, 5 y 6.
