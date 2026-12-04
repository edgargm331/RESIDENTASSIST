# Catálogo del Recetario · Fase 0 (402 genéricos, pendiente de aprobación médica)

Catálogo de medicamentos genéricos (DCI / CNIS México) en 5 capítulos para consulta de **alertas clínicas y cumplimiento regulatorio** en `apps/receta/` (v1.0).

**Reglas editoriales aplicadas:**
- **Cero dosis sugeridas ni nombres comerciales:** únicamente genérico, presentaciones habituales en México y tope máximo diario adulto para disparar alerta de sobredosificación. Siempre es posible capturar un medicamento libre en la receta (marcado «sin verificación de alertas»).
- **Regulación mexicana (Art. 226 y 245 LGS · Acuerdo SSA de antibióticos · RIS art. 29–30):**
  - **Fracción I (Estupefacientes):** `morfina`, `fentanilo`, `oxicodona`, `hidromorfona`, `metadona`, `tapentadol`, `codeina` -> **bloqueados en la app**; remiten al Recetario Especial COFEPRIS con código de barras.
  - **Fracción II (Controlados / psicotrópicos retenidos):** benzodiacepinas (`clonazepam`, `diazepam`, `alprazolam`, `lorazepam`, `bromazepam`, `clobazam`, `midazolam`, `triazolam`), `zolpidem`, `fenobarbital`, `metilfenidato` y `buprenorfina` -> **hoja aparte**, cantidad en número y letra, vigencia de 30 días, máximo 2 presentaciones y **firma autógrafa** (sin estampar imagen).
  - **Fracción III (Psicotrópicos en receta simple sellada):** `tramadol` y `tramadol_paracetamol` (Art. 245 fr. III LGS / disposición COFEPRIS del 14 jul 2026) -> **hoja aparte**, cantidad en número y letra y **firma autógrafa**.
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
| 05 | `05-derma-oftalmo-orl-otros.md` | 76 | Dermatología tópica, oftalmología, ORL ótico/nasal, anestésicos locales, reumatología/inmunomoduladores, vitaminas, electrolitos, metabolismo óseo y antídotos |
| **Total** | **5 capítulos** | **402** | Incluye los 38 genéricos base presentes en MG, TyO y Anest |

---

## Discrepancias resueltas respecto a apps previas

1. **`tramadol` y `tramadol_paracetamol`:** Anest lo marcaba como Grupo II y MG/TyO como Grupo III. Queda unificado en **Fracción III** conforme al Art. 245 fr. III LGS (COFEPRIS 14 jul 2026: receta simple sellada y registrada; en la app va en hoja aparte con cantidad en letra y firma autógrafa).
2. **`diazepam` y `clonazepam`:** Anest ponía `clonazepam` en III y `diazepam` en II; en el catálogo del Recetario todas las benzodiacepinas (`clonazepam`, `diazepam`, `alprazolam`, `lorazepam`, `bromazepam`, `clobazam`, `midazolam`, `triazolam`) quedan bajo control estricto de **Fracción II** (hoja aparte, firma autógrafa, 30 días, máx. 2 presentaciones) salvo que el médico decida distinguir Fracción III en consulta.
3. **`buprenorfina`:** Queda en **Fracción II** (parche/SL ambulatorio habitual en recetario de controlados), marcado `POR PRECISAR` si la presentación parenteral hospitalaria requiere Fracción I (estupefaciente).

---

## Vocabulario controlado de clases de alergia

`—`, `betalactamico_penicilina`, `betalactamico_cefalosporina`, `betalactamico_carbapenem`, `betalactamico_monobactam`, `sulfonamida`, `aine`, `salicilato`, `pirazolona`, `opioide`, `macrolido`, `fluoroquinolona`, `tetraciclina`, `aminoglucosido`, `lincosamida`, `nitroimidazol`, `nitrofurano`, `glicopeptido`, `oxazolidinona`, `azol`, `anestesico_amida`, `anestesico_ester`, `ieca`, `araii`, `benzodiacepina`, `estatina`, `anticonvulsivante_aromatico`, `corticoide`, `yodo`, `paracetamol`, `heparina`, `tiazida`, `diuretico_asa`, `antimicotico_polieno`, `retinoides`, `colchicina`.

---

## Puntos `POR PRECISAR` para revisión rápida del médico

1. **Regulación de surtido / tope por presentación:**
   - `buprenorfina`: confirmar Fracción `II` vs `I` según presentación parenteral/transdérmica y tope SL (`1.6–2 mg/día`).
   - Antibióticos locales (`mupirocina`, `acido_fusidico`, `tobramicina_oftalmica`, `ciprofloxacino_oftalmico`, `moxifloxacino_oftalmico`, `cloranfenicol_oftalmico`, `gentamicina_oftalmica`, `eritromicina_oftalmica`, `neomicina_polimixina_fluocinolona_otica`, `ciprofloxacino_otico`, `sulfacetamida_oftalmica`, `clindamicina_vaginal`): confirmar si en la app mantienen bandera `Antibiótico = Sí` con retención de receta o solo sistémicos.
   - `tinidazol`: confirmar si se marca retención bajo Acuerdo de antibióticos cuando se prescribe como antimicrobiano.
   - **Topes máximos diarios adultos:** `ketorolaco` parenteral (`90–120 mg/d`), `ketoprofeno` (`200–300 mg/d`), `tapentadol` (`600–700 mg/d`), `metocarbamol` (`4–6 g/d`), `bencilpenicilina_procainica` (`800,000–1,600,000 UI/d`), `nistatina`, `captopril` (`150–450 mg/d`), `sucralfato` (`4–8 g/d`), `magaldrato_dimeticona`, `senosidos`, `terbutalina` inhalada, `ipratropio_salbutamol`, `fenobarbital` (`300 mg/d`), `calcio_carbonato`.
   - `dapagliflozina`: confirmar umbral renal para indicación glucémica vs nefro/cardioprotección (`TFG < 45` vs `< 25`).
2. **Embarazo y lactancia (evidencia humana limitada):**
   - Embarazo: `metocarbamol`, `tizanidina`, `febuxostat`, `eplerenona`, `evolocumab`, `sitagliptina`, `linagliptina`, `vildagliptina`, `saxagliptina`, `itoprida`.
   - Lactancia: `clonixinato_lisina`, `ciclobenzaprina`, `tizanidina`, `febuxostat`, `nitazoxanida`, `felodipino`, `bisoprolol`, `bumetanida`, `eplerenona`, `isosorbida_dinitrato`, `isosorbida_mononitrato`, `evolocumab`, `saxagliptina`, `dulaglutida`, `insulina_degludec`, `dexlansoprazol`, `trimebutina`, `ciclesonida`, `benzonatato`, `betahistina`, `citicolina`, `sildenafil`, `tadalafil`, `dinoprostona`, `bencidamina`.
