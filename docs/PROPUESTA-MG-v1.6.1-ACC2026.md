# Propuesta MG v1.6.1: dislipidemia con ACC/AHA 2026 + PREVENT

**Aprobada (migración) por el médico el 4 dic 2026; dosis por intensidad aprobadas; regla renal (KDIGO 2013) confirmada por el médico el 5 dic 2026: rosuvastatina máximo 10 mg con TFG < 60 y atorvastatina máximo 20 mg con TFG < 30, ambas como ⛔ (MG v1.6.2). Metas de ayuno del adulto mayor (ADA 2026, Tabla 13.1) también confirmadas.**

Fecha de la investigación: 5 dic 2026. Es solo investigación: no cambia dosis ni criterios. Todo lo clínico necesita la aprobación escrita del Dr. Garduño antes de programarse.

**Fuentes primarias consultadas**
- **Guía:** Blumenthal RS et al. *2026 ACC/AHA/AACVPR/ABC/ACPM/ADA/AGS/APhA/ASPC/NLA/PCNA Guideline on the Management of Dyslipidemia*. Circulation 2026;153 (DOI 10.1161/CIR.0000000000001423) y JACC (DOI 10.1016/j.jacc.2025.11.016). Leí el texto completo en PDF (versión de Circulation). Las secciones y tablas que cito abajo son de ese texto.
- **PREVENT:** Khan SS et al. *Development and Validation of the AHA PREVENT Equations*. Circulation 2024;149:430–449 (DOI 10.1161/CIRCULATIONAHA.123.067626).
- **Coeficientes:** los transcribí de 2 implementaciones independientes que coinciden dígito por dígito:
  - `vmtools/R/calcPREVENT.ASCVD.R`, que cita a Khan 2024;
  - `pyprevent/prevent/_base.py`, que se valida contra el paquete R oficial de la AHA «AHAprevent» con una tolerancia de 1e-9.
  - Los valores esperados se contrastaron además con el paquete R **preventr**: su README y `tests/testthat/test-estimate_risk.R`.
- **Calculadora oficial de la AHA:** su API (`professional.heart.org/.../PreventCalculate`) bloquea clientes automatizados (Cloudflare). No se consultó en vivo.

---

## 1. PREVENT: modelo base, riesgo de ASCVD a 10 años

### 1.1 Qué modelo usa la guía 2026
- **Para decidir el tratamiento hipolipemiante se usa PREVENT-ASCVD a 10 años, modelo base.** La Tabla 11 lo dice en su nota: «For the purposes of risk assessment in decision-making for LLT, the PREVENT-ASCVD equations version should be used». El desenlace es ASCVD «dura»: IAM no fatal, muerte por cardiopatía coronaria o EVC fatal o no fatal.
- La CVD total (ASCVD + insuficiencia cardiaca) sirve para decidir el tratamiento antihipertensivo, no la estatina.
- El riesgo a 30 años (edad 30–59) solo se usa en la recomendación del grupo de riesgo bajo (§4.2.3.7, rec. 3).
- **Fe de erratas del 14 oct 2026** (DOI 10.1161/CIR.0000000000001491): corrige solo los coeficientes de HbA1c, es decir, los modelos HbA1c y completo. **El modelo base no cambió.** Lo confirman las notas de preventr 0.12.1 y que las pruebas del modelo base siguen dando los mismos valores.

### 1.2 Variables y transformaciones
Colesterol en mmol/L: **mg/dL × 0.02586**. Para la TFG se usa CKD-EPI 2021 sin raza (Khan 2024).

| Término | Fórmula |
|---|---|
| `A` (edad) | (edad − 55) / 10 |
| `NH` (no-HDL) | (CT − HDL) × 0.02586 − 3.5 |
| `H` (HDL) | (HDL × 0.02586 − 1.3) / 0.3 |
| `SL` (TAS por debajo de 110) | (min(TAS, 110) − 110) / 20 |
| `SH` (TAS por encima de 110) | (max(TAS, 110) − 130) / 20 |
| `DM`, `TAB`, `ANTIHTA`, `EST` | 0/1. `TAB` = fumador actual; `EST` = toma estatina o hipolipemiante |
| `EL` (TFG por debajo de 60) | (min(TFG, 60) − 60) / −15 |
| `EH` (TFG por encima de 60) | (max(TFG, 60) − 90) / −15 |

