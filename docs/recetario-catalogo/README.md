# Catálogo del Recetario · Fase 0 (403 genéricos, pendiente de aprobación médica)

Catálogo de medicamentos genéricos (DCI / CNIS México) en 5 capítulos para consulta de **alertas clínicas y cumplimiento regulatorio** en `apps/receta/` (v1.2: clasificación regulatoria corregida conforme a la LGS).

**Reglas editoriales aplicadas:**
- **Cero dosis sugeridas ni nombres comerciales:** únicamente genérico, presentaciones habituales en México y tope máximo diario adulto para disparar alerta de sobredosificación. Siempre es posible capturar un medicamento libre en la receta (marcado «sin verificación de alertas»).
- **Regulación mexicana (Art. 226, 234, 245, 251 y 252 LGS · Acuerdo SSA de antibióticos · RIS art. 29–30). La columna `frac` es el GRUPO del art. 226:**
  - **Grupo I (Estupefacientes, art. 234 LGS):** `morfina`, `fentanilo`, `oxicodona`, `hidromorfona`, `metadona`, `tapentadol` (`POR PRECISAR` su fundamento), `codeina`, `metilfenidato` y `buprenorfina` -> **bloqueados en la app**; remiten al recetario especial COFEPRIS con código de barras.
  - **Grupo II (receta retenida por la farmacia, registrada en libros; art. 245 fr. III y art. 251 LGS):** benzodiacepinas (`clonazepam`, `diazepam`, `alprazolam`, `lorazepam`, `bromazepam`, `clobazam`, `midazolam`, `triazolam`), `tramadol` y `tramadol_paracetamol` (reforma DOF 15 ene 2026, vigente para venta desde 14 jul 2026) y `zolpidem` (`POR PRECISAR`: clasificación por acuerdo COFEPRIS; se deja en II por ser lo más estricto) -> **hoja aparte**, cantidad en número y letra, vigencia de 30 días, máximo 2 presentaciones, se surte una sola vez y **firma autógrafa** (sin estampar imagen).
  - **Grupo III (receta que se surte hasta 3 veces, sellada y registrada cada vez; se retiene al tercer surtido; art. 245 fr. IV y art. 252 LGS):** `fenobarbital` -> **hoja aparte**, cantidad en número y letra y **firma autógrafa**.
  - **Antibióticos (`Sí`):** retención obligatoria de receta y **firma autógrafa** (Decisión 1 del médico, 3 dic 2026). En presentaciones tópicas, oftálmicas, óticas y vaginales se marca `POR PRECISAR` el criterio de retención en mostrador según jurisdicción/farmacia.
  - **Recetas ordinarias (Fracción IV/V sin antibiótico):** permiten estampar la firma dibujada y guardada cifrada en el teléfono.

---

## Conteo exacto por capítulo

| Capítulo | Archivo | Genéricos | Contenido principal |
|---|---|---:|---|
| 01 | `01-dolor-infecciones.md` | 86 | Analgésicos, AINEs, opioides (I/II/III), relajantes musculares, antigotosos, antibióticos sistémicos, antivirales, antifúngicos y antiparasitarios |
| 02 | `02-cardio-metabolico-hema.md` | 85 | Antihipertensivos (IECA, ARA-II, BCC, BB, diuréticos, alfa-agonistas), antiarrítmicos, antianginosos, hipolipemiantes, antidiabéticos orales e insulinas, tiroides, anticoagulantes, antiagregantes y hematínicos |
| 03 | `03-gastro-respiratorio-alergia.md` | 75 | IBP, anti-H2, antiácidos, antieméticos, procinéticos, antiespasmódicos, antidiarreicos/VSO, laxantes, broncodilatadores, corticoides inhalados y sistémicos, mucolíticos/antitusígenos y antihistamínicos |
| 04 | `04-neuro-psiq-uro-gineco.md` | 80 | Anticonvulsivantes, antiparkinsonianos, antimigrañosos, antivertiginosos, antidepresivos, benzodiacepinas, antipsicóticos, litio, urología/HPB, anticonceptivos y gineco-obstetricia |
| 05 | `05-derma-oftalmo-orl-otros.md` | 77 | Dermatología tópica, oftalmología, ORL ótico/nasal, anestésicos locales, reumatología/inmunomoduladores, vitaminas, electrolitos, metabolismo óseo y antídotos |
| **Total** | **5 capítulos** | **403** | Incluye los 38 genéricos base presentes en MG, TyO y Anest |

---

## Discrepancias resueltas respecto a apps previas

