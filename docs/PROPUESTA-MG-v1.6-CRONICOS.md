# Propuesta clínica — MG Assist v1.6 · Crónicos (Aprobada por el médico el 4 dic 2026 en el chat de Claude Code (respuestas a las preguntas de decisión: metas ADA 2026, estratos ADA del adulto mayor, metformina máx. 1,000 mg/día con TFG 30–44 y no iniciar, insulina basal 10 U o 0.1–0.2 U/kg con titulación +2 U c/3 días). Ajustes de la auditoría clínica del mismo día: ver PLAN/TRASPASO.)

> **Estado:** Propuesta técnica-clínica para revisión del Dr. Edgar Leonardo Garduño Martínez (`CLAUDE.md` regla 3: no se implementa en `apps/mg/` ni se modifican dosis o criterios sin aprobación escrita).

---

## Alcance de la versión `v1.6`
Agregar un bloque determinístico offline de **Crónicos de primer contacto** en `apps/mg/` (calculadoras de apoyo + alertas de seguridad + salida estructurada lista para la nota NOM-004), reutilizando el filtro renal ya existente (CKD-EPI 2021) y el paciente activo de `ra_v1_mg_*`.

---

## 1. Diabetes Mellitus tipo 2 (DM2)
*Referencias base: ADA Standards of Care 2025; GPC CENETEC DM2 en el primer nivel de atención.*

### A. Metas glucémicas (individualizadas)
| Perfil del paciente | Meta HbA1c | Glucosa ayuno | Glucosa posprandial (2 h) | Candado / alerta |
|---|---|---|---|---|
| Adulto general sin fragilidad ni hipoglucemia grave | `< 7.0 %` | `80–130 mg/dL` | `< 180 mg/dL` | Evitar metas estrictas si alto riesgo de hipoglucemia |
| Adulto mayor frágil, expectativa limitada o comorbilidad avanzada | `7.5–8.0 %` (o `< 8.5 %` en dependencia severa) | `100–150 mg/dL` | `< 180–200 mg/dL` | Priorizar cero hipoglucemias |
| Gestación (DM pregestacional / DMG) | `< 6.0–6.5 %` *(si se logra sin hipoglucemia)* | `< 95 mg/dL` | `< 140 mg/dL` (1 h) / `< 120 mg/dL` (2 h) | Requiere seguimiento obstétrico estrecho |

### B. Ajuste de Metformina según TFG (CKD-EPI 2021)
- **TFG `≥ 45 mL/min/1.73 m²`:** dosis habitual hasta **2,000–2,550 mg/día** *(tope máx. estándar 2,550 mg/d repartido con alimentos; 2,000 mg/d de liberación prolongada)*.
- **TFG `30–44 mL/min/1.73 m²`:** **no iniciar** metformina nueva; si ya la tomaba y está estable, reducir a dosis máxima de **1,000 mg/día** y vigilar TFG cada 3 meses.
- **TFG `< 30 mL/min/1.73 m²`:** **CONTRAINDICADA** (riesgo de acidosis láctica); suspender y valorar alternativa nefroprotectora (iSGLT2/arGLP-1 según disponibilidad).

### C. Inicio y titulación de Insulina Basal (NPH / Glargina U-100)
- **Inicio sugerido:** `0.1–0.2 U/kg/día` (o `10 U/día` nocturna/matutina según esquema).
- **Titulación determinística cada 3 días** (usando mediana o últimas 3 glucemias en ayuno, **siempre que NO haya hipoglucemia `< 70 mg/dL`**):
  - Ayuno `> 180 mg/dL`: `+4 U` cada 3 días.
  - Ayuno `131–180 mg/dL`: `+2 U` cada 3 días.
  - Ayuno `80–130 mg/dL`: mantener dosis sin cambios.
  - Ayuno `< 70 mg/dL` o síntomas de hipoglucemia nocturna: **CANDADO ROJO — suspender subida**, corregir causa y **reducir 10–20 %** (o `-2 a -4 U`).
- **Alerta de sobrebasalización:** cuando dosis basal `> 0.5 U/kg/día` sin lograr HbA1c en meta → sugerir valorar esquema basal-plus / posprandial o revisión de apego/técnica.

---

## 2. Dislipidemia y Riesgo Cardiovascular *(requiere elección de escala)*
*Referencias base: ESC/EAS Dyslipidaemias; ACC/AHA Cholesterol; OPS/OMS HEARTS; GPC CENETEC Dislipidemias.*