**Fórmula logística:**
- `x = constante + Σ βᵢ·términoᵢ`
- `riesgo = eˣ / (1 + eˣ)`, que se expresa en %.

### 1.3 Coeficientes: ASCVD a 10 años, modelo base

| Término | Mujer | Hombre |
|---|---|---|
| Constante | −3.819975 | −3.500655 |
| A | 0.719883 | 0.7099847 |
| NH | 0.1176967 | 0.1658663 |
| H | −0.151185 | −0.1144285 |
| SL | −0.0835358 | −0.2837212 |
| SH | 0.3592852 | 0.3239977 |
| DM | 0.8348585 | 0.7189597 |
| TAB | 0.4831078 | 0.3956973 |
| EL | 0.4864619 | 0.3690075 |
| EH | 0.0397779 | 0.0203619 |
| ANTIHTA | 0.2265309 | 0.2036522 |
| EST | −0.0592374 | −0.0865581 |
| ANTIHTA × SH | −0.0395762 | −0.0322916 |
| EST × NH | 0.0844423 | 0.114563 |
| A × NH | −0.0567839 | −0.0300005 |
| A × H | 0.0325692 | 0.0232747 |
| A × SH | −0.1035985 | −0.0927024 |
| A × DM | −0.2417542 | −0.2018525 |
| A × TAB | −0.0791142 | −0.0970527 |
| A × EL | −0.1671492 | −0.1217081 |

### 1.4 Coeficientes: CVD total a 10 años, modelo base
Es solo de referencia: **no se usa para decidir la estatina.** Los términos son los mismos.

| Término | Mujer | Hombre |
|---|---|---|
| Constante | −3.307728 | −3.031168 |
| A | 0.7939329 | 0.7688528 |
| NH | 0.0305239 | 0.0736174 |
| H | −0.1606857 | −0.0954431 |
| SL | −0.2394003 | −0.4347345 |
| SH | 0.360078 | 0.3362658 |
| DM | 0.8667604 | 0.7692857 |
| TAB | 0.5360739 | 0.4386871 |
| EL | 0.6045917 | 0.5378979 |
| EH | 0.0433769 | 0.0164827 |
| ANTIHTA | 0.3151672 | 0.288879 |
| EST | −0.1477655 | −0.1337349 |
| ANTIHTA × SH | −0.0663612 | −0.0475924 |
| EST × NH | 0.1197879 | 0.150273 |
| A × NH | −0.0819715 | −0.0517874 |
| A × H | 0.0306769 | 0.0191169 |
| A × SH | −0.0946348 | −0.1049477 |
| A × DM | −0.27057 | −0.2251948 |
| A × TAB | −0.078715 | −0.0895067 |
| A × EL | −0.1637806 | −0.1543702 |

**POR PRECISAR:** el número exacto de la tabla del suplemento de Khan 2024 donde vienen estos coeficientes. pyprevent llama «Tabla S25» al ejemplo resuelto de la mujer de 50 años.

### 1.5 Rangos válidos
Son los de preventr, `helpers.R`, con base en Khan 2024. Fuera de rango, **no se calcula**: muestra «fuera del rango validado».

| Variable | Rango |
|---|---|
| Edad | 30–79 años |
| CT | 130–320 mg/dL (3.36–8.28 mmol/L) |
| HDL | 20–100 mg/dL (0.52–2.59 mmol/L) |
| TAS | 90–180 mmHg |
| TFG | 15–140 mL/min/1.73 m² |
| IMC | 18.5–39.9; solo se usa para insuficiencia cardiaca, ASCVD no lo usa |