1. **`tramadol` y `tramadol_paracetamol`:** Anest lo marcaba como Grupo II y MG/TyO como Grupo III. Queda unificado en **Grupo II** del art. 226: es psicotrópico del Art. 245 fr. III LGS (reforma DOF 15 ene 2026, vigente para venta desde 14 jul 2026) y el art. 251 pide receta con cédula que se surte una sola vez y se retiene. Corrige la errata de versiones anteriores que lo ponía como fracción III de surtido múltiple (esa corresponde al Grupo III del art. 226, p. ej. fenobarbital).
2. **`diazepam` y `clonazepam`:** Anest ponía `clonazepam` en III y `diazepam` en II; en el catálogo del Recetario todas las benzodiacepinas (`clonazepam`, `diazepam`, `alprazolam`, `lorazepam`, `bromazepam`, `clobazam`, `midazolam`, `triazolam`) quedan bajo control estricto de **Fracción II** (hoja aparte, firma autógrafa, 30 días, máx. 2 presentaciones) salvo que el médico decida distinguir Fracción III en consulta.
3. **`buprenorfina` y `metilfenidato`:** son estupefacientes del Art. 234 LGS -> **Grupo I** (bloqueados en la app; recetario especial COFEPRIS con código de barras).
4. **`fenobarbital`:** psicotrópico del Art. 245 fr. IV -> **Grupo III** del art. 226 (art. 252: receta que se surte hasta 3 veces, sellada y registrada).
5. **`zolpidem` y `tapentadol`:** no se localizó su fundamento en las listas consultadas; se dejan en el grupo más estricto (II e I) y quedan `POR PRECISAR`.

---

## Vocabulario controlado de clases de alergia

`—`, `betalactamico_penicilina`, `betalactamico_cefalosporina`, `betalactamico_carbapenem`, `betalactamico_monobactam`, `sulfonamida`, `aine`, `salicilato`, `pirazolona`, `opioide`, `macrolido`, `fluoroquinolona`, `tetraciclina`, `aminoglucosido`, `lincosamida`, `nitroimidazol`, `nitrofurano`, `glicopeptido`, `oxazolidinona`, `azol`, `anestesico_amida`, `anestesico_ester`, `ieca`, `araii`, `benzodiacepina`, `estatina`, `anticonvulsivante_aromatico`, `corticoide`, `yodo`, `paracetamol`, `heparina`, `tiazida`, `diuretico_asa`, `antimicotico_polieno`, `retinoides`, `colchicina`.

---

## Puntos `POR PRECISAR` para revisión rápida del médico

1. **Regulación de surtido / tope por presentación:**
   - `buprenorfina`: confirmar el tope SL (`1.6–2 mg/día`) según presentación; su grupo ya es I (Art. 234).
   - `zolpidem`: clasificación por acuerdo COFEPRIS. `tapentadol`: fundamento de su clasificación como estupefaciente.
   - Antibióticos locales (`mupirocina`, `acido_fusidico`, `tobramicina_oftalmica`, `ciprofloxacino_oftalmico`, `moxifloxacino_oftalmico`, `cloranfenicol_oftalmico`, `gentamicina_oftalmica`, `eritromicina_oftalmica`, `neomicina_polimixina_fluocinolona_otica`, `ciprofloxacino_otico`, `sulfacetamida_oftalmica`, `clindamicina_vaginal`): confirmar si en la app mantienen bandera `Antibiótico = Sí` con retención de receta o solo sistémicos.
   - `tinidazol`: confirmar si se marca retención bajo Acuerdo de antibióticos cuando se prescribe como antimicrobiano.
   - **Topes máximos diarios adultos:** `ketorolaco` parenteral (`90–120 mg/d`), `ketoprofeno` (`200–300 mg/d`), `tapentadol` (`600–700 mg/d`), `metocarbamol` (`4–6 g/d`), `bencilpenicilina_procainica` (`800,000–1,600,000 UI/d`), `nistatina`, `captopril` (`150–450 mg/d`), `sucralfato` (`4–8 g/d`), `magaldrato_dimeticona`, `senosidos`, `terbutalina` inhalada, `ipratropio_salbutamol`, `fenobarbital` (`300 mg/d`), `calcio_carbonato`.
   - `dapagliflozina`: confirmar umbral renal para indicación glucémica vs nefro/cardioprotección (`TFG < 45` vs `< 25`).
2. **Embarazo y lactancia (evidencia humana limitada):**
   - Embarazo: `metocarbamol`, `tizanidina`, `febuxostat`, `eplerenona`, `evolocumab`, `sitagliptina`, `linagliptina`, `vildagliptina`, `saxagliptina`, `itoprida`.
   - Lactancia: `clonixinato_lisina`, `ciclobenzaprina`, `tizanidina`, `febuxostat`, `nitazoxanida`, `felodipino`, `bisoprolol`, `bumetanida`, `eplerenona`, `isosorbida_dinitrato`, `isosorbida_mononitrato`, `evolocumab`, `saxagliptina`, `dulaglutida`, `insulina_degludec`, `dexlansoprazol`, `trimebutina`, `ciclesonida`, `benzonatato`, `betahistina`, `citicolina`, `sildenafil`, `tadalafil`, `dinoprostona`, `bencidamina`.
