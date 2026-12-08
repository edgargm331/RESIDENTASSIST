"""Parche ENARM Assist v1.10 -> v1.11: completa banco en borrador de 240 a 280 reactivos (+40, 14 casos, 94 casos totales, F/M/D 84/140/56)."""
import json
from pathlib import Path
from _rx_pv import rd, wr, rep, eol, ROOT

APP = Path(ROOT) / "apps" / "enarm"
DATA = APP / "data"

NUEVOS_CASOS = {
    "mi-alto-rendimiento.json": [
        {
            "id": "enarm_mi_c022",
            "troncal": "mi",
            "subtema": "Psiquiatría / MI · Episodio depresivo mayor y riesgo suicida",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "APA Practice Guideline for Major Depressive Disorder · GPC SS/IMSS trastorno depresivo (clave y año POR PRECISAR)",
            "nom_ref": "NOM-025-SSA2-2014",
            "enlace_assist": "/apps/psiq/",
            "etiquetas": ["urgencias", "gpc_nom", "salud_publica"],
            "vineta": "Mujer de 29 años que consulta en primer nivel por tristeza persistente casi todo el día, anhedonia, insomnio de despertar precoz, hiporexia con pérdida de 4 kg, fatiga y dificultad para concentrarse durante las últimas 5 semanas, lo que afecta su desempeño laboral. TSH y biometría hemática normales; niega episodios previos de manía o hipomanía.",
            "reactivos": [
                {
                    "id": "enarm_mi_c022_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Cuántos síntomas y duración mínima exige el DSM-5-TR para integrar un episodio depresivo mayor?",
                    "opciones": [
                        "Al menos 5 síntomas durante ≥ 2 semanas (incluyendo obligatoriamente ánimo deprimido O anhedonia) con deterioro funcional significativo",
                        "Solo 2 síntomas durante 4 días después de un duelo reciente",
                        "Cualquier síntoma somático durante 6 meses aunque no afecte el funcionamiento ni haya tristeza/anhedonia",
                        "Presencia obligatoria de alucinaciones auditivas congruentes con el ánimo"
                    ],
                    "correcta": 0,
                    "explicacion": "El episodio depresivo mayor requiere ≥ 5 de los 9 criterios SIGECAPS durante al menos 2 semanas continuas, siendo obligatorio al menos uno entre estado de ánimo deprimido o pérdida de interés/placer (anhedonia), excluyendo episodio maníaco previo y causa orgánica/sustancias.",
                    "descarte_distractores": [
                        "Un cuadro breve de 4 días con 2 síntomas no cumple duración ni umbral mínimo.",
                        "Se exige deterioro clínico-funcional significativo y al menos ánimo deprimido o anhedonia.",
                        "Las características psicóticas pueden acompañar formas graves, pero no son requisito diagnóstico."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c022_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Durante la entrevista clínica en todo paciente con sospecha de depresión, ¿qué evaluación es prioritaria y nunca debe omitirse ni inferirse como negativa (NOM-025 / candado Psiq Assist)?",
                    "opciones": [
                        "Aplicar únicamente electrocardiograma basal antes de hablar de emociones",
                        "Evaluación directa y explícita del riesgo suicida (ideación, plan estructurado, intención, letalidad, acceso a medios y factores protectores)",
                        "Evitar preguntar sobre autolesiones para no «inducir ideas» en la consulta",
                        "Indicar resonancia magnética cerebral previa al tamizaje afectivo"
                    ],
                    "correcta": 1,
                    "explicacion": "La valoración estructurada del riesgo suicida (NOM-025-SSA2-2014 y escalas SAD PERSONS / C-SSRS) es obligatoria en todo paciente con síntomas depresivos: preguntar directamente por ideación/plan NO induce suicidio y define urgencia, plan de seguridad y criterio de internamiento.",
                    "descarte_distractores": [
                        "El ECG es útil antes de ciertos fármacos (p. ej., tricíclicos/citalopram en riesgo), pero jamás sustituye la entrevista de seguridad/suicidio.",
                        "Está demostrado que indagar abiertamente sobre suicidio no induce ideas suicidas sino que permite salvar vidas.",
                        "La RM no es tamizaje psiquiátrico inicial sin déficit neurológico focal."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c022_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Descartado riesgo suicida inminente y trastorno bipolar, ¿qué manejo farmacológico de PRIMERA LÍNEA se recomienda junto con psicoterapia (TCC) en episodio depresivo mayor moderado?",
                    "opciones": [
                        "Monoterapia crónica con alprazolam durante 6 meses",
                        "Antidepresivo tricíclico (amitriptilina) en dosis plena como fármaco más seguro en primer contacto",
                        "Inhibidor selectivo de la recaptura de serotonina (ISRS: sertralina, fluoxetina o escitalopram), explicando latencia de 2–4 semanas y riesgo inicial de inquietud",
                        "Haloperidol oral en dosis bajas"
                    ],
                    "correcta": 2,
                    "explicacion": "Los ISRS (sertralina, fluoxetina, escitalopram) son la primera línea farmacológica por su perfil favorable de eficacia, tolerabilidad y seguridad en sobredosis respecto a tricíclicos. Se vigila adherencia e ideación en las primeras semanas.",
                    "descarte_distractores": [
                        "Las benzodiacepinas no tratan la depresión de fondo y conllevan riesgo de dependencia y desinhibición.",
                        "Los tricíclicos tienen alta cardiotoxicidad letal en sobredosis y efectos anticolinérgicos marcados.",
                        "Los antipsicóticos típicos no son monoterapia de primera línea en depresión unipolar sin psicosis."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c023",
            "troncal": "mi",
            "subtema": "Geriatría · Delirium en el adulto mayor y candado de Parkinson",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "NICE Delirium Guideline (CG103, act. 2023) · AGS Beers Criteria (2023) · DECISIONES-MEDICO fila 71",
            "nom_ref": "",
            "enlace_assist": "/apps/geri/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Hombre de 79 años con antecedente de enfermedad de Parkinson en manejo con levodopa/carbidopa, hospitalizado hace 48 horas por infección de vías urinarias. Su familia refiere que desde esta tarde presenta confusión de inicio agudo, fluctuación del estado de alerta, incapacidad para mantener la atención durante la conversación y alucinaciones visuales nocturnas con agitación moderada.",
            "reactivos": [
                {
                    "id": "enarm_mi_c023_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el inicio agudo, curso fluctuante, inatención y alteración de la conciencia/pensamiento desorganizado desencadenados por infección aguda, ¿qué síndrome geriátrico integra (CAM / 4AT)?",
                    "opciones": [
                        "Progresión acelerada irreversible de demencia tipo Alzheimer pura",
                        "Esquizofrenia de inicio tardío sin causa orgánica",
                        "Trastorno depresivo mayor melancólico sin deterioro cognitivo",
                        "Delirium (síndrome confusional agudo), manifestación frecuentemente mixta o hiperactiva secundaria a infección/fármacos"
                    ],
                    "correcta": 3,
                    "explicacion": "La herramienta CAM diagnostica delirium cuando existe (1) inicio agudo y curso fluctuante + (2) inatención + (3) pensamiento desorganizado O (4) nivel de conciencia alterado. Es potencialmente reversible tratando precipitantes (infección, retención urinaria, hipoxia, electrolitos, polifarmacia).",
                    "descarte_distractores": [
                        "La demencia cursa de manera insidiosa y crónica durante meses o años con atención relativamente preservada en etapas iniciales.",
                        "El debut agudo con alucinaciones visuales en un anciano enfermo hospitalizado es delirium hasta demostrar lo contrario.",
                        "La depresión carece de inicio agudo en horas con inatención fluctuante marcada."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c023_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Como pilar inicial del manejo del delirium (antes de indicar cualquier psicofármaco sedante), ¿qué intervención es de PRIMERA ELECCIÓN?",
                    "opciones": [
                        "Identificar y tratar precipitantes reversibles (infección urinaria, hidratación, dolor, electrolitos, suspender anticolinérgicos) + medidas no farmacológicas (reorientación, lentes/audífonos, iluminación, acompañante)",
                        "Sujeción mecánica inmediata las 24 horas con sonda vesical a permanencia",
                        "Diazepam intravenoso programado cada 8 horas",
                        "Suspender bruscamente su levodopa/carbidopa hospitalaria"
                    ],
                    "correcta": 0,
                    "explicacion": "Las medidas no farmacológicas multicomponente y la resolución de factores desencadenantes (infección, fármacos con alta carga anticolinérgica Beers, dolor, hipoxia, estreñimiento) son la primera línea y el tratamiento definitivo; la sujeción y las sondas innecesarias empeoran el delirium.",
                    "descarte_distractores": [
                        "La sujeción física e inmovilización prolongan el delirium y aumentan riesgo de caídas, úlceras y tromboembolia.",
                        "Las benzodiacepinas (salvo abstinencia alcohólica o por BZD) precipitan y agravan el delirium en el adulto mayor.",
                        "Suspender bruscamente levodopa desencadena síndrome neuroléptico-like/acinesia rígida aguda."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c023_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Si persistiera agitación intensa con peligro físico pese a medidas no farmacológicas en este paciente con enfermedad de Parkinson (o en demencia por cuerpos de Lewy), ¿qué conducta farmacológica es correcta y qué está CONTRAINDICADO (Beers 2023 / Geri Assist)?",
                    "opciones": [
                        "Indicar haloperidol IM 5 mg c/6 h como fármaco de elección por su mínima afinidad extrapiramidal en Parkinson y cuerpos de Lewy",
                        "Evitar haloperidol y antipsicóticos típicos por bloqueo dopaminérgico D2 grave que desencadena rigidez extrema/parkinsonismo grave; de requerirse rescate excepcional, quetiapina en dosis baja es preferida (vigilando riesgo QTc/cerebrovascular)",
                        "Administrar metoclopramida IV para controlar la agitación motora por ser inocua en ganglios basales",
                        "Indicar difenhidramina IV como sedante anticolinérgico seguro en adultos mayores con delirium"
                    ],
                    "correcta": 1,
                    "explicacion": "En enfermedad de Parkinson y demencia por cuerpos de Lewy existe hipersensibilidad grave al bloqueo dopaminérgico D2: los criterios de Beers 2023 y el algoritmo geriátrico indican evitar haloperidol y antipsicóticos típicos (riesgo de rigidez extrema y acinesia). Solo si fallan las medidas no farmacológicas y existe peligro físico inminente se considera rescate mínimo con quetiapina en dosis baja, vigilando riesgo QTc y cerebrovascular.",
                    "descarte_distractores": [
                        "El haloperidol y los antipsicóticos típicos tienen potente bloqueo D2 y precipitan rigidez extrema y parkinsonismo grave en Parkinson y demencia por cuerpos de Lewy.",
                        "La metoclopramida cruza la barrera hematoencefálica, bloquea receptores D2 centrales y empeora drásticamente el parkinsonismo.",
                        "La difenhidramina tiene carga anticolinérgica elevada (criterios de Beers 2023) y empeora el delirium."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c024",
            "troncal": "mi",
            "subtema": "Infectología · VIH y neumonía por Pneumocystis jirovecii",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "NIH/HIVMA/IDSA Opportunistic Infections Guidelines (2024) · GPC SSA/IMSS VIH/SIDA (clave y año POR PRECISAR)",
            "nom_ref": "NOM-010-SSA2-2023",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias", "gpc_nom", "salud_publica"],
            "vineta": "Hombre de 34 años con diagnóstico reciente de VIH sin tratamiento antirretroviral y recuento de linfocitos T CD4+ de 68 células/mm³. Consulta por disnea progresiva de 3 semanas de evolución, tos seca no productiva y febrícula. Exploración: FR 28 rpm, SpO2 84 % aire ambiente que cae a 78 % con deambulación, auscultación casi limpia; LDH sérica de 640 U/L. Radiografía de tórax con infiltrados intersticiales reticulares bilaterales simétricos «en alas de mariposa».",
            "reactivos": [
                {
                    "id": "enarm_mi_c024_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con CD4 < 200 células/mm³, disnea subaguda, tos seca, desaturación con el esfuerzo, LDH muy elevada e infiltrado intersticial bilateral, ¿cuál es el diagnóstico etiológico más probable?",
                    "opciones": [
                        "Neumonía neumocócica lobar aguda clásica únicamente",
                        "Aspergiloma pulmonar simple sin inmunocompromiso",
                        "Neumonía por Pneumocystis jirovecii (PCP)",
                        "Bronquiolitis obliterante por reflujo"
                    ],
                    "correcta": 2,
                    "explicacion": "Pneumocystis jirovecii es una infección oportunista clásica con CD4 < 200 células/mm³ que produce neumonía intersticial subaguda (disnea progresiva, tos seca, hipoxemia desproporcionada al examen pulmonar, LDH elevada e infiltrados perihiliares bilaterales en vidrio despulido en TC).",
                    "descarte_distractores": [
                        "El neumococo suele dar inicio agudo con tos purulenta, fiebre alta, dolor pleurítico y consolidación lobar focal.",
                        "El aspergiloma aparece dentro de cavernas pulmonares previas con imagen en media luna móvil.",
                        "La bronquiolitis por reflujo no explica cuadro oportunista típico con CD4 68 y LDH 640."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c024_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Gasometría arterial aire ambiente: PaO2 56 mmHg (gradiente alvéolo-arterial de 46 mmHg). Además de trimetoprima-sulfametoxazol (TMP-SMX) a dosis terapéutica alta por 21 días, ¿qué fármaco coadyuvante reduce significativamente insuficiencia respiratoria y mortalidad?",
                    "opciones": [
                        "Azitromicina intravenosa en dosis única",
                        "Fluconazol oral 200 mg cada 24 h",
                        "Anfotericina B desoxicolato porque es un hongo atípico",
                        "Corticosteroide sistémico temprano (prednisona 40 mg c/12 h × 5 d, luego descenso hasta día 21), indicado siempre que PaO2 < 70 mmHg o gradiente A-a ≥ 35 mmHg"
                    ],
                    "correcta": 3,
                    "explicacion": "TMP-SMX (15–20 mg/kg/día del componente TMP en 3–4 dosis × 21 días) es el fármaco de elección independientemente de la gravedad. Cuando existe hipoxemia moderada-grave (PaO2 < 70 mmHg o gradiente A-a ≥ 35 mmHg), agregar prednisona dentro de las primeras 72 h frena el daño inflamatorio alveolar tras la lisis del microorganismo y disminuye mortalidad e intubación.",
                    "descarte_distractores": [
                        "La azitromicina no trata Pneumocystis jirovecii.",
                        "Aunque P. jirovecii se clasifica taxonómicamente como hongo atípico, carece de ergosterol en membrana y NO responde a azoles ni anfotericina B.",
                        "Anfotericina B no tiene actividad frente a P. jirovecii."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c024_r3",
                    "enfoque": "prevencion",
                    "pregunta": "¿En qué umbral de linfocitos T CD4+ se indica profilaxis primaria contra neumonía por Pneumocystis jirovecii con TMP-SMX?",
                    "opciones": [
                        "CD4 < 200 células/mm³ (o < 14 %, o antecedente de candidiasis orofaríngea / infección definitoria de SIDA)",
                        "CD4 < 500 células/mm³ en todos los pacientes con VIH",
                        "Solo cuando los CD4 caen por debajo de 50 células/mm³ (ese es el umbral para complejo MAC si no inicia TAR)",
                        "Nunca se indica profilaxis primaria antes de presentar un primer episodio"
                    ],
                    "correcta": 0,
                    "explicacion": "La profilaxis primaria frente a PCP con TMP-SMX (1 tableta doble 160/800 mg diaria o 3 veces/semana) inicia con CD4 < 200 células/mm³ (< 14 % o candidiasis oral) y se mantiene hasta lograr CD4 > 200/mm³ sostenidos por ≥ 3 meses con terapia antirretroviral.",
                    "descarte_distractores": [
                        "Entre 200 y 500 CD4 el riesgo de PCP es muy bajo y no requiere profilaxis primaria.",
                        "El umbral < 50 células/mm³ corresponde históricamente a profilaxis frente a Mycobacterium avium complex (MAC) si no se suprime carga viral con TAR.",
                        "Esperar el primer episodio expone al paciente a falla respiratoria potencialmente mortal evitable."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_mi_c025",
            "troncal": "mi",
            "subtema": "Reumatología · Arteritis de células gigantes (temporal)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "EULAR Recommendations for Large Vessel Vasculitis (2018/2023) · ACR Giant Cell Arteritis Guideline (2021) · DECISIONES-MEDICO fila 35",
            "nom_ref": "",
            "enlace_assist": "/apps/mi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Mujer de 72 años con dolor progresivo de cintura escapular y pélvica matutino de 2 meses. Consulta ahora por cefalea hemicraneal temporal derecha nueva de 10 días de evolución, dolor en músculos masticatorios al comer carne (claudicación mandibular) y dos episodios breves de pérdida visual monocular indolora transitoria (amaurosis fugaz) hoy. A la exploración: arteria temporal derecha engrosada, tortuosa y dolorosa; VSG 98 mm/h.",
            "reactivos": [
                {
                    "id": "enarm_mi_c025_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "En una paciente mayor de 50 años con polimialgia reumática, cefalea temporal nueva, claudicación mandibular, amaurosis fugaz y VSG muy elevada, ¿qué entidad sospecha?",
                    "opciones": [
                        "Migraña con aura típica de debut tardío sin riesgo isquémico",
                        "Arteritis de células gigantes (arteritis de la temporal)",
                        "Neuralgia esencial del trigémino",
                        "Sinusitis frontal crónica no complicada"
                    ],
                    "correcta": 1,
                    "explicacion": "La arteritis de células gigantes es una vasculitis granulomatosa de grandes vasos casi exclusiva de > 50 años (asociada en ~40–50 % a polimialgia reumática). La claudicación mandibular es muy específica y la amaurosis fugaz anuncia riesgo inminente de neuritis óptica isquémica anterior y ceguera irreversible.",
                    "descarte_distractores": [
                        "Una cefalea nueva en > 50 años con VSG de 98, claudicación mandibular y pérdida visual exige descartar vasculitis antes que atribuirla a migraña.",
                        "La neuralgia trigeminal produce paroxismos lancinantes breves sin signos inflamatorios sistémicos ni amaurosis.",
                        "La sinusitis no explica claudicación mandibular, arteria temporal dolorosa ni VSG ~100 mm/h."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_mi_c025_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es la conducta inmediata PRIORITARIA para prevenir ceguera permanente (DECISIONES-MEDICO fila 35)?",
                    "opciones": [
                        "Esperar el resultado de la biopsia de arteria temporal (7–14 días) antes de iniciar esteroide para no alterar la histología",
                        "Administrar sumatriptán oral y citar con neurología en 1 mes",
                        "Iniciar DE INMEDIATO corticosteroide en dosis alta: prednisona 1 mg/kg/día (máx. 60 mg/día) —o pulsos de metilprednisolona IV si hay pérdida visual aguda/amaurosis fugaz— y programar la biopsia/ultrasonido después sin retrasar el tratamiento",
                        "Indicar únicamente ácido acetilsalicílico 100 mg sin esteroides"
                    ],
                    "correcta": 2,
                    "explicacion": "Regla de oro clínica (fila 35; EULAR/ACR): NUNCA se espera la biopsia para iniciar el esteroide por el altísimo riesgo de ceguera bilateral irreversible. Se indica prednisona oral 1 mg/kg/día con tope de 60 mg/día (y ante síntomas visuales agudos como amaurosis fugaz o pérdida visual, pulsos iniciales de metilprednisolona IV por 3 días antes de bajar a prednisona máx. 60 mg/día); los cambios histológicos persisten positivos ≥ 1–2 semanas tras iniciar corticoides.",
                    "descarte_distractores": [
                        "Demorar el esteroide hasta obtener biopsia conlleva riesgo altísimo de neuropatía óptica isquémica irreversible en días u horas.",
                        "Los triptanes son vasoconstrictores contraindicados en riesgo isquémico vascular y sin acción antiinflamatoria.",
                        "El AAS solo no detiene la arteritis granulomatosa ni previene la oclusión de arterias ciliares posteriores."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_mi_c025_r3",
                    "enfoque": "estandar_oro",
                    "pregunta": "Una vez iniciado el tratamiento con corticosteroides de inmediato, ¿qué estudio ofrece la confirmación diagnóstica definitiva (estándar de oro) o evaluación vascular temprana recomendada?",
                    "opciones": [
                        "Tomografía simple de cráneo sin medio de contraste",
                        "Electroencefalograma de superficie",
                        "Determinación aislada de factor reumatoide",
                        "Biopsia de arteria temporal unilateral de longitud suficiente (≥ 1–2 cm, evaluando panarteritis granulomatosa con células gigantes) y/o ecografía Doppler temporal con «signo del halo»"
                    ],
                    "correcta": 3,
                    "explicacion": "La biopsia de segmento adecuado (≥ 1–2 cm por lesión parcheada / «skip lesions») muestra infiltrado linfocitario transmural y células gigantes multinucleadas (mantiene positividad ~1–2 semanas tras iniciar esteroides); la ecografía Doppler de alta resolución es también herramienta temprana validada (signo del halo hipoecoico por edema de pared).",
                    "descarte_distractores": [
                        "La TC simple no evalúa inflamación de pared de arteria temporal ni sustituye biopsia/Doppler.",
                        "El EEG no tiene relación con vasculitis de grandes vasos.",
                        "El factor reumatoide es típicamente negativo en arteritis de células gigantes."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "pedi-alto-rendimiento.json": [
        {
            "id": "enarm_pedi_c018",
            "troncal": "pedi",
            "subtema": "Infectología · Tos ferina (Bordetella pertussis)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "CDC Pertussis Guidelines · GPC IMSS/SS Prevención, diagnóstico y tratamiento de tos ferina (clave y año POR PRECISAR)",
            "nom_ref": "NOM-017-SSA2-2012",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom", "salud_publica"],
            "vineta": "Lactante de 2 meses de vida (4.8 kg) que aún no inicia su esquema hexavalente de vacunación, madre sin vacunación Tdap durante el embarazo. Presentó rinorrea leve hace 10 días y desde hace 48 horas evoluciona con accesos de tos paroxística en «salvas» quintosas seguidos de estridor inspiratorio agudo («gallo»), cianosis facial transitoria y vómito emetizante posaccesos; afebril entre episodios. Biometría: leucocitos 36,000/mm³ con 78 % de linfocitos.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c018_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por la edad no inmunizada, fase catarral seguida de paroxismos de tos quintosa con cianosis/vómito y linfocitosis marcada («reacción leucemoide linfocítica») sin fiebre elevada, ¿qué patógeno causa el cuadro?",
                    "opciones": [
                        "Bordetella pertussis (tos ferina / coqueluche)",
                        "Virus parainfluenza tipo 1 exclusivamente como laringotraqueítis simple",
                        "Haemophilus influenzae tipo b con epiglotitis fulminante",
                        "Virus sincitial respiratorio como única causa de linfocitosis > 30,000/mm³"
                    ],
                    "correcta": 0,
                    "explicacion": "Bordetella pertussis causa tos ferina clásica (fase catarral contagiosa 1–2 sem → fase paroxística con accesos quintosos, estridor inspiratorio «gallo», vómito posaccesos y en lactantes < 3 meses apneas sin fiebre). La toxina pertussis impide migración linfocitaria provocando leucocitosis marcada con linfocitosis absoluta.",
                    "descarte_distractores": [
                        "El crup cursa con estridor inspiratorio basal en reposo/llanto y tos traqueal perruna, no salvas paroxísticas prolongadas con linfocitosis de 36,000.",
                        "La epiglotitis cursa con fiebre alta, estridor rápido, disfagia/sialorrea y aspecto tóxico en horas.",
                        "El VSR causa sibilancias en bronquiolitis sin la típica reacción leucemoide linfocítica de pertussis."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c018_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Además de vigilancia hospitalaria por alto riesgo de apneas/hipertensión pulmonar en menores de 3 meses y notificación epidemiológica (NOM-017), ¿cuál es el tratamiento antibiótico de primera elección (y también para quimioprofilaxis de contactos estrechos)?",
                    "opciones": [
                        "Amoxicilina oral por 7 días exclusivamente",
                        "Macrólido: azitromicina VO (10 mg/kg/día por 5 días en < 6 meses para reducir riesgo de estenosis pilórica frente a eritromicina)",
                        "Cloranfenicol intravenoso por 14 días",
                        "Oseltamivir oral por 5 días"
                    ],
                    "correcta": 1,
                    "explicacion": "La azitromicina (10 mg/kg/día dosis única diaria × 5 días) es el antibiótico de primera línea en lactantes < 1–6 meses porque evita la asociación de eritromicina oral con estenosis hipertrófica del píloro en recién nacidos/lactantes pequeños (en mayores de 1 mes también es válida claritromicina o TMP-SMX si intolerancia). Se da quimioprofilaxis con azitromicina a todos los contactos intradomiciliarios/de alto riesgo y la prevención clave es Tdap materna entre las 27–36 SDG en cada embarazo.",
                    "descarte_distractores": [
                        "Los betalactámicos como amoxicilina no eliminan Bordetella pertussis de la nasofaringe.",
                        "El cloranfenicol conlleva toxicidad grave (síndrome gris y aplasia) y no es indicación.",
                        "El oseltamivir solo tiene acción antiviral contra influenza."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c018_r3",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Para confirmar microbiológicamente el caso en estas primeras 2–3 semanas de tos sin esperar demoras prolongadas, ¿qué prueba diagnóstica ofrece la mayor sensibilidad y rapidez?",
                    "opciones": [
                        "Coprocultivo para bacilos gramnegativos",
                        "Tinción de Ziehl-Neelsen en lavado gástrico",
                        "Reacción en cadena de la polimerasa (PCR) de hisopado o aspirado nasofaríngeo (complementado con cultivo si < 2 semanas)",
                        "Serología IgG única al día 1 en menores de 3 meses"
                    ],
                    "correcta": 2,
                    "explicacion": "El hisopado/aspirado nasofaríngeo con dacron o rayón para PCR de Bordetella pertussis (máxima sensibilidad en semanas 0–3) junto con cultivo en medio Bordet-Gengou/Regan-Lowe (estándar de especificidad en las primeras 2 semanas) confirma el diagnóstico; no requiere retrasar inicio del macrólido.",
                    "descarte_distractores": [
                        "B. pertussis coloniza epitelio respiratorio ciliado nasofaríngeo, no intestino.",
                        "Ziehl-Neelsen busca micobacterias ácido-alcohol resistentes (tuberculosis).",
                        "La serología temprana tiene baja sensibilidad en lactantes pequeños con inmunidad pasiva materna."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c019",
            "troncal": "pedi",
            "subtema": "Hematología / Reumatología pediátrica · Vasculitis por IgA (Henoch-Schönlein)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "SHARE Consensus Recommendations for IgA Vasculitis / HSP (2019) · GPC IMSS púrpura de Henoch-Schönlein (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Escolar masculino de 6 años que presentó cuadro catarral de vías respiratorias altas hace 10 días. Acude por aparición simétrica de lesiones purpúricas palpables no dolorosas en glúteos y caras posteriores de miembros pélvicos (no desaparecen a la vitropresión), artralgias con edema en tobillos y rodillas y dolor abdominal cólico leve. Biometría hemática: plaquetas 310,000/mm³, TP y TTP normales.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c019_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Con púrpura palpable simétrica predominante en glúteos y extremidades inferiores acompañada de artritis/artralgias y dolor abdominal, CON recuento plaquetario y coagulación normales, ¿cuál es el diagnóstico clínico?",
                    "opciones": [
                        "Trombocitopenia inmune primaria (PTI)",
                        "Meningococcemia aguda por coagulación intravascular diseminada",
                        "Leucemia linfoblástica aguda de debut típico sin citopenias",
                        "Vasculitis por inmunoglobulina A (antes púrpura de Henoch-Schönlein)"
                    ],
                    "correcta": 3,
                    "explicacion": "La vasculitis por IgA (púrpura de Henoch-Schönlein) es la vasculitis sistémica de pequeño vaso más frecuente en la infancia. Cursa típicamente tras infección respiratoria con la tétrada clásica: púrpura palpable no trombocitopénica gravitacional (glúteos y piernas), artralgias/artritis, dolor abdominal cólico (riesgo de invaginación ileoileal) y glomerulonefritis por IgA.",
                    "descarte_distractores": [
                        "La PTI presenta púrpura húmeda/petequias NO palpables con trombocitopenia marcada (< 100,000/mm³).",
                        "La meningococcemia con CID da púrpura fulminante febril con choque séptico, trombocitopenia y tiempos prolongados.",
                        "Una plaquetopenia ni coagulopatía ni blastos no apoyan leucemia frente al cuadro típico postcatarral en glúteos/tobillos."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c019_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "En ausencia de afectación renal grave o dolor abdominal intenso, ¿qué manejo requiere inicialmente (y qué complicación quirúrgica pediátrica vigilar si el dolor abdominal empeora)?",
                    "opciones": [
                        "Hidratación, reposo relativo y analgésico simple (evitando AINE si hay riesgo renal o hemorragia GI); vigilar invaginación intestinal (usualmente ileoileal); reservar corticoides sistémicos para dolor abdominal intenso, sangrado GI o nefritis grave",
                        "Transfusión profiláctica de plaquetas y plasma fresco congelado",
                        "Ciclofosfamida intravenosa desde el primer día en todos los casos leves",
                        "Esplenectomía programada al mes del diagnóstico"
                    ],
                    "correcta": 0,
                    "explicacion": "La mayoría de los casos leves son autolimitados y requieren solo soporte e hidratación; los corticosteroides NO previenen la aparición de nefritis a largo plazo, por lo que se reservan para dolor abdominal intenso/orquiepididimitis grave o glomerulonefritis proliferativa. Si empeora dolor abdominal con vómitos/sangre se descarta invaginación intestinal mediante ultrasonido.",
                    "descarte_distractores": [
                        "Las plaquetas y factores de coagulación están normales; transfundir es inútil y riesgoso.",
                        "Los inmunosupresores citotóxicos se reservan para nefritis semilunar grave que no responde a corticoides.",
                        "La esplenectomía no tiene papel alguno en vasculitis por IgA."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c019_r3",
                    "enfoque": "pronostico",
                    "pregunta": "Aunque el exantema y las artralgias suelen resolverse en semanas, ¿qué seguimiento obligatorio durante al menos 6 meses determina el pronóstico a largo plazo?",
                    "opciones": [
                        "Tomografía torácica cada 2 meses por riesgo de fibrosis pulmonar",
                        "Toma periódica de presión arterial y examen general de orina (proteinuria/hematuria) durante al menos 6 meses para detectar nefritis por IgA tardía",
                        "Electrocardiograma semanal por arteritis coronaria clásica (propia de Kawasaki)",
                        "Biometría hemática semanal indefinida"
                    ],
                    "correcta": 1,
                    "explicacion": "El pronóstico a largo plazo depende de la afectación renal (nefritis por IgA), la cual puede aparecer de forma tardía semanas o meses tras desaparecer la púrpura. Por ello se vigilan EGO, relación proteína/creatinina y presión arterial regularmente durante al menos 6 meses.",
                    "descarte_distractores": [
                        "La enfermedad pulmonar intersticial crónica no es la complicación pronóstica característica en niños.",
                        "Los aneurismas coronarios son característicos de la enfermedad de Kawasaki, no de vasculitis IgA.",
                        "El recuento sanguíneo es normal en la vasculitis por IgA."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_pedi_c020",
            "troncal": "pedi",
            "subtema": "Toxicología pediátrica · Intoxicación aguda por paracetamol",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "AAP / AACT Acetaminophen Toxicity Guidelines · DECISIONES-MEDICO fila 26",
            "nom_ref": "",
            "enlace_assist": "/apps/pedi/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Preescolar de 3 años (15 kg) que hace 4 horas ingirió accidentalmente el contenido de un frasco de paracetamol en gotas/solución infantil (~3.2 g totales, equivalentes a > 200 mg/kg en dosis única). A su llegada a urgencias se encuentra asintomático con signos vitales normales, sin vómito ni ictericia.",
            "reactivos": [
                {
                    "id": "enarm_pedi_c020_r1",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Dado que el paciente está en las primeras horas (asintomático) tras una ingestión única > 150–200 mg/kg, ¿qué medición y herramienta determinan objetivamente el riesgo de hepatotoxicidad y necesidad de antídoto?",
                    "opciones": [
                        "Esperar 48 horas a que aparezca ictericia y encefalopatía antes de tomar laboratorios",
                        "Medir exclusivamente niveles de bilirrubina indirecta al minuto 30",
                        "Concentración sérica de paracetamol medida exactamente a las 4 horas o más posingestión (y transaminasas), interpretada en el nomograma de Rumack-Matthew",
                        "Solicitar examen general de orina por tiras reactivas de cetonas"
                    ],
                    "correcta": 2,
                    "explicacion": "La fase I de intoxicación por paracetamol (0–24 h) suele ser asintomática o con náusea leve. El nomograma de Rumack-Matthew requiere la concentración sérica de paracetamol tomada ≥ 4 horas desde una ingestión aguda única (nunca antes de las 4 h porque la absorción es incompleta): por encima de la línea de tratamiento (150 mcg/mL a las 4 h) indica antídoto.",
                    "descarte_distractores": [
                        "Esperar falla hepática clínica pierde la ventana de oro (< 8 h) donde el antídoto previene casi el 100 % de necrosis hepática.",
                        "Las bilirrubinas aún no se elevan en las primeras horas y no sustituyen el nivel sérico de paracetamol.",
                        "Las cetonas urinarias no detectan ni cuantifican hepatotoxicidad por paracetamol."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_pedi_c020_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "El paracetamol sérico a las 4 horas es de 210 mcg/mL (por arriba de la línea de tratamiento en el nomograma). ¿Cuál es el antídoto específico que repone glutatión hepático para neutralizar el metabolito tóxico NAPQI?",
                    "opciones": [
                        "Flumazenil intravenoso en bolo",
                        "Atropina intravenosa hasta midriasis",
                        "Vitamina K intramuscular",
                        "N-acetilcisteína (NAC) IV u oral de inmediato (máxima eficacia dentro de las primeras 8 horas posingestión)"
                    ],
                    "correcta": 3,
                    "explicacion": "Cuando se saturan glucuronidación y sulfatación, CYP2E1 forma el metabolito tóxico N-acetil-p-benzoquinona imina (NAPQI), que depleta el glutatión provocando necrosis centrolobulillar (zona 3). La N-acetilcisteína aporta cisteína para regenerar glutatión y detoxificar NAPQI.",
                    "descarte_distractores": [
                        "Flumazenil revierte benzodiacepinas (además puede causar convulsiones).",
                        "La atropina revierte intoxicación colinérgica (organofosforados).",
                        "La vitamina K revierte anticoagulantes antivitamina K, no toxicidad por NAPQI."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_pedi_c020_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Para prevenir sobredosificaciones terapéuticas en consulta pediátrica, ¿cuál es la dosis terapéutica canónica por toma y tope máximo por toma de paracetamol en niños (DECISIONES-MEDICO fila 26)?",
                    "opciones": [
                        "15 mg/kg por toma (cada 4–6 h), con tope máximo de 1,000 mg por toma (y máx. diario habitual sin superar 60–75 mg/kg/día ni tope adulto)",
                        "50 mg/kg por toma cada 4 horas sin tope",
                        "100 mg/kg en dosis única diaria como pauta estándar antipirética",
                        "500 mg fijos por toma desde los 6 kg de peso"
                    ],
                    "correcta": 0,
                    "explicacion": "Conforme a Pedi Assist y DECISIONES-MEDICO fila 26: la dosis terapéutica pediátrica segura de paracetamol es 15 mg/kg por toma, con tope estricto de 1,000 mg por toma (evitando superar el límite diario para prevenir toxicidad acumulativa hepática).",
                    "descarte_distractores": [
                        "50 mg/kg por toma alcanza rangos altamente hepatotóxicos rápidamente en dosis repetidas.",
                        "100 mg/kg en una dosis puede provocar lesión hepática aguda en niños susceptibles.",
                        "Las dosis fijas de adulto (500 mg) en un lactante de 6 kg exceden 80 mg/kg/toma."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "gyo-alto-rendimiento.json": [
        {
            "id": "enarm_gyo_c017",
            "troncal": "gyo",
            "subtema": "Obstetricia · Isoinmunización materno-fetal Rh negativo",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Practice Bulletin No. 181: Prevention of Rh D Alloimmunization (2017) · GPC IMSS isoinmunización Rh (clave y año POR PRECISAR)",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Primigesta de 25 años con grupo sanguíneo O Rh negativo que acude a control prenatal a las 12 semanas de gestación. Padre del feto con grupo A Rh positivo. Prueba de Coombs indirecto basal (anticuerpos irregulares anti-D) reportada negativa; embarazo normoevolutivo sin episodios de sangrado ni trauma.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c017_r1",
                    "enfoque": "prevencion",
                    "pregunta": "Con Coombs indirecto negativo, ¿en qué momentos de rutina del embarazo y puerperio debe administrarse inmunoglobulina anti-D (300 mcg IM) si el recién nacido resulta Rh positivo?",
                    "opciones": [
                        "Una dosis profiláctica a las 12 semanas únicamente y no al nacer",
                        "A las 28 semanas de gestación (previo control de Coombs indirecto negativo) y dentro de las primeras 72 horas posparto si el recién nacido es Rh positivo (además tras eventos sensibilizantes: aborto, ectópico, amniocentesis, sangrado o trauma)",
                        "Solo después de que el Coombs indirecto se vuelva positivo",
                        "Únicamente tras el segundo embarazo"
                    ],
                    "correcta": 1,
                    "explicacion": "La inmunoglobulina anti-D (300 mcg IM) se administra de rutina a la semana 28 en toda gestante Rh negativa NO sensibilizada (Coombs indirecto negativo) y nuevamente dentro de las 72 h posparto si el recién nacido confirma ser Rh positivo (así como ante eventos potencialmente sensibilizantes en cualquier trimestre).",
                    "descarte_distractores": [
                        "Aplicarla solo a las 12 semanas no protege contra hemorragia fetomaterna del tercer trimestre ni del parto.",
                        "Una vez que el Coombs indirecto ya es positivo (madre sensibilizada), la inmunoglobulina anti-D ya no tiene utilidad.",
                        "La sensibilización puede ocurrir desde el primer embarazo si no se protege a las 28 SDG y posparto."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c017_r2",
                    "enfoque": "estudio_inicial",
                    "pregunta": "Si en una paciente distinta (ya aloinmunizada) los títulos de anti-D suben ≥ 1:16–1:32, ¿qué estudio no invasivo reemplaza hoy a la amniocentesis seriada (espectrofotometría ΔOD450) para detectar anemia fetal moderada-grave?",
                    "opciones": [
                        "Medición de alfa-fetoproteína sérica materna semanal",
                        "Perfil biofísico sin velocimetría vascular",
                        "Medición Doppler de la velocidad sistólica máxima en la arteria cerebral media fetal (VSM-ACM > 1.5 MoM)",
                        "Radiografía abdominal para halo pericraneal únicamente"
                    ],
                    "correcta": 2,
                    "explicacion": "La velocimetría Doppler de la arteria cerebral media fetal (VSM-ACM ≥ 1.5 múltiplos de la mediana para edad gestacional) detecta de manera no invasiva la hiperdinamia circulatoria propia de la anemia fetal significativa, indicando cordocentesis/transfusión intrauterina según edad gestacional.",
                    "descarte_distractores": [
                        "La alfa-fetoproteína materna evalúa riesgo de defectos del tubo neural o pared abdominal, no grado de anemia fetal.",
                        "El perfil biofísico se altera en estadios avanzados/hipoxia, sin cuantificar anemia fetal temprana.",
                        "La radiografía detectaría hidropesía fetal tardía/óbito, no anemia tratable oportunamente."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c017_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Por qué NO se debe administrar inmunoglobulina anti-D cuando una mujer Rh negativa ya presenta títulos positivos comprobados de anticuerpos anti-D (aloinmunización establecida)?",
                    "opciones": [
                        "Porque induce eclampsia inmediata al primer minuto",
                        "Porque cruza la placenta causando insuficiencia renal materna",
                        "Porque produce aborto espontáneo en el 100 % de los casos",
                        "Porque la inmunoglobulina solo previene sensibilización destruyendo eritrocitos fetales antes de que el sistema inmune materno forme memoria; una vez sensibilizada la madre, ya no revierte ni bloquea los anticuerpos maternos circulantes"
                    ],
                    "correcta": 3,
                    "explicacion": "La profilaxis anti-D actúa depurando eritrocitos fetales D+ que pasan a circulación materna antes de activar respuesta inmune primaria. Cuando ya hay aloinmunización anti-D establecida, la anti-D no tiene efecto protector y el manejo pasa a vigilancia seriada/Doppler VSM-ACM.",
                    "descarte_distractores": [
                        "La anti-D no provoca eclampsia.",
                        "No causa falla renal materna aguda.",
                        "No es abortiva; simplemente es ineficaz una vez formada inmunidad materna."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c018",
            "troncal": "gyo",
            "subtema": "Ginecología · Infecciones vulvovaginales (vaginosis bacteriana y tricomoniasis)",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "CDC STI Treatment Guidelines (2021) · GPC IMSS vaginitis infecciosa en mujeres en edad reproductiva (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["gpc_nom"],
            "vineta": "Mujer de 27 años que acude por leucorrea homogénea gris-blanquecina fluida y mal olor vaginal («a pescado») que se intensifica tras las relaciones sexuales y la menstruación, sin dispareunia grave ni eritema vulvar marcado. Especuloscopia: flujo grisáceo adherente con pH vaginal de 5.2, prueba de aminas (KOH al 10 %) positiva y frotis en fresco con > 20 % de «células clave» (clue cells).",
            "reactivos": [
                {
                    "id": "enarm_gyo_c018_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "¿Con qué criterios clínicos diagnósticos cumple esta paciente y qué entidad presenta?",
                    "opciones": [
                        "Vaginosis bacteriana confirmada al cumplir ≥ 3 de 4 criterios de Amsel (secreción homogénea, pH > 4.5, prueba de KOH positiva y células clave > 20 %)",
                        "Candidiasis vulvovaginal por pseudohifas con pH < 4.5",
                        "Tricomoniasis obligatoria por pH menor a 4.0",
                        "Vaginitis atrófica posmenopáusica"
                    ],
                    "correcta": 0,
                    "explicacion": "La vaginosis bacteriana resulta del desequilibrio de la microbiota vaginal (pérdida de Lactobacillus productores de H2O2 y sobrecrecimiento de Gardnerella vaginalis y anaerobios). Se diagnostica clínicamente con ≥ 3/4 criterios de Amsel o tinción de Gram (criterios de Nugent 7–10).",
                    "descarte_distractores": [
                        "La candidiasis presenta secreción blanca espesa en requesón, prurito/eritema vulvar intenso y pH normal (4.0–4.5) con pseudohifas en KOH.",
                        "La tricomoniasis cursa con pH > 4.5 (usualmente 5.0–6.0) y trofozoítos flagelados móviles, frecuentemente con cérvix «en fresa» y flujo amarillo-verdoso espumoso.",
                        "Tiene 27 años sin déficit estrogénico y presenta criterios de Amsel positivos."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c018_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "¿Cuál es el tratamiento de primera línea recomendado por el CDC para vaginosis bacteriana sintomática y cuál es la diferencia respecto al manejo de la pareja en vaginosis vs tricomoniasis?",
                    "opciones": [
                        "Fluconazol 150 mg dosis única; tratar siempre a todas las parejas sexuales en vaginosis bacteriana",
                        "Metronidazol 500 mg VO c/12 h × 7 días (o metronidazol/clindamicina tópico); en vaginosis bacteriana NO se indica tratamiento rutinario a pareja masculina, mientras que en TRICOMONIASIS es OBLIGATORIO tratar simultáneamente a todas las parejas sexuales y abstinencia hasta completar tratamiento",
                        "Azitromicina 1 g dosis única; ambas requieren legrado uterino",
                        "Ciprofloxacino oral por 10 días para erradicar lactobacilos"
                    ],
                    "correcta": 1,
                    "explicacion": "Tanto vaginosis bacteriana (disbiosis no estrictamente ITS) como tricomoniasis (ITS por protozoo Trichomonas vaginalis) responden a metronidazol (500 mg VO c/12 h × 7 d). Diferencia ENARM clave: el tratamiento de parejas sexuales masculinas NO reduce recurrencias en vaginosis bacteriana, mientras que en tricomoniasis ES obligatorio tratar a la pareja y evitar coito para evitar reinfección.",
                    "descarte_distractores": [
                        "El fluconazol solo actúa contra Candida, sin actividad frente a anaerobios ni Gardnerella.",
                        "La azitromicina cubre Chlamydia/uretritis no gonocócica, no vaginosis ni tricomoniasis.",
                        "El ciprofloxacino no es tratamiento de vaginosis y erradicar lactobacilos agravaría la disbiosis."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c018_r3",
                    "enfoque": "diagnostico",
                    "pregunta": "Si otra paciente acudiera con prurito intenso, flujo amarillo-verdoso fétido espumoso y petequias puntiformes cervicales («cérvix en fresa»), ¿qué hallazgo microscópico en fresco confirma el agente causal?",
                    "opciones": [
                        "Levaduras gemantes con pseudohifas tras agregar KOH",
                        "Células epiteliales recubiertas de cocobacilos sin leucocitos",
                        "Protozoarios piriformes flagelados móviles en solución salina junto con polimorfonucleares abundantes",
                        "Diplococos gramnegativos intracelulares sin respuesta inflamatoria"
                    ],
                    "correcta": 2,
                    "explicacion": "El examen microscópico en fresco con solución salina muestra trofozoítos flagelados móviles de Trichomonas vaginalis (aunque pruebas NAAT tienen mayor sensibilidad) asociados a pH > 4.5, leucocitosis y eritema/colpitis macular («cérvix en fresa»).",
                    "descarte_distractores": [
                        "Las levaduras con pseudohifas corresponden a Candida albicans.",
                        "Las clue cells sin inflamación son típicas de vaginosis bacteriana.",
                        "Los diplococos gramnegativos intracelulares corresponden a Neisseria gonorrhoeae (cervicitis gonocócica)."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_gyo_c019",
            "troncal": "gyo",
            "subtema": "Obstetricia · Corioamnionitis y sepsis materna",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "ACOG Committee Opinion No. 712 (2017) · SMFM Consult Series #47: Sepsis During Pregnancy (2019) · DECISIONES-MEDICO fila 68",
            "nom_ref": "NOM-007-SSA2-2016",
            "enlace_assist": "/apps/gyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Secundigesta de 29 años en trabajo de parto con embarazo de 38 semanas y ruptura de membranas de 22 horas de evolución tras cinco tactos vaginales. Inicia con temperatura de 38.9 °C sostenida, taquicardia materna de 124 lpm, taquicardia fetal sostenida de 174 lpm, sensibilidad dolorosa del fondo uterino y líquido amniótico turbio-fétido. TA 88/54 mmHg, lactato 2.8 mmol/L.",
            "reactivos": [
                {
                    "id": "enarm_gyo_c019_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por presentar fiebre materna ≥ 38.0–39.0 °C acompañada de taquicardia materna, taquicardia fetal, hipersensibilidad uterina y líquido fétido tras ruptura prolongada de membranas, ¿cuál es el diagnóstico?",
                    "opciones": [
                        "Infección urinaria baja aislada sin riesgo fetal",
                        "Hipertensión gestacional de inicio intraparto",
                        "Falso trabajo de parto fisiológico",
                        "Infección intraamniótica (corioamnionitis) complicada con sepsis / hipoperfusión materna"
                    ],
                    "correcta": 3,
                    "explicacion": "La corioamnionitis (infección/inflamación intraamniótica, triple I) se integra clínicamente con fiebre materna (≥ 39.0 °C en una toma, o 38.0–38.9 °C repetida) más uno o más datos: taquicardia fetal (> 160 lpm), leucocitosis materna o líquido purulento/fétido, agregándose en este caso sensibilidad uterina e hipotensión séptica materna.",
                    "descarte_distractores": [
                        "Una cistitis no explica líquido amniótico fétido, sensibilidad uterina ni taquicardia fetal mantenida.",
                        "Presenta hipotensión 88/54, no hipertensión.",
                        "El cuadro tóxico infeccioso requiere intervención obstétrica y antibiótica urgente, no expectativa."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_gyo_c019_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Para reanimar la hipotensión materna (TA 88/54 mmHg, lactato 2.8 mmol/L) por sepsis obstétrica, ¿cuál es la meta inicial recomendada de cristaloides (SMFM Consult 47, 2019; GyO Assist fila 68)?",
                    "opciones": [
                        "Bolo inicial de cristaloides de 1 a 2 L IV con reevaluación hemodinámica (no aplicar 30 mL/kg rígidos ciegos por mayor riesgo de edema agudo pulmonar en el embarazo) más inicio de norepinefrina si persiste hipotensión",
                        "Administrar exactamente 30 mL/kg rápidos en todos los casos sin reevaluación aunque aparezcan crepitantes",
                        "Restricción hídrica y furosemida de entrada",
                        "Esperar 6 horas antes de iniciar líquidos o vasopresores"
                    ],
                    "correcta": 0,
                    "explicacion": "Conforme a SMFM Consult #47 (2019) y GyO Assist fila 68: la gestante tiene menor presión oncótica y mayor volumen plasmático, por lo que reanimar ciegamente con 30 mL/kg aumenta el riesgo de edema pulmonar. Se indica bolo inicial de 1 a 2 litros de cristaloide balanceado o NaCl 0.9 % con reevaluación dinámica estrecha (y vasopresor temprano si persiste PAM < 65 mmHg).",
                    "descarte_distractores": [
                        "La regla fija de 30 mL/kg sin reevaluación en embarazadas conlleva riesgo elevado de edema agudo pulmonar cardiogénico/no cardiogénico.",
                        "La paciente está hipotensa e hipoperfundida; restringir líquidos agravaría la falla orgánica.",
                        "El retraso horario en sepsis dispara mortalidad materna."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_gyo_c019_r3",
                    "enfoque": "tratamiento",
                    "pregunta": "Simultáneamente con la reanimación y antibióticos IV de amplio espectro (ampicilina + gentamicina, agregando clindamicina o metronidazol si cesárea), ¿qué decisión obstétrica corresponde respecto a la resolución del embarazo?",
                    "opciones": [
                        "Iniciar antibióticos y realizar cesárea urgente automática en el 100 % aunque progrese bien el trabajo de parto",
                        "Iniciar antibióticos intraparto y conducir/acelerar el nacimiento preferentemente por vía vaginal (reservando cesárea exclusivamente para indicaciones obstétricas estándar)",
                        "Indicar tocólisis para prolongar el embarazo 2 semanas",
                        "Esperar negativización de hemocultivos (5 días) antes de permitir el nacimiento"
                    ],
                    "correcta": 1,
                    "explicacion": "La corioamnionitis NO es por sí misma indicación de cesárea: requiere antibióticos inmediatos (ampicilina 2 g IV c/6 h + gentamicina 5 mg/kg c/24 h) y resolución del embarazo conduciendo parto vaginal salvo indicación obstétrica (la cesárea en útero infectado conlleva mayor riesgo de hemorragia e infección puerperal grave, y si se realiza se agrega cobertura anaeróbica).",
                    "descarte_distractores": [
                        "Realizar cesárea automática aumenta dehiscencia, endometritis, sepsis puerperal y sangrado sin mejorar pronóstico neonatal.",
                        "Prolongar infección intraamniótica pone en peligro vital al binomio.",
                        "Diferir días la resolución en corioamnionitis empeora sepsis materna y sepsis/lesión cerebral neonatal."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "cx-alto-rendimiento.json": [
        {
            "id": "enarm_cx_c015",
            "troncal": "cx",
            "subtema": "Trauma y Ortopedia · Fractura de cadera en el adulto mayor",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "NICE Clinical Guideline CG124 (act. 2023) · AAOS Hip Fractures Guideline · GPC IMSS fractura de cadera en adulto mayor (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/tyo/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Mujer de 81 años que sufrió caída desde su propia altura al tropezar en su domicilio. Llega a urgencias con dolor intenso en ingle derecha e imposibilidad absoluta para la marcha y bipedestación. A la exploración, miembro pélvico derecho acortado y en rotación externa evidente, con pulsos pedios presentes. Radiografía AP de pelvis: fractura subcapital (intracapsular) desplazada del cuello femoral derecho (Garden grado IV).",
            "reactivos": [
                {
                    "id": "enarm_cx_c015_r1",
                    "enfoque": "fisiopatologia",
                    "pregunta": "¿Por qué las fracturas intracapsulares desplazadas del cuello femoral (Garden III y IV) presentan un riesgo muy elevado de seudoartrosis y necrosis avascular de la cabeza femoral?",
                    "opciones": [
                        "Porque la arteria femoral común se lesiona siempre a nivel del tobillo",
                        "Porque el hematoma fracturario comprime el nervio ciático como causa primaria",
                        "Porque la irrigación principal de la cabeza femoral (vasos retinaculares ascendentes de la arteria circunfleja femoral medial) discurre intracapsular por el cuello y se desgarra con el desplazamiento",
                        "Porque la cápsula articular destruye directamente el cartílago acetabular en 2 horas"
                    ],
                    "correcta": 2,
                    "explicacion": "La cabeza femoral adulta depende casi por completo de la arteria circunfleja femoral medial cuyos vasos retinaculares suben adheridos al cuello femoral dentro de la cápsula. El desplazamiento en Garden III–IV interrumpe este flujo arterial, predisponiendo a osteonecrosis y falta de consolidación.",
                    "descarte_distractores": [
                        "La femoral común no es el vaso intracapsular que irriga la cabeza femoral.",
                        "El riesgo biológico principal no es compresión del ciático sino desvascularización retinacular.",
                        "La cápsula intacta produce taponamiento intraarticular y compresión retinacular, no destrucción química acetabular."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c015_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "En esta mujer de 81 años con fractura intracapsular desplazada (Garden IV) previamente funcional, ¿qué tratamiento quirúrgico recomienda NICE CG124 (2023) y dentro de qué plazo?",
                    "opciones": [
                        "Manejo conservador en cama con tracción esquelética durante 8 semanas",
                        "Fijación simple con tornillos canulados in situ sin artroplastia independientemente del desplazamiento",
                        "Diferir cirugía 14 días aunque esté médicamente optimizada",
                        "Reemplazo articular (hemiartroplastia o artroplastia total de cadera si camina independiente fuera de casa y es apta), realizando la cirugía lo antes posible el mismo día o al siguiente (< 36–48 h del ingreso)"
                    ],
                    "correcta": 3,
                    "explicacion": "En adultos mayores con fractura intracapsular desplazada (Garden III–IV), la osteosíntesis falla con altísima frecuencia por necrosis avascular; se realiza reemplazo protésico (total si movilidad basal buena y expectativa alta; hemiartroplastia en fragilidad/baja demanda). Operar dentro de las primeras 36–48 h reduce neumonía, delirium, úlceras, TVP y mortalidad.",
                    "descarte_distractores": [
                        "El reposo prolongado en ancianos con fractura de cadera conlleva altísima mortalidad por TEP, neumonía y sepsis.",
                        "Los tornillos canulados se reservan para fracturas NO desplazadas (Garden I–II) o pacientes jóvenes donde urge preservar cabeza femoral.",
                        "Retrasar cirugía injustificadamente aumenta mortalidad y complicaciones médicas."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c015_r3",
                    "enfoque": "prevencion",
                    "pregunta": "Además de analgesia multimodal (considerando bloqueo de nervio femoral/fascia ilíaca) y movilización precoz posoperatoria, ¿qué medida profiláctica perioperatoria es fundamental durante la estancia hospitalaria y hasta ~28–35 días?",
                    "opciones": [
                        "Tromboprofilaxis farmacológica (p. ej., heparina de bajo peso molecular / enoxaparina ajustada a peso y TFG, más medidas mecánicas)",
                        "Inmovilización con yeso pelvipédico bilateral por 6 semanas",
                        "Ácido acetilsalicílico 100 mg cada 7 días como única medida",
                        "Suspender toda hidratación y mantener ayuno sólido de 5 días posquirúrgico"
                    ],
                    "correcta": 0,
                    "explicacion": "La fractura de cadera conlleva un riesgo altísimo de trombosis venosa profunda y tromboembolia pulmonar (puntuación alta en Caprini): está indicada tromboprofilaxis con HBPM (p. ej., enoxaparina SC, ajustada a función renal y tiempos quirúrgicos/neuroaxiales) o fondaparinux prolongada 28–35 días y deambulación temprana.",
                    "descarte_distractores": [
                        "El yeso pelvipédico está obsoleto en adultos mayores y multiplica trombosis, escaras y mortalidad.",
                        "Una tableta semanal de AAS no brinda tromboprofilaxis en cirugía mayor ortopédica de cadera.",
                        "El ayuno prolongado empeora desnutrición, delirium y recuperación funcional."
                    ],
                    "dificultad": "dificil"
                }
            ]
        },
        {
            "id": "enarm_cx_c016",
            "troncal": "cx",
            "subtema": "Urología / Cirugía · Torsión testicular aguda",
            "idioma": "es",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "EAU Paediatric Urology / Acute Scrotum Guidelines · AUA Acute Scrotum Guidance · GPC IMSS escroto agudo (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "Adolescente de 15 años que es llevado a urgencias tras iniciar súbitamente hace 3 horas con dolor escrotal derecho intenso, constante, acompañado de náusea y un vómito, sin fiebre ni síntomas urinarios ni antecedente sexual reciente. Exploración: testículo derecho ascendido en posición horizontal, muy doloroso, sin disminución del dolor al elevarlo manualmente (signo de Prehn negativo) y reflejo cremastérico abolido del lado derecho.",
            "reactivos": [
                {
                    "id": "enarm_cx_c016_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "Por el inicio súbito del dolor, náusea, testículo horizontalizado y ascendido, signo de Prehn negativo y abolición del reflejo cremastérico, ¿cuál es el diagnóstico presuntivo prioritario frente a orquiepididimitis?",
                    "opciones": [
                        "Hidrocele no comunicante crónico benigno",
                        "Torsión testicular aguda (emergencia quirúrgica tiempo-dependiente)",
                        "Orquiepididimitis bacteriana crónica para manejo oral ambulatorio",
                        "Varicocele izquierdo leve asintomático"
                    ],
                    "correcta": 1,
                    "explicacion": "La torsión del cordón espermático ocurre clásicamente en neonatos y adolescentes (12–18 años, favorecida por deformidad en «badajo de campana»). Cursa con dolor escrotal súbito e intenso, ausencia de reflejo cremastérico (hallazgo de gran sensibilidad), testículo alto/transverso y Prehn negativo (al elevar el testículo NO alivia el dolor, a diferencia de epididimitis).",
                    "descarte_distractores": [
                        "El hidrocele crónico produce aumento de volumen indoloro y transluminación positiva.",
                        "La epididimitis suele tener inicio más gradual, disuria/fiebre, reflejo cremastérico conservado y Prehn positivo.",
                        "El varicocele causa pesadez crónica típicamente izquierda («bolsa de gusanos») que disminuye en decúbito."
                    ],
                    "dificultad": "facil"
                },
                {
                    "id": "enarm_cx_c016_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Dado el cuadro clínico altamente sugestivo con solo 3 horas de evolución, ¿cuál es la ventana de oro para máximo salvamento testicular (~90–100 %) y la conducta inmediata correcta?",
                    "opciones": [
                        "Ventana ≤ 6 horas: solicitar urocultivo y citar en 48 horas con ultrasonido ambulatorio",
                        "Administrar ceftriaxona IM + doxiciclina y observar evolución en casa",
                        "Ventana ≤ 6 horas: interconsulta urgente para exploración escrotal quirúrgica INMEDIATA con destorsión y orquidopexia bilateral (sin retrasar el quirófano por estudios de imagen si la sospecha clínica es alta)",
                        "Indicar biopsia testicular percutánea previa a la cirugía"
                    ],
                    "correcta": 2,
                    "explicacion": "En torsión testicular, la tasa de viabilidad es ~90–100 % antes de las 6 horas, cae al ~50 % a las 12 h y es < 10 % después de las 24 h. Con cuadro clínico típico no debe demorarse el paso a quirófano esperando Doppler: se realiza destorsión y fijación quirúrgica (orquidopexia) de AMBOS testículos porque la anomalía anatómica suele ser bilateral (y orquiectomía si el testículo ya está necrótico).",
                    "descarte_distractores": [
                        "Esperar 48 horas garantiza necrosis isquémica e infarto testicular.",
                        "Tratar empíricamente como epididimitis ante clínica clásica de torsión conlleva pérdida irreversible de la gónada.",
                        "La biopsia testicular está contraindicada en escroto agudo."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_cx_c016_r3",
                    "enfoque": "estudio_inicial",
                    "pregunta": "En un escenario clínico EQUÍVOCO o intermedio donde se solicita ultrasonido Doppler testicular rápido sin demorar el manejo quirúrgico, ¿qué hallazgo confirma la torsión frente a epididimitis?",
                    "opciones": [
                        "Aumento marcado de hipervascularidad (flujo aumentado) en testículo y epidídimo",
                        "Microcalcificaciones benignas aisladas con flujo arterial y venoso normal",
                        "Presencia aislada de quiste de epidídimo de 3 mm con flujo intratesticular simétrico normal",
                        "Flujo arterial/venoso intratesticular ausente o gravemente disminuido y signo del remolino en el cordón espermático"
                    ],
                    "correcta": 3,
                    "explicacion": "En la ecografía Doppler escrotal, la torsión muestra flujo intratesticular ausente o marcadamente reducido comparado con el testículo contralateral y giro helicoidal del cordón («whirlpool sign»), mientras que la orquiepididimitis exhibe hiperemia con flujo aumentado.",
                    "descarte_distractores": [
                        "La hipervascularidad e hiperemia corresponden a proceso inflamatorio/infeccioso (orquiepididimitis).",
                        "Las microcalcificaciones aisladas con flujo normal no explican isquemia aguda.",
                        "Los quistes de epidídimo pequeños con flujo simétrico conservado no indican torsión testicular."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ],
    "ingles-medico.json": [
        {
            "id": "enarm_ingles_c013",
            "troncal": "mi",
            "subtema": "Toxicology / Emergency · Organophosphate poisoning",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "WHO / Clinical Toxicology Guidelines for Organophosphorus Pesticide Poisoning · GPC SS intoxicación por plaguicidas (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/urg/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "A 42-year-old agricultural worker is brought to the emergency department 1 hour after accidental skin and inhalational exposure to an insecticide concentrate. He is diaphoretic, confused and in severe respiratory distress with copious frothy bronchial secretions, pinpoint pupils (miosis), lacrimation, salivation, urinary incontinence, diffuse wheezing, heart rate 44/min, BP 84/50 mmHg and muscle fasciculations.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c013_r1",
                    "enfoque": "tratamiento",
                    "pregunta": "After immediate external decontamination (removing clothes, washing skin with soap and water while staff wear PPE) and airway protection, what is the FIRST-LINE antidote to rapidly reverse life-threatening bronchorrhea, bronchospasm and bradycardia?",
                    "opciones": [
                        "Intravenous atropine (competitive muscarinic antagonist), doubled/titrated every few minutes until tracheobronchial secretions dry up (atropinization)",
                        "Intravenous physostigmine to stimulate cholinergic receptors",
                        "Oral activated charcoal alone without parenteral antidotes",
                        "Intravenous beta-blocker (metoprolol) to slow nodal conduction"
                    ],
                    "correcta": 0,
                    "explicacion": "La intoxicación por organofosforados inhibe irreversiblemente la acetilcolinesterasa provocando acumulación de acetilcolina en receptores muscarínicos (DUMBELS/SLUDGE + broncorrea letal) y nicotínicos (fasciculaciones, parálisis respiratoria). La atropina bloquea los receptores muscarínicos; se titula hasta secar secreciones bronquiales y revertir bradicardia/broncoespasmo.",
                    "descarte_distractores": [
                        "La fisostigmina inhibe aún más la acetilcolinesterasa y agravaría gravemente el toxíndrome colinérgico.",
                        "Sin atropina IV urgente, el paciente muere por asfixia secundaria a broncorrea y broncoespasmo.",
                        "Los betabloqueadores empeoran bradicardia grave e inducen broncoespasmo fatal."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c013_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Why should pralidoxime (2-PAM) ALSO be administered early alongside atropine in moderate-to-severe organophosphate poisoning?",
                    "opciones": [
                        "Because atropine alone fixes all nicotinic neuromuscular junction paralysis immediately",
                        "Because pralidoxime reactivates phosphorylated acetylcholinesterase before 'aging' occurs, reversing NICOTINIC symptoms (muscle fasciculations and respiratory muscle weakness)",
                        "Because pralidoxime blocks beta-1 cardiac receptors selectively",
                        "Because pralidoxime is an opioid receptor antagonist"
                    ],
                    "correcta": 1,
                    "explicacion": "La atropina antagoniza únicamente efectos muscarínicos (no revierte parálisis muscular ni fasciculaciones nicotínicas). La oxima (pralidoxima) reactiva la acetilcolinesterasa antes de que ocurra el «envejecimiento» irreversible del enlace fosfato-enzima, mejorando síntomas nicotínicos y reduciendo falla respiratoria.",
                    "descarte_distractores": [
                        "La atropina no actúa en receptores nicotínicos de la placa neuromuscular.",
                        "La pralidoxima es un reactivador enzimático de colinesterasa, no un betabloqueador.",
                        "El antagonista opioide es naloxona, sin efecto en inhibidores de colinesterasa."
                    ],
                    "dificultad": "media"
                }
            ]
        },
        {
            "id": "enarm_ingles_c014",
            "troncal": "cx",
            "subtema": "Hepatobiliary Surgery · Acute ascending cholangitis (Tokyo TG18)",
            "idioma": "en",
            "enarm_alto_rendimiento": True,
            "gpc_ref": "Tokyo Guidelines 2018 (TG18) for Acute Cholangitis · GPC IMSS colangitis aguda (clave y año POR PRECISAR)",
            "nom_ref": "",
            "enlace_assist": "/apps/cx/",
            "etiquetas": ["urgencias", "gpc_nom"],
            "vineta": "A 69-year-old woman with history of gallstones presents to the emergency room with right upper quadrant abdominal pain, high fever (39.4 °C) with rigors and progressive jaundice (Charcot triad), now complicated by confusion and hypotension (BP 82/48 mmHg, Reynolds pentad). Labs: total bilirubin 6.8 mg/dL, alkaline phosphatase 410 U/L, WBC 21,000/mm³, creatinine 2.1 mg/dL and platelets 82,000/mm³.",
            "reactivos": [
                {
                    "id": "enarm_ingles_c014_r1",
                    "enfoque": "diagnostico",
                    "pregunta": "According to the Tokyo Guidelines (TG18) severity grading, how is this acute cholangitis classified given the presence of shock requiring pressors/hypotension, altered mental status, thrombocytopenia (< 100,000/mm³) and acute kidney injury (Cr > 2.0 mg/dL)?",
                    "opciones": [
                        "Mild acute cholangitis (Grade I) suitable for outpatient oral therapy",
                        "Uncomplicated biliary colic without infection",
                        "Severe acute cholangitis (Grade III) due to systemic organ dysfunction",
                        "Moderate acute cholangitis (Grade II) without organ failure"
                    ],
                    "correcta": 2,
                    "explicacion": "En la clasificación de Tokio TG18 (implementada en Cx Assist), el grado III (grave) se define por disfunción orgánica de al menos un sistema (cardiovascular/hipotensión que requiere dopamina o norepinefrina, neurológica/alteración de conciencia, respiratoria, renal Cr > 2.0 mg/dL, hepática INR > 1.5 o hematológica plaquetas < 100,000/mm³).",
                    "descarte_distractores": [
                        "El grado I responde inicialmente al manejo médico sin disfunción orgánica ni predictores de severidad.",
                        "El cólico biliar cursa sin fiebre, leucocitosis, colestasis progresiva ni sepsis.",
                        "El grado II cumple ≥ 2 criterios inflamatorios/edad sin alcanzar disfunción orgánica."
                    ],
                    "dificultad": "media"
                },
                {
                    "id": "enarm_ingles_c014_r2",
                    "enfoque": "tratamiento",
                    "pregunta": "Alongside aggressive fluid resuscitation, vasopressors if needed and empiric IV broad-spectrum biliary antibiotics, what definitive intervention is REQUIRED urgently in Grade III cholangitis?",
                    "opciones": [
                        "Elective laparoscopic cholecystectomy alone without relieving common bile duct obstruction first",
                        "Oral ursodeoxycholic acid monotherapy for 30 days",
                        "Observation on IV antibiotics for 7 days before imaging or drainage",
                        "Urgent biliary tract decompression/drainage via endoscopic retrograde cholangiopancreatography (ERCP) — or percutaneous transhepatic drainage (PTBD) if ERCP fails/unavailable"
                    ],
                    "correcta": 3,
                    "explicacion": "La descompresión biliar urgente mediante CPRE (esfinterotomía/extracción o prótesis biliar; o drenaje percutáneo transhepático si falla o está contraindicada) es indispensable junto con antibióticos IV y soporte hemodinámico en colangitis grave (TG18 Grado III); la colecistectomía definitiva se realiza posteriormente una vez resuelta la sepsis.",
                    "descarte_distractores": [
                        "Operar solo la vesícula sin drenar el colédoco obstruido bajo sepsis grave conlleva altísima mortalidad y no resuelve la hipertensión biliar purulenta.",
                        "El ácido ursodesoxicólico disuelve lentamente cálculos de colesterol en pacientes estables, no en colangitis purulenta.",
                        "En colangitis Grado III con choque séptico esperar días sin descompresión es fatal."
                    ],
                    "dificultad": "media"
                }
            ]
        }
    ]
}

# Verificar cuentas exactas del lote (+40 reactivos, 12/20/8 F/M/D, [10,10,10,10] A/B/C/D)
n_casos = 0
n_r = 0
dif = {"facil": 0, "media": 0, "dificil": 0}
corr = [0, 0, 0, 0]
for fn, casos in NUEVOS_CASOS.items():
    for c in casos:
        n_casos += 1
        assert len(c["vineta"]) >= 80, c["id"]
        for r in c["reactivos"]:
            n_r += 1
            dif[r["dificultad"]] += 1
            corr[r["correcta"]] += 1
            assert len(r["opciones"]) == 4 and len(set(o.strip().lower() for o in r["opciones"])) == 4, r["id"]
            assert len(r["explicacion"]) >= 20, r["id"]
            assert len(r["descarte_distractores"]) == 3 and all(len(d) >= 8 for d in r["descarte_distractores"]), r["id"]
assert n_casos == 14 and n_r == 40, (n_casos, n_r)
assert dif == {"facil": 12, "media": 20, "dificil": 8}, dif
assert corr == [10, 10, 10, 10], corr

# 1) Actualizar los 5 bancos JSON en borrador
tot_casos = 0
tot_r = 0
tot_dif = {"facil": 0, "media": 0, "dificil": 0}
tot_corr = [0, 0, 0, 0]
for fn in ["mi-alto-rendimiento.json", "pedi-alto-rendimiento.json", "gyo-alto-rendimiento.json", "cx-alto-rendimiento.json", "ingles-medico.json"]:
    p = DATA / fn
    raw = rd(str(p))
    d = json.loads(raw)
    existing_ids = {c["id"] for c in d["casos_seriados"]}
    for nc in NUEVOS_CASOS[fn]:
        assert nc["id"] not in existing_ids, f"Duplicado: {nc['id']}"
        d["casos_seriados"].append(nc)
    assert d["estado"] == "borrador" and d["aprobado"] is None and d["schema_version"] == "1.1"
    for c in d["casos_seriados"]:
        tot_casos += 1
        for r in c["reactivos"]:
            tot_r += 1
            tot_dif[r["dificultad"]] += 1
            tot_corr[r["correcta"]] += 1
    out = json.dumps(d, ensure_ascii=False, indent=2) + "\n"
    wr(str(p), eol(raw, out))

assert tot_casos == 94 and tot_r == 280, (tot_casos, tot_r)
assert tot_dif == {"facil": 84, "media": 140, "dificil": 56}, tot_dif
assert tot_corr == [70, 70, 70, 70], tot_corr

# 2) Actualizar apps/enarm/index.html -> v1.11 (72 pruebas)
h_path = APP / "index.html"
h_raw = rd(str(h_path))
h = h_raw.replace("\r\n", "\n")
h = rep(h, '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.10</span></h1>', '<h1>ENARM Assist <span class="spec-pill" id="ver-pill">v1.11</span></h1>')
h = rep(h, '<h4>Autodiagnóstico (71 pruebas)</h4>', '<h4>Autodiagnóstico (72 pruebas)</h4>')
h = rep(h, '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (71)</button>', '<svg class="ic gold"><use href="#i-check"/></svg>Ejecutar pruebas (72)</button>')
h = rep(h, '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.10</span> · Parte de Resident Assist.</b></p>', '<p class="cfg-help"><b>ENARM Assist <span id="about-ver">v1.11</span> · Parte de Resident Assist.</b></p>')
h = rep(h, '<div class="app-foot">ENARM Assist v1.10 · Offline · Contenido en borrador</div>', '<div class="app-foot">ENARM Assist v1.11 · Offline · Contenido en borrador</div>')
h = rep(h, 'const ENARM_CFG = { id: "enarm", version: "1.10", cacheName: "enarm-v1.10", prefix: "ra_v1_enarm_", tests: 71,', 'const ENARM_CFG = { id: "enarm", version: "1.11", cacheName: "enarm-v1.11", prefix: "ra_v1_enarm_", tests: 72,')

h = rep(
    h,
    '        await t("65. Bancos v1.10: los 240 reactivos tienen dificultad calibrada 30/50/20 (72/120/48)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 240 && d.sin_etiqueta === 0 && d.facil === 72 && d.media === 120 && d.dificil === 48;\n'
    '        });',
    '        await t("65. Bancos v1.11: los 280 reactivos tienen dificultad calibrada 30/50/20 (84/140/56)", () => {\n'
    '          if (!S.D || typeof SCH.distribucionDificultad !== "function") return false;\n'
    '          const d = SCH.distribucionDificultad(S.D.bancos);\n'
    '          return d.total === 280 && d.sin_etiqueta === 0 && d.facil === 84 && d.media === 140 && d.dificil === 56;\n'
    '        });',
)

h = rep(
    h,
    '        await t("70. Bancos v1.10: 80 casos en borrador sin sesgo de letra (60/60/60/60) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const erc = S.D.rx.enarm_mi_c018_r3, cadk = S.D.rx.enarm_pedi_c017_r2, pp = S.D.rx.enarm_gyo_c014_r1;\n'
    '          return S.D.casos.length === 80 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "60/60/60/60" &&\n'
    '            !!erc && /atorvastatina a tope de 20 mg/i.test(erc.r.opciones[erc.r.correcta]) && /rosuvastatina.*10 mg/i.test(erc.r.opciones[erc.r.correcta]) &&\n'
    '            !!cadk && /3\\.5 mEq\\/L/.test(cadk.r.opciones[cadk.r.correcta]) &&\n'
    '            !!pp && /CONTRAINDICADO realizar tacto vaginal/.test(pp.r.opciones[pp.r.correcta]);\n'
    '        });',
    '        await t("70. Bancos v1.10: anclas clínicas de estatinas en ERC, K < 3.5 en CAD y placenta previa", () => {\n'
    '          if (!S.D) return false;\n'
    '          const erc = S.D.rx.enarm_mi_c018_r3, cadk = S.D.rx.enarm_pedi_c017_r2, pp = S.D.rx.enarm_gyo_c014_r1;\n'
    '          return S.D.casos.length >= 80 && SCH.sesgoCorrectas(S.D.bancos).sesgo === false &&\n'
    '            !!erc && /atorvastatina a tope de 20 mg/i.test(erc.r.opciones[erc.r.correcta]) && /rosuvastatina.*10 mg/i.test(erc.r.opciones[erc.r.correcta]) &&\n'
    '            !!cadk && /3\\.5 mEq\\/L/.test(cadk.r.opciones[cadk.r.correcta]) &&\n'
    '            !!pp && /CONTRAINDICADO realizar tacto vaginal/.test(pp.r.opciones[pp.r.correcta]);\n'
    '        });',
)

TEST_71_72 = (
    '        await t("71. Bancos v1.11: 94 casos / 280 reactivos en borrador sin sesgo de letra (70/70/70/70) y anclas clínicas", () => {\n'
    '          if (!S.D) return false;\n'
    '          const sg = SCH.sesgoCorrectas(S.D.bancos);\n'
    '          const todosBorrador = S.D.bancos.every((b) => b.estado === "borrador");\n'
    '          const acg = S.D.rx.enarm_mi_c025_r2, pcm = S.D.rx.enarm_pedi_c020_r3, sep = S.D.rx.enarm_gyo_c019_r2;\n'
    '          return S.D.casos.length === 94 && sg.total === 280 && todosBorrador && sg.sesgo === false && sg.conteo.join("/") === "70/70/70/70" &&\n'
    '            !!acg && /1 mg\\/kg\\/día.*60 mg\\/día/.test(acg.r.opciones[acg.r.correcta]) &&\n'
    '            !!pcm && /15 mg\\/kg por toma.*1,000 mg por toma/.test(pcm.r.opciones[pcm.r.correcta]) &&\n'
    '            !!sep && /1 a 2 L IV/.test(sep.r.opciones[sep.r.correcta]);\n'
    '        });\n'
    '        await t("72. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {'
)

h = rep(
    h,
    '        await t("71. Sin diálogos nativos y contador de pruebas igual en botón, título y configuración", () => {',
    TEST_71_72,
)
wr(str(h_path), eol(h_raw, h))

# 3) Actualizar apps/enarm/sw.js -> enarm-v1.11
sw_path = APP / "sw.js"
sw_raw = rd(str(sw_path))
sw = rep(sw_raw.replace("\r\n", "\n"), 'const CACHE_NAME = "enarm-v1.10";', 'const CACHE_NAME = "enarm-v1.11";')
wr(str(sw_path), eol(sw_raw, sw))

print("OK ENARM v1.11 parcheada:", tot_casos, "casos,", tot_r, "reactivos, F/M/D:", tot_dif, "A/B/C/D:", tot_corr)