Además, la guía (§4.2.3.7, rec. COR 1) restringe PREVENT a **adultos sin ASCVD ni aterosclerosis subclínica y con LDL de 70–189 mg/dL**. Con LDL ≥ 190 o hipercolesterolemia familiar heterocigota **no** se usa: la guía da COR 3 a calcular riesgo con escalas poblacionales en la HFHe (§4.2.4.1).

### 1.6 Casos de prueba (tolerancia ±0.1 puntos porcentuales)
Los recalculé con los coeficientes de arriba en Python. En todos, `EST` = 0 salvo que se indique otra cosa.

| # | Caso | ASCVD 10 a | CVD 10 a | Fuente del valor esperado |
|---|---|---|---|---|
| 1 | Mujer, 50 a, CT 200, HDL 45, TAS 160, con antihipertensivo, DM sí, no fuma, TFG 90, sin estatina | **9.195 %** | 14.684 % | preventr README y prueba «Base model works, female»: 0.092 / 0.147. Ejemplo de vignette de Khan 2024 (llamado «Tabla S25» en pyprevent) |
| 2 | Hombre con los mismos datos | **10.194 %** | 16.317 % | preventr, prueba «Base model works, male»: 0.102 / 0.163 |
| 3 | Mujer, 45 a, CT 200, HDL 60, TAS 120, sin antihipertensivo, DM sí, no fuma, TFG 95 | **2.102 %** | 3.379 % | pyprevent `r_reference.csv`, caso `vignette_base_female_45`, generado con el paquete R oficial AHAprevent: 2.10198 / 3.37941 |
| 4 | Hombre, 75 a, CT 240, HDL 90, TAS 130, con antihipertensivo, **con estatina**, sin DM, no fuma, TFG 105 | **10.594 %** | 18.166 % | pyprevent `r_reference.csv`, caso `vignette_uacr_male_75`, modelo base: 10.59424 / 18.16625 |

Casos extra para el autodiagnóstico. Son de cálculo propio y no tienen fuente externa:

| Caso | ASCVD 10 a |
|---|---|
| Hombre 66 a, CT 188, HDL 52, TAS 148, sin antihipertensivo, con estatina, DM sí, fuma, TFG 67 | 14.205 % |
| Hombre 60 a, CT 210, HDL 45, TAS 140, sin otros factores, TFG 80 | 5.568 % (intermedio) |
| Mujer 70 a, CT 220, HDL 50, TAS 150, con antihipertensivo, fuma, TFG 45 | 16.273 % (alto) |

---

## 2. Recomendaciones clave de la guía ACC/AHA 2026

### 2.1 Categorías de riesgo en prevención primaria
§4.2.3.2 y §4.2.3.7 (COR 1, LOE B): adultos de 30–79 años, sin ASCVD y con LDL 70–189.

| Categoría | PREVENT-ASCVD 10 a | Equivalente aproximado en la PCE (Tabla 12) |
|---|---|---|
| Bajo | < 3 % | < 5 % |
| Limítrofe | 3 a < 5 % | 5 a < 7.5 % |
| Intermedio | 5 a < 10 % | 7.5 a < 20 % |
| Alto | ≥ 10 % | ≥ 20 % |

### 2.2 Quién recibe estatina y de qué intensidad

**Prevención primaria por PREVENT (§4.2.3.7)**

| Riesgo | Indicación | Recomendación |
|---|---|---|
| Bajo (< 3 %), 30–59 a, LDL < 160 y riesgo a 30 a < 10 % | Solo estilo de vida | COR 1, A |
| Bajo (< 3 %) con LDL 160–189 **o** riesgo a 30 a ≥ 10 % | Estatina de intensidad moderada es razonable | COR 2a, C-LD |
| Limítrofe (3–< 5 %) | Si se decide tratar: intensidad moderada, reducción del LDL de 30–49 % | COR 2a, A |
| Intermedio (5–< 10 %) | Al menos intensidad moderada, reducción de 30–49 %. En la parte alta del rango, alta intensidad (≥ 50 %) | COR 1, A |
| Alto (≥ 10 %) | Alta intensidad, reducción del LDL ≥ 50 % | COR 1, A |