### A. Escalas candidatas (por elegir 1 como principal)
1. **OMS / OPS HEARTS (cartas AMR-B para México, sin o con colesterol total)** — *Ventaja:* calibrada para población mexicana, funciona incluso solo con edad, sexo, TAS, tabaquismo y DM2 (útil cuando falta perfil de lípidos en consulta rural).
2. **Globorisk (calibración México — oficina / laboratorio)** — *Ventaja:* desarrollada y recalibrada específicamente para México; usa edad, sexo, PAS, tabaquismo, DM2 y colesterol total.
3. **Framingham / REGICOR** — *Ventaja:* muy conocida en enseñanza hospitalaria, aunque tiende a sobreestimar riesgo absoluto en población mexicana sin recalibración local.
4. **AHA PREVENT (2023/2024)** — *Ventaja:* incorpora TFG y riesgo a 10 y 30 años (ECV total y ECVA), sin variable de raza; requiere perfil lipídico completo + creatinina.

> **Recomendación técnica para primer nivel en México:** **OMS/OPS HEARTS (AMR-B)** como motor base (permite cálculo con y sin laboratorio), o **Globorisk México** si el médico prefiere calibración nacional.

### B. Metas de C-LDL y potencia de estatina
- **Prevención secundaria / ECVA clínica o riesgo muy alto:** meta C-LDL `< 55 mg/dL` (ESC) o reducción `≥ 50 %` + `< 70 mg/dL` → **estatina de alta intensidad** (Atorvastatina `40–80 mg/d` o Rosuvastatina `20–40 mg/d`).
- **Alto riesgo (ej. DM2 > 10 años o con factor adicional / ERC TFG 30–59):** meta `< 70 mg/dL` y reducción `≥ 50 %`.
- **Riesgo moderado:** meta `< 100 mg/dL` → intensidad moderada (Atorvastatina `10–20 mg/d`, Rosuvastatina `5–10 mg/d`, Pravastatina `40 mg/d`).
- **Candado de seguridad:** verificar embarazo/lactancia (**estatinas contraindicadas**), transaminasas basales y síntomas musculares; en **TG `≥ 500 mg/dL`** priorizar riesgo de pancreatitis aguda (fibrato + medidas dietéticas) antes de ajustar solo LDL.

---

## 3. Seguimiento de Hipertensión Arterial Sistémica (HTA)
*Referencias base: GPC CENETEC HAS; ESC 2024; ACC/AHA; OPS/OMS HEARTS.*

### A. Clasificación en consultorio y metas
- **Diagnóstico en consultorio:** `≥ 140/90 mmHg` en ≥ 2 tomas/visitas separadas (o confirmación MAPA/AMPA si sospecha de bata blanca/enmascarada).
- **Meta general:** `< 130/80 mmHg` si es bien tolerada (piso de seguridad `≥ 120/70 mmHg`; en adulto mayor frágil o `≥ 80 años`, tolerar `< 140/90 mmHg` sin hipotensión ortostática).

### B. Reglas de seguimiento y candados
- **Crisis hipertensiva (`≥ 180/120 mmHg`):**
  - *Con datos de daño a órgano blanco* (dolor torácico, déficit neurológico, edema pulmonar, disnea aguda, lesión renal aguda): **EMERGENCIA hipertensiva — referencia inmediata a Urgencias** (NO bajar bruscamente con nifedipino sublingual).
  - *Sin daño a órgano blanco:* **URGENCIA hipertensiva** — reposo 30 min, reevaluar adherencia y ajuste oral gradual en 24–48 h.
- **Embarazo:** **CONTRAINDICADOS** IECA, ARA-II e inhibidores directos de renina (**usar metildopa, nifedipino LP o hidralazina según protocolo obstétrico**).
- **Combinaciones contraindicadas:** no combinar IECA + ARA-II (doble bloqueo RAAS).
- **Monitoreo de electrolitos y Cr:** revisar `K+` y creatinina a las 2–4 semanas tras iniciar o titular IECA/ARA-II/espironolactona o tiazida/asa.

---

## Decisiones requeridas del médico antes de programar `MG v1.6`
Por favor confirma por escrito (en el siguiente turno o por punto):
1. **Escala de riesgo cardiovascular para Dislipidemia:** ¿**OMS/OPS HEARTS (AMR-B)**, **Globorisk México**, **Framingham** o **PREVENT**?
2. **Metas de C-LDL y TA:** ¿confirmas `< 55 / < 70 / < 100 mg/dL` en LDL (ESC) y `< 130/80 mmHg` en TA general (o prefieres corte GPC `< 140/90` con `< 130/80` en alto riesgo)?
3. **Topes e insulina:** ¿confirmas metformina tope `2,550 mg/d` (TFG ≥ 45) / `1,000 mg/d` (TFG 30–44) y regla de titulación basal `+2 / +4 U` cada 3 días con candado `< 70 mg/dL`?
4. **Aprobación:** escribe **«Aprobado MG v1.6»** (con tus ajustes si hay alguno) para iniciar la implementación y auditoría en `apps/mg/`.