**Potenciadores (§4.2.3.3, Tabla 13)**
- En el riesgo limítrofe es razonable considerarlos (COR 2a). Incluyen:
  - antecedente familiar de ASCVD prematura;
  - ascendencia de mayor riesgo, como sudasiática o filipina;
  - Lp(a) ≥ 125 nmol/L (50 mg/dL);
  - enfermedades inflamatorias crónicas, entre otros.
- La lista completa de la Tabla 13 queda **POR PRECISAR** en el documento: solo transcribí sus primeras filas.
- Si la PCRas es ≥ 2 mg/L en 2 ocasiones, en el riesgo limítrofe la estatina de alta intensidad es útil (COR 2a, B-R).
- Marcadores reproductivos (§4.2.3.4, COR 2a): menopausia antes de los 45 años y complicaciones del embarazo (hipertensión gestacional, preeclampsia, diabetes gestacional, parto pretérmino).

**Calcio coronario (CAC; §4.2.3.6 y §4.2.7)**
Se considera en hombres ≥ 40 años y mujeres ≥ 45 años con riesgo intermedio, o limítrofe seleccionado, cuando hay duda (COR 1).

| CAC | Conducta | Meta de LDL | Recomendación |
|---|---|---|---|
| 0 | Diferir y repetir el CAC en 3–7 años, **excepto** con LDL ≥ 190, DM y edad > 40, tabaquismo actual o antecedente familiar fuerte | — | COR 2a |
| 1–99 y < p75 | Intensidad moderada | < 100 | COR 2a |
| > 0 | Iniciar tratamiento, sobre todo si CAC ≥ 100 o ≥ p75 | — | COR 1 |
| 100–299 o ≥ p75 | Tratar | < 70 | COR 1 |
| 300–999 | Reducción ≥ 50 % | < 70 | COR 1 |
| 300–999, intensificando | Es razonable intensificar | < 55 | COR 2a |
| ≥ 1000 | Reducción ≥ 50 % | < 55 | COR 1 |

**LDL ≥ 190 mg/dL (§4.2.4.3)**
- Descartar causas secundarias (COR 1).
- Estatina a **dosis máxima tolerada** (COR 1, B-R). PREVENT no aplica.
- Agregar ezetimiba, anti-PCSK9 o ácido bempedoico (COR 1) según la situación:

| Situación | Meta de LDL | Meta de no-HDL |
|---|---|---|
| Sin otros factores | < 100 | < 130 |
| Con HFHe, factores de riesgo o CAC | < 70 | < 100 |
| Con ASCVD clínica | < 55 | < 85 |

**Diabetes sin ASCVD (§4.2.5)**

| Situación | Indicación | Meta de LDL / no-HDL | Recomendación |
|---|---|---|---|
| 40–75 a | Intensidad moderada, reducción de 30–49 % | < 100 / < 130 | COR 1, A |
| 40–75 a con múltiples factores de riesgo | Alta intensidad, reducción ≥ 50 % | < 70 / < 100 | COR 2a |
| PREVENT ≥ 10 % | Puede agregarse ezetimiba o anti-PCSK9 | < 70 | COR 2b |
| > 75 a con esperanza de vida ≥ 2.5 a | Intensidad moderada tras discutirlo | — | COR 2b |
| 30–39 a | Usar PREVENT y el algoritmo de prevención primaria | — | — |

Los potenciadores propios de la diabetes están en la Tabla 17.

**ERC estadio ≥ 3 (§4.2.8.8)**

| Situación | Indicación | Recomendación |
|---|---|---|
| 40–75 a con LDL 70–189 | Estatina de intensidad moderada, o moderada + ezetimiba | COR 1, B-R |
| Con ASCVD | Alta intensidad ± ezetimiba o anti-PCSK9, reducción ≥ 50 %, LDL < 55, no-HDL < 85 | COR 1 |
| En hemodiálisis | Puede ser razonable **continuar** la estatina | COR 2b |

En diálisis, iniciar una estatina no mostró beneficio (4D, AURORA): la decisión es individual.

**VIH (§4.2.8.9):** de 40–75 años con TAR estable, estatina (COR 1).

**ASCVD clínica (§4.2.6, Figura 10)**
- **Muy alto riesgo** = ≥ 2 eventos mayores, o 1 evento mayor + múltiples condiciones de alto riesgo.
  - Eventos mayores: SCA en los últimos 12 meses, IAM previo, EVC isquémico, EAP sintomática.
  - Condiciones de alto riesgo: edad > 65, revascularización coronaria, tabaquismo actual, DM, insuficiencia cardiaca, HTA, LDL > 100 a pesar de estatina máxima + ezetimiba.

| Grupo | Indicación | Meta de LDL / no-HDL | Recomendación |
|---|---|---|---|
| No muy alto riesgo | Alta intensidad, reducción ≥ 50 % | < 70 / < 100 | COR 1, A |
| No muy alto riesgo | Agregar no estatina para llegar a la meta de < 70 | < 70 / < 100 | COR 2a |
| No muy alto riesgo | Es razonable buscar una meta más baja | < 55 / < 85 | COR 2a |
| Muy alto riesgo | Alta intensidad | < 55 / < 85 | COR 1, A |
| Muy alto riesgo | Agregar ezetimiba y/o anti-PCSK9 con estatina máxima | < 55 | COR 1, A |

- Discrepancia en el texto: en el cuerpo de §4.2.6 la recomendación 5 (muy alto riesgo) es COR 1, A, pero la Tabla 1 («What is new») la resume como COR 2a. **Manda el cuerpo de la recomendación.**
- Mensaje 9: «la mayoría» de los pacientes con ASCVD califica para la meta de < 55.

### 2.3 Metas de LDL y no-HDL
Mensaje 4: las metas regresan. El no-HDL siempre va 30 mg/dL por encima del LDL.

| Grupo | LDL | No-HDL | % de reducción |
|---|---|---|---|
| Limítrofe / intermedio con tratamiento; DM 40–75; LDL ≥ 190 sin otros factores; CAC 1–99 | < 100 | < 130 | 30–49 % |
| Alto ≥ 10 %; DM con múltiples factores; CAC 100–999; LDL ≥ 190 con HFHe, factores o CAC; ASCVD sin muy alto riesgo | < 70 | < 100 | ≥ 50 % |
| ASCVD de muy alto riesgo; CAC ≥ 1000; ERC ≥ 3 con ASCVD; LDL ≥ 190 con ASCVD | < 55 | < 85 | ≥ 50 % |

### 2.4 Cuándo agregar ezetimiba
- Alto riesgo ≥ 10 % con estatina máxima tolerada que no llega a LDL < 70 / no-HDL < 100: **es razonable agregar ezetimiba** (COR 2a).
- DM con PREVENT ≥ 10 %: ezetimiba o anti-PCSK9 para llegar a < 70 (COR 2b).
- ERC 40–75 a: estatina moderada + ezetimiba como opción inicial (COR 1).
- LDL ≥ 190 y ASCVD clínica: según las metas de la sección 2.2.
- Intolerancia a estatinas (DM): ezetimiba y/o ácido bempedoico o anti-PCSK9 (COR 1).
- **Ya no es obligatorio dar ezetimiba antes del anti-PCSK9.** Se elige según cuánto hay que bajar el LDL y la preferencia del paciente (§4.2.6, sinopsis).

### 2.5 Mayores de 75 años (§4.2.8, adultos mayores)
- Decidir según prioridades, funcionalidad, fragilidad, polifarmacia y esperanza de vida, no solo por la edad (COR 1, C-EO).
- Con esperanza de vida ≥ 2.5 años puede ser razonable **iniciar estatina de intensidad moderada** tras discutirlo (COR 2b, B-NR).
- Con CAC 0 o mínimo (1–10) puede evitarse el tratamiento (COR 2b).
- Con esperanza de vida < 1 año puede suspenderse (COR 2b, B-R).
- PREVENT solo llega hasta los 79 años: **de 76 a 79 años es calculable**, pero la conducta sigue estas recomendaciones específicas.

### 2.6 Qué pasa con la PCE
- Se **reemplaza**: el mensaje 2 dice usar PREVENT «instead of the older Pooled Cohort Equations».
- PREVENT da estimaciones entre 40 % y 50 % menores que la PCE (Tabla 11, punto 9). Por eso bajaron los cortes: 3/5/10 % en lugar de 5/7.5/20 % (Tabla 12).
- **Propuesta para la app:**
  - retirar la PCE como herramienta de decisión;
  - si se conserva, que sea solo como referencia histórica, con la leyenda «PCE 2013, reemplazada por PREVENT (ACC/AHA 2026)» y sin rotular categorías con ella.

### 2.7 Dosis por intensidad (Tabla 6)
**La guía 2026 no cambia las dosis aprobadas.**

| Intensidad | Reducción esperada | Atorvastatina | Rosuvastatina |
|---|---|---|---|
| Alta | ≥ 50 % | 40–80 mg | 20–40 mg |
| Moderada | 30–49 % | 10–20 mg | 5–10 mg |

- Ezetimiba 10 mg/día: la guía no indica otra dosis. **POR PRECISAR** solo la fila de la Tabla 5, que no transcribí.

---

## 3. Ajuste renal de las estatinas

**KDIGO 2013 Lipids** (Kidney Int Suppl 2013;3:259–305)
- Adultos de ≥ 50 años con TFG < 60 sin diálisis (G3a–G5): estatina o estatina/ezetimiba (rec. 1.2.1, 1A).
- De 18 a 49 años con ERC: estatina si hay cardiopatía coronaria, DM, EVC isquémico previo o riesgo coronario a 10 años > 10 % (2A).
- **Dosis para TFG < 60, G3a–G5 (Tabla 4):**

| Fármaco | Dosis máxima |
|---|---|
| Atorvastatina | **20 mg** |
| Rosuvastatina | **10 mg** |
| Simvastatina/ezetimiba | 20/10 mg |
| Fluvastatina | 80 mg |
| Pravastatina | 40 mg (POR PRECISAR) |
| Simvastatina | 40 mg (POR PRECISAR) |
| Pitavastatina | 2 mg (POR PRECISAR) |

  Las 3 marcadas POR PRECISAR solo las vi citadas en el comentario KDOQI, no en la tabla original.
- **Diálisis:** no iniciar estatina ni estatina/ezetimiba (2.3.1, 2A). Si ya la tomaba al iniciar diálisis, continuarla (2.3.2, 2C).
- **Diferencia con ACC/AHA 2026:**
  - En ERC G3–G4 **con ASCVD**, ACC/AHA 2026 recomienda alta intensidad (COR 1). Choca con el tope de KDIGO (atorvastatina 20 mg).
  - La guía 2026 (§4.2.8.8, texto de apoyo) prefiere atorvastatina por su baja depuración renal y sugiere rosuvastatina 10 mg con TFG < 30.
  - **Decisión del médico**, propuesta por defecto:
    - TFG 30–59: atorvastatina sin ajuste de dosis;
    - TFG < 30: atorvastatina 20 mg (tope de KDIGO) o rosuvastatina ≤ 10 mg;
    - diálisis: no iniciar.

**Ficha técnica de rosuvastatina**
- **SmPC de la UE/RU** (emc, secciones 4.2 y 4.3):
  - **contraindicada a cualquier dosis con DCr < 30 mL/min**;
  - **40 mg contraindicados con DCr < 60** (insuficiencia renal moderada), al igual que en asiáticos y con otros factores de miopatía;
  - con DCr < 60 se inicia con 5 mg.
- **Etiqueta de EUA (Crestor):** con DCr < 30 sin hemodiálisis, iniciar 5 mg y no pasar de 10 mg. Lo cito de memoria, sin reverificar en esta sesión: **POR PRECISAR**.
- **IPP de COFEPRIS en México:** **POR PRECISAR**. Hay que confirmar cuál de los dos criterios sigue (UE o EUA).

---

## 4. ESC/EAS 2025, actualización focalizada (Mach F et al., Eur Heart J 2025; DOI POR PRECISAR)
1. **Mantiene** las categorías de riesgo y las metas de 2019: LDL < 55 en muy alto riesgo, < 70 en alto, < 100 en moderado y < 116 en bajo. Las confirma «fuertemente».
2. **Cambia la escala:** SCORE2 (40–69 años) y SCORE2-OP (≥ 70 años) reemplazan a SCORE para personas sin ECV ni diabetes (I B). La imagen y el CAC pasan a ser modificadores de riesgo.
3. **Agrega:**
   - Lp(a) > 50 mg/dL (105 nmol/L) como factor de riesgo, medida una vez en la vida;
   - ácido bempedoico (I B en intolerancia a estatinas);
   - terapia combinada desde la hospitalización por SCA;
   - estatina en VIH de ≥ 40 años.
   - **POR PRECISAR:** cómo maneja SCORE2-Diabetes.

---

## 5. Marco mexicano
- **NOM-037-SSA2-2012**, *Para la prevención, tratamiento y control de las dislipidemias* (DOF 13/07/2012; dof.gob.mx, nota 5259329). **Está vigente y es más laxa que ACC/AHA 2026**: hay que citarla como marco legal, no como meta clínica.
  - Metas de LDL (Apéndice A):

| Riesgo | LDL | LDL opcional | No-HDL | No-HDL opcional |
|---|---|---|---|---|
| Bajo | < 160 | — | < 190 | — |
| Intermedio | < 130 | < 100 | < 160 | < 130 |
| Alto | < 100 | < 70 | < 130 | < 100 |

  - Estratificación (Apéndice B): bajo < 5 %, intermedio 10–20 %, alto > 20 % o ECV, DM o síndrome metabólico.
- **GPC vigente: GPC-IMSS-233-22, «Tratamiento de dislipidemias en el adulto»** (CENETEC/IMSS, 2022, actualización total). Sustituye a IMSS-233-09 y a su actualización de 2016, *Diagnóstico y tratamiento de dislipidemias (hipercolesterolemia) en el adulto*.
  - La versión de 2016 está en imss.gob.mx/sites/all/statics/guiasclinicas/233GER.pdf.
  - Su página oficial está en un dominio que, por regla del proyecto, no se enlaza: hay que citarla por nombre y clave.
  - **POR PRECISAR:** sus metas por categoría y su escala de riesgo. No pude leer el PDF oficial; los resúmenes secundarios no son una fuente válida.
  - Ya pasaron los 3–5 años de su ciclo de revisión, así que hay que vigilar si sale una actualización.

---

## 6. Propuesta de implementación (MG v1.6.1, para aprobación)
1. **Calculadora PREVENT-ASCVD a 10 años, modelo base:**
   - con los coeficientes de 1.3 y los rangos de 1.5;
   - se bloquea si hay ASCVD, LDL ≥ 190 o HFHe y envía a la ruta correspondiente.
2. **Clasificación 3/5/10 %**, con la conducta de la sección 2.2 y las metas de la sección 2.3, más las rutas DM, ERC, LDL ≥ 190, ASCVD (muy alto riesgo o no), > 75 años y CAC.
3. **Pruebas del autodiagnóstico:** los casos 1–4 de 1.6 (±0.1) y un caso fuera de rango (edad 29 → no calcula).
4. **PCE:** se retira o se rotula como histórica (sección 2.6).
5. **Ajuste renal:** según la sección 3, con la decisión del médico sobre ERC con ASCVD.
   - **Confirmado por el médico (5 dic 2026):** regla renal KDIGO 2013 como bloqueo ⛔ (rosuvastatina > 10 mg con TFG < 60; atorvastatina > 20 mg con TFG < 30); en diálisis no se inicia estatina. Implementado en MG v1.6.2.
6. **Citas en pantalla:**
   - ACC/AHA 2026 (Circulation 2026;153; DOI 10.1161/CIR.0000000000001423);
   - Khan 2024;
   - KDIGO 2013;
   - NOM-037-SSA2-2012;
   - GPC-IMSS-233-22.
