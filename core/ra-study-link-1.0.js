/* core/ra-study-link-1.0.js — Conector «Estudiar este tema» hacia Resident Study v1.0.
 * ES5 puro (var y function), sin red, sin localStorage, sin innerHTML ni diálogos nativos.
 */
(function (root) {
  "use strict";

  var VERSION = "1.0.0";
  var CATALOG = {
  "tyo": {
    "nombre": "Traumatología y Ortopedia",
    "corto": "TyO",
    "temas": [
      {
        "slug": "fractura-cadera",
        "titulo": "Fractura de cadera del adulto mayor",
        "kw": "Fractura de cadera del adulto mayor Trauma del adulto La fractura de cadera del adulto mayor es una urgencia ortopédica y geriátrica a la vez: tiene alta mortalidad y deja se"
      },
      {
        "slug": "fractura-radio-distal",
        "titulo": "Fractura distal de radio",
        "kw": "Fractura distal de radio Trauma del adulto La fractura distal de radio es de las fracturas más frecuentes del adulto. La decisión central es si el patrón es establ"
      },
      {
        "slug": "fracturas-expuestas",
        "titulo": "Fracturas expuestas",
        "kw": "Fracturas expuestas Trauma del adulto Una fractura expuesta es una urgencia ortopédica: el hueso comunica con el exterior y la contaminación bacteriana es la"
      },
      {
        "slug": "sindrome-compartimental",
        "titulo": "Síndrome compartimental agudo",
        "kw": "Síndrome compartimental agudo Trauma del adulto El síndrome compartimental agudo es el aumento de presión dentro de un compartimento osteofascial cerrado que reduce la"
      },
      {
        "slug": "politrauma-control-danos",
        "titulo": "Paciente politraumatizado: control de daños ortopédico",
        "kw": "Paciente politraumatizado: control de daños ortopédico Trauma del adulto En el paciente politraumatizado la prioridad es detener la hemorragia y restaurar la fisiología, no la anatomía. La orto"
      },
      {
        "slug": "luxacion-glenohumeral",
        "titulo": "Luxación glenohumeral anterior",
        "kw": "Luxación glenohumeral anterior Trauma del adulto El hombro es la articulación grande que se luxa con más frecuencia, y la gran mayoría de las luxaciones son anteriores."
      },
      {
        "slug": "fracturas-pelvis",
        "titulo": "Fracturas del anillo pélvico",
        "kw": "Fracturas del anillo pélvico Trauma del adulto La fractura del anillo pélvico por alta energía es una causa de choque hemorrágico que mata en las primeras horas si no"
      },
      {
        "slug": "fractura-diafisaria-femur",
        "titulo": "Fractura diafisaria de fémur en el adulto",
        "kw": "Fractura diafisaria de fémur en el adulto Trauma del adulto La fractura diafisaria de fémur en el adulto joven casi siempre resulta de trauma de alta energía y conlleva pérdida san"
      },
      {
        "slug": "fractura-meseta-tibial",
        "titulo": "Fractura de meseta tibial",
        "kw": "Fractura de meseta tibial Trauma del adulto La fractura de meseta tibial es una fractura articular de la rodilla que va desde el hundimiento lateral por baja energí"
      },
      {
        "slug": "fractura-tobillo",
        "titulo": "Fractura de tobillo en el adulto",
        "kw": "Fractura de tobillo en el adulto Trauma del adulto La fractura de tobillo es una de las lesiones más frecuentes en urgencias traumatológicas. Su manejo correcto en la guar"
      },
      {
        "slug": "lesion-lca",
        "titulo": "Lesión del ligamento cruzado anterior",
        "kw": "Lesión del ligamento cruzado anterior Rodilla y columna La lesión del LCA suele ocurrir por un mecanismo sin contacto: desaceleración, cambio de dirección o aterrizaje con la r"
      },
      {
        "slug": "lumbalgia-hernia-discal",
        "titulo": "Lumbalgia y hernia discal lumbar",
        "kw": "Lumbalgia y hernia discal lumbar Rodilla y columna La mayoría de los episodios de lumbalgia son inespecíficos, mejoran en semanas y no requieren imagen. El trabajo del méd"
      },
      {
        "slug": "trauma-raquimedular-cervical",
        "titulo": "Trauma raquimedular cervical",
        "kw": "Trauma raquimedular cervical Rodilla y columna El trauma raquimedular cervical combina una lesión ósea o ligamentaria que puede ser inestable con una lesión neurológic"
      },
      {
        "slug": "osteoartrosis-rodilla",
        "titulo": "Osteoartrosis de rodilla",
        "kw": "Osteoartrosis de rodilla Rodilla y columna La osteoartrosis de rodilla es la artropatía crónica más común en la consulta ortopédica y de primer contacto, causada p"
      },
      {
        "slug": "artritis-septica-osteomielitis",
        "titulo": "Artritis séptica y osteomielitis",
        "kw": "Artritis séptica y osteomielitis Infección, ortopedia pediátrica y oncología La artritis séptica es una urgencia ortopédica: el cartílago se daña en horas y el tratamiento es drenaje articular más"
      },
      {
        "slug": "displasia-cadera",
        "titulo": "Displasia del desarrollo de la cadera",
        "kw": "Displasia del desarrollo de la cadera Infección, ortopedia pediátrica y oncología La displasia del desarrollo de la cadera (DDC) abarca desde acetábulo displásico hasta luxación franca. Se detecta por e"
      },
      {
        "slug": "tumor-oseo",
        "titulo": "Abordaje del tumor óseo",
        "kw": "Abordaje del tumor óseo Infección, ortopedia pediátrica y oncología Ante una lesión ósea, la edad y la localización son las dos claves del diagnóstico diferencial, y la radiografía simple"
      },
      {
        "slug": "fractura-supracondilea",
        "titulo": "Fractura supracondílea de húmero en niños",
        "kw": "Fractura supracondílea de húmero en niños Infección, ortopedia pediátrica y oncología Es la fractura del codo más frecuente en la infancia, típica entre los 5 y 7 años tras una caída con la mano extendida y"
      },
      {
        "slug": "epifisiolisis-femoral",
        "titulo": "Epifisiólisis femoral proximal",
        "kw": "Epifisiólisis femoral proximal Infección, ortopedia pediátrica y oncología La epifisiólisis femoral proximal es el desplazamiento de la metáfisis femoral respecto a la epífisis a través de la fis"
      },
      {
        "slug": "pie-equino-varo",
        "titulo": "Pie equino varo aducto congénito (método Ponseti)",
        "kw": "Pie equino varo aducto congénito (método Ponseti) Infección, ortopedia pediátrica y oncología El pie equino varo aducto congénito idiopático es una deformidad rígida y tridimensional del pie presente al nacer. El m"
      }
    ]
  },
  "mi": {
    "nombre": "Medicina Interna",
    "corto": "MI",
    "temas": [
      {
        "slug": "cetoacidosis-diabetica",
        "titulo": "Cetoacidosis diabética",
        "kw": "Cetoacidosis diabética Urgencias metabólicas, cardiovasculares e infecciosas La cetoacidosis diabética es una urgencia metabólica potencialmente letal definida por hiperglucemia (o antecedente de d"
      },
      {
        "slug": "sindrome-coronario-agudo",
        "titulo": "Síndrome coronario agudo",
        "kw": "Síndrome coronario agudo Urgencias metabólicas, cardiovasculares e infecciosas El síndrome coronario agudo abarca desde la angina inestable y el infarto sin elevación del segmento ST hasta el infarto"
      },
      {
        "slug": "sepsis-choque-septico",
        "titulo": "Sepsis y choque séptico",
        "kw": "Sepsis y choque séptico Urgencias metabólicas, cardiovasculares e infecciosas La sepsis es una disfunción orgánica que amenaza la vida causada por una respuesta desregulada del huésped frente a una"
      },
      {
        "slug": "lesion-renal-aguda",
        "titulo": "Lesión renal aguda",
        "kw": "Lesión renal aguda Urgencias metabólicas, cardiovasculares e infecciosas La lesión renal aguda se define por el deterioro brusco de la función renal manifestado por elevación de creatinina séri"
      },
      {
        "slug": "insuficiencia-cardiaca-aguda",
        "titulo": "Insuficiencia cardiaca aguda descompensada",
        "kw": "Insuficiencia cardiaca aguda descompensada Insuficiencia cardiaca, respiratoria, hepática y electrolitos La insuficiencia cardiaca aguda se presenta como aparición rápida o empeoramiento de síntomas y signos de congestión pul"
      },
      {
        "slug": "epoc-exacerbado-asma-grave",
        "titulo": "EPOC exacerbado y crisis asmática grave",
        "kw": "EPOC exacerbado y crisis asmática grave Insuficiencia cardiaca, respiratoria, hepática y electrolitos La exacerbación grave de EPOC y la crisis asmática grave comparten broncoconstricción aguda y riesgo de falla ventilator"
      },
      {
        "slug": "cirrosis-descompensada-encefalopatia",
        "titulo": "Cirrosis descompensada y encefalopatía hepática",
        "kw": "Cirrosis descompensada y encefalopatía hepática Insuficiencia cardiaca, respiratoria, hepática y electrolitos La descompensación aguda de la cirrosis hepática incluye ascitis, peritonitis bacteriana espontánea, encefalopatía hepát"
      },
      {
        "slug": "trastornos-sodio-potasio-guardia",
        "titulo": "Trastornos del sodio y del potasio en guardia",
        "kw": "Trastornos del sodio y del potasio en guardia Insuficiencia cardiaca, respiratoria, hepática y electrolitos Las alteraciones graves del sodio y del potasio figuran entre las urgencias metabólicas más frecuentes y con mayor riesg"
      },
      {
        "slug": "tromboembolia-pulmonar-aguda",
        "titulo": "Tromboembolia pulmonar aguda",
        "kw": "Tromboembolia pulmonar aguda Tromboembolia, neuroinfección y urgencias endocrinas La tromboembolia pulmonar aguda es la tercera urgencia cardiovascular más frecuente y una causa prevenible mayor de mort"
      },
      {
        "slug": "meningitis-bacteriana-encefalitis",
        "titulo": "Meningitis bacteriana aguda y encefalitis viral",
        "kw": "Meningitis bacteriana aguda y encefalitis viral Tromboembolia, neuroinfección y urgencias endocrinas La meningitis bacteriana aguda es una emergencia neurológica tiempo-dependiente cuya mortalidad y secuelas aumentan con"
      },
      {
        "slug": "estado-hiperosmolar-hiperglucemico",
        "titulo": "Estado hiperosmolar hiperglucémico",
        "kw": "Estado hiperosmolar hiperglucémico Tromboembolia, neuroinfección y urgencias endocrinas El estado hiperosmolar hiperglucémico cursa con hiperglucemia extrema, deshidratación grave e hiperosmolaridad plasmátic"
      },
      {
        "slug": "crisis-tiroidea-coma-mixedematoso",
        "titulo": "Tormenta tiroidea y coma mixedematoso",
        "kw": "Tormenta tiroidea y coma mixedematoso Tromboembolia, neuroinfección y urgencias endocrinas Las crisis tiroideas extremas representan dos caras opuestas de mortalidad alta si no se reconocen en urgencias: la torm"
      }
    ]
  },
  "cx": {
    "nombre": "Cirugía General",
    "corto": "Cx",
    "temas": [
      {
        "slug": "apendicitis-aguda",
        "titulo": "Apendicitis aguda",
        "kw": "Apendicitis aguda Abdomen agudo y guardia quirúrgica La apendicitis aguda es la urgencia quirúrgica abdominal más frecuente en guardia. El diagnóstico oportuno evita perfora"
      },
      {
        "slug": "colecistitis-aguda-litiasica",
        "titulo": "Colecistitis aguda litiásica",
        "kw": "Colecistitis aguda litiásica Abdomen agudo y guardia quirúrgica La colecistitis aguda litiásica es la inflamación aguda de la vesícula biliar causada en más del 90 % de los casos por o"
      },
      {
        "slug": "oclusion-intestinal",
        "titulo": "Oclusión intestinal",
        "kw": "Oclusión intestinal Abdomen agudo y guardia quirúrgica La oclusión intestinal mecánica es una causa frecuente de ingreso en guardia quirúrgica y exige distinguir con rapidez e"
      },
      {
        "slug": "pancreatitis-aguda",
        "titulo": "Pancreatitis aguda",
        "kw": "Pancreatitis aguda Abdomen agudo y guardia quirúrgica La pancreatitis aguda es una urgencia médico-quirúrgica cuya mortalidad depende del reconocimiento temprano de la falla"
      },
      {
        "slug": "hernia-inguinal-estrangulada",
        "titulo": "Hernia inguinal incarcerada y estrangulada",
        "kw": "Hernia inguinal incarcerada y estrangulada Hernias, sangrado digestivo, trauma y sepsis quirúrgica Las hernias de la región inguinocrural representan una de las causas más frecuentes de cirugía urgente y de oclusión int"
      },
      {
        "slug": "hemorragia-digestiva-alta-baja",
        "titulo": "Hemorragia digestiva alta y baja",
        "kw": "Hemorragia digestiva alta y baja Hernias, sangrado digestivo, trauma y sepsis quirúrgica La hemorragia digestiva es una urgencia médica y quirúrgica frecuente que se divide anatómicamente por el ángulo de Trei"
      },
      {
        "slug": "trauma-abdominal-cerrado-penetrante",
        "titulo": "Trauma abdominal cerrado y penetrante",
        "kw": "Trauma abdominal cerrado y penetrante Hernias, sangrado digestivo, trauma y sepsis quirúrgica El trauma abdominal es una causa mayor de muerte prevenible por hemorragia oculta o sepsis peritoneal tardía. El manejo"
      },
      {
        "slug": "infeccion-sitio-quirurgico-sepsis-abdominal",
        "titulo": "Infección de sitio quirúrgico y sepsis abdominal",
        "kw": "Infección de sitio quirúrgico y sepsis abdominal Hernias, sangrado digestivo, trauma y sepsis quirúrgica La infección de sitio quirúrgico (ISQ) y la sepsis abdominal posoperatoria constituyen las complicaciones infecciosas má"
      },
      {
        "slug": "diverticulitis-aguda-complicada",
        "titulo": "Diverticulitis aguda no complicada y complicada",
        "kw": "Diverticulitis aguda no complicada y complicada Coloproctología, vía biliar compleja y urgencias abdominales graves La enfermedad diverticular del colon izquierdo es una causa frecuente de abdomen agudo en adultos. El abordaje moderno a"
      },
      {
        "slug": "colangitis-aguda-coledocolitiasis",
        "titulo": "Colangitis aguda y coledocolitiasis",
        "kw": "Colangitis aguda y coledocolitiasis Coloproctología, vía biliar compleja y urgencias abdominales graves La colangitis aguda ocurre cuando coexiste obstrucción biliar (habitualmente coledocolitiasis) e infección ascendente de"
      },
      {
        "slug": "isquemia-mesenterica-aguda",
        "titulo": "Isquemia mesentérica aguda",
        "kw": "Isquemia mesentérica aguda Coloproctología, vía biliar compleja y urgencias abdominales graves La isquemia mesentérica aguda es una emergencia vascular abdominal con mortalidad superior al 50 % cuando el diagnóstico"
      },
      {
        "slug": "ulcera-peptica-perforada-peritonitis",
        "titulo": "Úlcera péptica perforada y peritonitis secundaria",
        "kw": "Úlcera péptica perforada y peritonitis secundaria Coloproctología, vía biliar compleja y urgencias abdominales graves La perforación de úlcera péptica genera peritonitis química inmediata que evoluciona en horas hacia peritonitis bacteria"
      }
    ]
  },
  "gyo": {
    "nombre": "Ginecología y Obstetricia",
    "corto": "GyO",
    "temas": [
      {
        "slug": "preeclampsia-eclampsia",
        "titulo": "Preeclampsia y eclampsia",
        "kw": "Preeclampsia y eclampsia Emergencias obstétricas y código mater Los trastornos hipertensivos del embarazo siguen siendo una de las principales causas de muerte materna en México y moti"
      },
      {
        "slug": "hemorragia-obstetrica-posparto",
        "titulo": "Hemorragia obstétrica posparto",
        "kw": "Hemorragia obstétrica posparto Emergencias obstétricas y código mater La hemorragia posparto es la primera causa de mortalidad materna prevenible en el mundo y una de las principales en Méxi"
      },
      {
        "slug": "embarazo-ectopico",
        "titulo": "Embarazo ectópico",
        "kw": "Embarazo ectópico Emergencias obstétricas y código mater El embarazo ectópico es la implantación del blastocisto fuera de la cavidad endometrial (más del 95 % en la trompa de Fa"
      },
      {
        "slug": "trabajo-parto-normal-partograma",
        "titulo": "Trabajo de parto normal y partograma",
        "kw": "Trabajo de parto normal y partograma Emergencias obstétricas y código mater La vigilancia respetuosa y basada en evidencia del trabajo de parto normal evita cesáreas innecesarias y detecta oportun"
      },
      {
        "slug": "amenaza-parto-pretermino-rpm",
        "titulo": "Amenaza de parto pretérmino y ruptura prematura de membranas",
        "kw": "Amenaza de parto pretérmino y ruptura prematura de membranas Patología obstétrica de guardia y urgencias ginecológicas El nacimiento pretérmino (antes de las 37.0 semanas de gestación) es la principal causa de morbimortalidad neonatal. En"
      },
      {
        "slug": "sepsis-puerperal-corioamnionitis",
        "titulo": "Corioamnionitis y sepsis puerperal",
        "kw": "Corioamnionitis y sepsis puerperal Patología obstétrica de guardia y urgencias ginecológicas La infección intraamniótica (corioamnionitis o «Triple I») y la sepsis puerperal son emergencias obstétricas mayores que"
      },
      {
        "slug": "hemorragia-uterina-anormal-aguda",
        "titulo": "Hemorragia uterina anormal aguda",
        "kw": "Hemorragia uterina anormal aguda Patología obstétrica de guardia y urgencias ginecológicas La hemorragia uterina anormal (HUA) aguda en mujeres en edad reproductiva no embarazadas se define como un episodio de s"
      },
      {
        "slug": "torsion-ovarica-epi-absceso-tuboovarico",
        "titulo": "Torsión ovárica, enfermedad pélvica inflamatoria y absceso tuboovárico",
        "kw": "Torsión ovárica, enfermedad pélvica inflamatoria y absceso tuboovárico Patología obstétrica de guardia y urgencias ginecológicas El dolor pélvico agudo en mujeres en edad reproductiva exige descartar primero embarazo ectópico y apendicitis aguda, y"
      },
      {
        "slug": "placenta-previa-desprendimiento-placenta",
        "titulo": "Hemorragia de la segunda mitad del embarazo (placenta previa y DPPNI)",
        "kw": "Hemorragia de la segunda mitad del embarazo (placenta previa y DPPNI) Hemorragia obstétrica, trastornos metabólicos y urgencias del parto Todo sangrado transvaginal en la segunda mitad del embarazo (> 20–22 semanas) obliga a descartar placenta previa con ult"
      },
      {
        "slug": "diabetes-gestacional-control-obstetrico",
        "titulo": "Diabetes gestacional y manejo obstétrico",
        "kw": "Diabetes gestacional y manejo obstétrico Hemorragia obstétrica, trastornos metabólicos y urgencias del parto La diabetes gestacional es la intolerancia a los carbohidratos diagnosticada durante el embarazo (habitualmente entre se"
      },
      {
        "slug": "aborto-espontaneo-enfermedad-trofoblastica",
        "titulo": "Pérdida gestacional del primer trimestre y enfermedad trofoblástica",
        "kw": "Pérdida gestacional del primer trimestre y enfermedad trofoblástica Hemorragia obstétrica, trastornos metabólicos y urgencias del parto El sangrado en el primer trimestre requiere diferenciar entre embarazo intrauterino viable, pérdida gestacional temprana"
      },
      {
        "slug": "distocia-hombros-parto-instrumentado",
        "titulo": "Distocia de hombros y parto vaginal instrumentado",
        "kw": "Distocia de hombros y parto vaginal instrumentado Hemorragia obstétrica, trastornos metabólicos y urgencias del parto La distocia de hombros es una urgencia obstétrica impredecible que requiere maniobras ordenadas, cronometraje estricto y"
      }
    ]
  },
  "pedi": {
    "nombre": "Pediatría",
    "corto": "Pedi",
    "temas": [
      {
        "slug": "deshidratacion-plan-abc",
        "titulo": "Deshidratación pediátrica y planes A, B y C",
        "kw": "Deshidratación pediátrica y planes A, B y C Urgencias pediátricas y reanimación inicial La enfermedad diarreica aguda sigue siendo una causa frecuente de consulta en urgencias pediátricas en México. La evalua"
      },
      {
        "slug": "bronquiolitis-aguda",
        "titulo": "Bronquiolitis aguda en el lactante",
        "kw": "Bronquiolitis aguda en el lactante Urgencias pediátricas y reanimación inicial La bronquiolitis aguda es la infección viral de vías respiratorias inferiores más común en menores de 2 años, habitualme"
      },
      {
        "slug": "crisis-convulsiva-febril-estatus",
        "titulo": "Crisis convulsiva febril y estatus epiléptico pediátrico",
        "kw": "Crisis convulsiva febril y estatus epiléptico pediátrico Urgencias pediátricas y reanimación inicial Las crisis febriles ocurren en niños de 6 meses a 5 años con fiebre sin infección del sistema nervioso central ni altera"
      },
      {
        "slug": "fiebre-sin-foco-lactante",
        "titulo": "Fiebre sin foco en el lactante menor",
        "kw": "Fiebre sin foco en el lactante menor Urgencias pediátricas y reanimación inicial La fiebre mayor o igual a 38.0 grados Celsius rectal sin foco infeccioso evidente en menores de 3 meses representa un re"
      },
      {
        "slug": "crisis-asmatica-pediatrica",
        "titulo": "Crisis asmática pediátrica en urgencias",
        "kw": "Crisis asmática pediátrica en urgencias Respiratorio, metabólico, choque y neonatal en urgencias La crisis asmática es una causa habitual de atención urgente en niños mayores de 2 años y adolescentes. Evaluar la grave"
      },
      {
        "slug": "cetoacidosis-diabetica-pediatrica",
        "titulo": "Cetoacidosis diabética pediátrica y prevención de edema cerebral",
        "kw": "Cetoacidosis diabética pediátrica y prevención de edema cerebral Respiratorio, metabólico, choque y neonatal en urgencias La cetoacidosis diabética es la urgencia endocrina más peligrosa en pediatría y una forma frecuente de debut de diabetes"
      },
      {
        "slug": "choque-septico-pediatrico-pals",
        "titulo": "Choque séptico pediátrico y reanimación PALS",
        "kw": "Choque séptico pediátrico y reanimación PALS Respiratorio, metabólico, choque y neonatal en urgencias El choque séptico pediátrico es una disfunción cardiovascular potencialmente mortal secundaria a infección grave. A dife"
      },
      {
        "slug": "ictericia-neonatal-hiperbilirrubinemia",
        "titulo": "Ictericia neonatal e hiperbilirrubinemia (guía AAP)",
        "kw": "Ictericia neonatal e hiperbilirrubinemia (guía AAP) Respiratorio, metabólico, choque y neonatal en urgencias La ictericia afecta a más de la mitad de los recién nacidos a término, siendo la mayoría de los casos fisiológica y beni"
      },
      {
        "slug": "enfermedad-kawasaki-pediatrica",
        "titulo": "Enfermedad de Kawasaki y prevención de aneurismas coronarios",
        "kw": "Enfermedad de Kawasaki y prevención de aneurismas coronarios Infecciones graves, inflamación sistémica y abdomen quirúrgico pediátrico La enfermedad de Kawasaki es una vasculitis aguda de vasos de mediano calibre y la principal causa de cardiopatía adquir"
      },
      {
        "slug": "meningitis-bacteriana-pediatrica",
        "titulo": "Meningitis bacteriana en pediatría",
        "kw": "Meningitis bacteriana en pediatría Infecciones graves, inflamación sistémica y abdomen quirúrgico pediátrico La etiología y el esquema antimicrobiano de la meningitis bacteriana pediátrica dependen críticamente de la edad del pac"
      },
      {
        "slug": "invaginacion-intestinal-estenosis-pilorica",
        "titulo": "Invaginación intestinal y estenosis hipertrófica del píloro",
        "kw": "Invaginación intestinal y estenosis hipertrófica del píloro Infecciones graves, inflamación sistémica y abdomen quirúrgico pediátrico La estenosis hipertrófica del píloro y la invaginación intestinal representan las dos urgencias obstructivas gastrointes"
      },
      {
        "slug": "neumonia-adquirida-comunidad-pediatrica",
        "titulo": "Neumonía adquirida en la comunidad en pediatría",
        "kw": "Neumonía adquirida en la comunidad en pediatría Infecciones graves, inflamación sistémica y abdomen quirúrgico pediátrico La neumonía adquirida en la comunidad sigue siendo una causa principal de hospitalización infantil. Su abordaje racional"
      }
    ]
  },
  "urg": {
    "nombre": "Urgencias Médico-Quirúrgicas",
    "corto": "Urg",
    "temas": [
      {
        "slug": "manejo-via-aerea-urgencias",
        "titulo": "Manejo de la vía aérea en urgencias",
        "kw": "Manejo de la vía aérea en urgencias Reanimación inicial y urgencias tiempo-dependientes El manejo de la vía aérea en urgencias se realiza con frecuencia en pacientes con estómago lleno, reserva fisiológica ag"
      },
      {
        "slug": "choque-hemorragico-atls",
        "titulo": "Choque hemorrágico y trauma (ATLS)",
        "kw": "Choque hemorrágico y trauma (ATLS) Reanimación inicial y urgencias tiempo-dependientes La hemorragia es la principal causa prevenible de muerte temprana en el paciente traumatizado. El manejo moderno según A"
      },
      {
        "slug": "evento-vascular-cerebral-isquemico",
        "titulo": "Evento vascular cerebral isquémico agudo",
        "kw": "Evento vascular cerebral isquémico agudo Reanimación inicial y urgencias tiempo-dependientes En el evento vascular cerebral isquémico agudo cada minuto de isquemia conlleva pérdida neuronal irreversible, por lo qu"
      },
      {
        "slug": "anafilaxia-urgencias",
        "titulo": "Anafilaxia en urgencias",
        "kw": "Anafilaxia en urgencias Reanimación inicial y urgencias tiempo-dependientes La anafilaxia es una reacción de hipersensibilidad sistémica grave, de inicio rápido y potencialmente mortal por obstruc"
      },
      {
        "slug": "intoxicaciones-agudas-toxindromes",
        "titulo": "Intoxicaciones agudas y toxíndromes en urgencias",
        "kw": "Intoxicaciones agudas y toxíndromes en urgencias Tóxico-metabólicas, arritmias y trauma de guardia El abordaje inicial del paciente intoxicado en urgencias prioriza estabilizar vía aérea, ventilación y circulación antes"
      },
      {
        "slug": "bradiarritmias-taquiarritmias-acls",
        "titulo": "Bradiarritmias y taquiarritmias en urgencias (ACLS)",
        "kw": "Bradiarritmias y taquiarritmias en urgencias (ACLS) Tóxico-metabólicas, arritmias y trauma de guardia El manejo de urgencia de cualquier arritmia con pulso gira alrededor de una primera pregunta clínica: ¿el paciente está"
      },
      {
        "slug": "trauma-toracico-urgencias",
        "titulo": "Trauma torácico de urgencia (ATLS)",
        "kw": "Trauma torácico de urgencia (ATLS) Tóxico-metabólicas, arritmias y trauma de guardia El trauma torácico ocasiona hipoxia, hipovolemia y choque obstructivo rápidamente fatales si no se resuelven durante la"
      },
      {
        "slug": "quemaduras-reanimacion-parkland",
        "titulo": "Quemaduras graves y reanimación hídrica",
        "kw": "Quemaduras graves y reanimación hídrica Tóxico-metabólicas, arritmias y trauma de guardia El paciente con quemaduras extensas requiere aseguramiento temprano de la vía aérea ante sospecha de lesión por inhalaci"
      }
    ]
  },
  "anest": {
    "nombre": "Anestesiología",
    "corto": "Anest",
    "temas": [
      {
        "slug": "valoracion-preanestesica-asa-ayuno",
        "titulo": "Valoración preanestésica, clasificación ASA y ayuno",
        "kw": "Valoración preanestésica, clasificación ASA y ayuno Valoración preanestésica, vía aérea y seguridad La valoración preanestésica es obligatoria en México conforme a la Norma Oficial Mexicana NOM-006-SSA3-2011 para estrati"
      },
      {
        "slug": "via-aerea-dificil-anestesia",
        "titulo": "Valoración y manejo de la vía aérea difícil",
        "kw": "Valoración y manejo de la vía aérea difícil Valoración preanestésica, vía aérea y seguridad La incapacidad para oxigenar y ventilar sigue siendo una de las principales causas de morbimortalidad anestésica preveni"
      },
      {
        "slug": "bloqueo-neuroaxial-espinal-epidural",
        "titulo": "Bloqueo neuroaxial: espinal, epidural y seguridad",
        "kw": "Bloqueo neuroaxial: espinal, epidural y seguridad Valoración preanestésica, vía aérea y seguridad Los bloqueos neuroaxiales (subaracnoideo o espinal y epidural) brindan anestesia y analgesia de alta calidad en cirugía"
      },
      {
        "slug": "toxicidad-anestesicos-locales-last",
        "titulo": "Toxicidad sistémica por anestésicos locales (LAST)",
        "kw": "Toxicidad sistémica por anestésicos locales (LAST) Valoración preanestésica, vía aérea y seguridad La toxicidad sistémica por anestésicos locales es una emergencia potencialmente mortal causada por inyección intravascul"
      },
      {
        "slug": "secuencia-rapida-induccion-anestesia",
        "titulo": "Inducción de secuencia rápida y prevención de broncoaspiración",
        "kw": "Inducción de secuencia rápida y prevención de broncoaspiración Inducción, líquidos, analgesia y crisis transoperatorias La inducción de secuencia rápida busca asegurar la tráquea con un tubo endotraqueal con globo en el menor tiempo posible"
      },
      {
        "slug": "hipertermia-maligna-crisis-quirofano",
        "titulo": "Hipertermia maligna: crisis en quirófano y dantroleno",
        "kw": "Hipertermia maligna: crisis en quirófano y dantroleno Inducción, líquidos, analgesia y crisis transoperatorias La hipertermia maligna es una crisis farmacogenética fulminante del músculo esquelético desencadenada por anestésicos vo"
      },
      {
        "slug": "manejo-liquidos-transfusion-perioperatoria",
        "titulo": "Manejo de líquidos, EBV/ABL y transfusión perioperatoria",
        "kw": "Manejo de líquidos, EBV/ABL y transfusión perioperatoria Inducción, líquidos, analgesia y crisis transoperatorias El manejo racional de líquidos y hemoderivados en quirófano busca mantener la perfusión tisular sin provocar sobrecarga"
      },
      {
        "slug": "analgesia-multimodal-dolor-posoperatorio",
        "titulo": "Analgesia multimodal y seguridad en dolor posoperatorio",
        "kw": "Analgesia multimodal y seguridad en dolor posoperatorio Inducción, líquidos, analgesia y crisis transoperatorias La analgesia multimodal combina fármacos analgésicos con mecanismos de acción diferentes y técnicas regionales o de infi"
      }
    ]
  },
  "mg": {
    "nombre": "Medicina General y Primer Contacto",
    "corto": "MG",
    "temas": [
      {
        "slug": "hipertension-arterial-primer-contacto",
        "titulo": "Hipertensión arterial sistémica en primer contacto",
        "kw": "Hipertensión arterial sistémica en primer contacto Crónicos y consulta de primer contacto La hipertensión arterial sistémica es uno de los principales motivos de consulta de primer contacto y el factor de riesg"
      },
      {
        "slug": "diabetes-mellitus-tipo-2-control",
        "titulo": "Diabetes mellitus tipo 2: diagnóstico y control integral",
        "kw": "Diabetes mellitus tipo 2: diagnóstico y control integral Crónicos y consulta de primer contacto La diabetes mellitus tipo 2 requiere un manejo integral que va más allá de reducir la glucosa: busca prevenir eventos ca"
      },
      {
        "slug": "infeccion-vias-urinarias-adulto",
        "titulo": "Infección de vías urinarias en el adulto",
        "kw": "Infección de vías urinarias en el adulto Crónicos y consulta de primer contacto La infección de vías urinarias es una de las causas más frecuentes de prescripción de antibióticos en medicina general."
      },
      {
        "slug": "neumonia-adquirida-comunidad",
        "titulo": "Neumonía adquirida en la comunidad en el adulto",
        "kw": "Neumonía adquirida en la comunidad en el adulto Crónicos y consulta de primer contacto La neumonía adquirida en la comunidad es una infección aguda del parénquima pulmonar fuera del hospital que puede ir des"
      },
      {
        "slug": "dislipidemia-riesgo-cardiovascular-primer-contacto",
        "titulo": "Dislipidemia y riesgo cardiovascular en primer contacto",
        "kw": "Dislipidemia y riesgo cardiovascular en primer contacto Síndromes frecuentes de primer contacto y prevención El manejo de las dislipidemias en primer contacto no trata un número aislado del perfil de lípidos, sino el riesgo cardi"
      },
      {
        "slug": "lumbalgia-mecanica-banderas-rojas-primer-contacto",
        "titulo": "Lumbalgia mecánica y banderas rojas en primer contacto",
        "kw": "Lumbalgia mecánica y banderas rojas en primer contacto Síndromes frecuentes de primer contacto y prevención La lumbalgia aguda es uno de los motivos más frecuentes de consulta en medicina general y en la gran mayoría de los caso"
      },
      {
        "slug": "depresion-ansiedad-primer-contacto",
        "titulo": "Depresión mayor y trastorno de ansiedad generalizada en primer contacto",
        "kw": "Depresión mayor y trastorno de ansiedad generalizada en primer contacto Síndromes frecuentes de primer contacto y prevención La depresión mayor y el trastorno de ansiedad generalizada son sumamente frecuentes en la consulta de primer contacto y"
      },
      {
        "slug": "enfermedad-renal-cronica-tamizaje-primer-contacto",
        "titulo": "Enfermedad renal crónica: tamizaje y nefroprotección en primer contacto",
        "kw": "Enfermedad renal crónica: tamizaje y nefroprotección en primer contacto Síndromes frecuentes de primer contacto y prevención La enfermedad renal crónica suele avanzar de forma silenciosa hasta etapas cercanas a la diálisis si no se busca intenci"
      }
    ]
  },
  "psiq": {
    "nombre": "Psiquiatría",
    "corto": "Psiq",
    "temas": [
      {
        "slug": "riesgo-suicida-urgencias",
        "titulo": "Evaluación y manejo del riesgo suicida en urgencias",
        "kw": "Evaluación y manejo del riesgo suicida en urgencias Urgencias psiquiátricas y evaluación inicial La valoración del paciente con ideación o intento suicida en urgencias y primer contacto exige priorizar primero la esta"
      },
      {
        "slug": "agitacion-psicomotriz-psicosis",
        "titulo": "Agitación psicomotriz y psicosis aguda en urgencias",
        "kw": "Agitación psicomotriz y psicosis aguda en urgencias Urgencias psiquiátricas y evaluación inicial La agitación psicomotriz es una urgencia conductual potencialmente peligrosa tanto para el paciente como para el persona"
      },
      {
        "slug": "delirium-urgencias-psiquiatria",
        "titulo": "Delirium (síndrome confusional agudo) en urgencias",
        "kw": "Delirium (síndrome confusional agudo) en urgencias Urgencias psiquiátricas y evaluación inicial El delirium es una falla cerebral aguda caracterizada por alteración de la atención y la conciencia de inicio súbito y c"
      },
      {
        "slug": "sindrome-abstinencia-alcohol",
        "titulo": "Síndrome de abstinencia alcohólica y delirium tremens",
        "kw": "Síndrome de abstinencia alcohólica y delirium tremens Urgencias psiquiátricas y evaluación inicial El síndrome de abstinencia alcohólica ocurre al reducir o suspender bruscamente el consumo crónico de alcohol, generando"
      }
    ]
  },
  "geri": {
    "nombre": "Geriatría",
    "corto": "Geri",
    "temas": [
      {
        "slug": "valoracion-geriatrica-integral",
        "titulo": "Valoración geriátrica integral en urgencias y consulta",
        "kw": "Valoración geriátrica integral en urgencias y consulta Valoración geriátrica integral y síndromes de guardia La valoración geriátrica integral es un proceso diagnóstico multidimensional e interdisciplinario diseñado para identifi"
      },
      {
        "slug": "fragilidad-sarcopenia-adulto-mayor",
        "titulo": "Fragilidad y sarcopenia en el adulto mayor",
        "kw": "Fragilidad y sarcopenia en el adulto mayor Valoración geriátrica integral y síndromes de guardia La fragilidad es un síndrome clínico caracterizado por disminución de la reserva fisiológica multisistémica que vuelve a"
      },
      {
        "slug": "caidas-fractura-prevencion-geriatria",
        "titulo": "Caídas en el adulto mayor y prevención de fracturas",
        "kw": "Caídas en el adulto mayor y prevención de fracturas Valoración geriátrica integral y síndromes de guardia Una caída en el adulto mayor rara vez es un «simple tropiezo»: suele ser la expresión de múltiples factores intrínsecos"
      },
      {
        "slug": "polifarmacia-criterios-beers-stopp",
        "titulo": "Polifarmacia, criterios de Beers y STOPP/START",
        "kw": "Polifarmacia, criterios de Beers y STOPP/START Valoración geriátrica integral y síndromes de guardia La polifarmacia —habitualmente definida como el uso concurrente de 5 o más fármacos— aumenta exponencialmente las intera"
      }
    ]
  },
  "uci": {
    "nombre": "Medicina Crítica / UCI",
    "corto": "UCI",
    "temas": [
      {
        "slug": "ventilacion-mecanica-protectora-sdra",
        "titulo": "Ventilación mecánica protectora y SDRA",
        "kw": "Ventilación mecánica protectora y SDRA Soporte vital avanzado, ventilación y choque en UCI El síndrome de dificultad respiratoria aguda (SDRA) es una lesión pulmonar inflamatoria aguda con edema alveolar no card"
      },
      {
        "slug": "vasopresores-inotropicos-choque",
        "titulo": "Vasopresores e inotrópicos en estado de choque",
        "kw": "Vasopresores e inotrópicos en estado de choque Soporte vital avanzado, ventilación y choque en UCI La elección de fármacos vasoactivos en la unidad de cuidados intensivos exige identificar primero el perfil fisiopatológ"
      },
      {
        "slug": "sedoanalgesia-delirium-uci",
        "titulo": "Sedoanalgesia y delirium en UCI",
        "kw": "Sedoanalgesia y delirium en UCI Soporte vital avanzado, ventilación y choque en UCI En la unidad de cuidados intensivos la estrategia estándar es analgesia primero y sedación ligera (objetivo RASS -2 a 0)"
      },
      {
        "slug": "trastornos-acido-base-gasometria",
        "titulo": "Trastornos ácido-base y lectura de gasometría",
        "kw": "Trastornos ácido-base y lectura de gasometría Soporte vital avanzado, ventilación y choque en UCI La interpretación sistemática de la gasometría arterial permite diagnosticar trastornos ácido-base simples y mixtos que"
      }
    ]
  },
  "oftalmo": {
    "nombre": "Oftalmología",
    "corto": "Oftalmo",
    "temas": [
      {
        "slug": "ojo-rojo-diagnostico-diferencial",
        "titulo": "Ojo rojo y diagnóstico diferencial en guardia",
        "kw": "Ojo rojo y diagnóstico diferencial en guardia Urgencias oftalmológicas y ojo rojo en guardia El ojo rojo es uno de los motivos de consulta más frecuentes en urgencias y primer contacto. La tarea esencial del resid"
      },
      {
        "slug": "glaucoma-agudo-angulo-cerrado",
        "titulo": "Glaucoma agudo de ángulo cerrado",
        "kw": "Glaucoma agudo de ángulo cerrado Urgencias oftalmológicas y ojo rojo en guardia El glaucoma agudo primario por cierre angular es una emergencia oftalmológica causada por bloqueo pupilar súbito que imp"
      },
      {
        "slug": "trauma-ocular-quemadura-quimica",
        "titulo": "Trauma ocular y quemadura química",
        "kw": "Trauma ocular y quemadura química Urgencias oftalmológicas y ojo rojo en guardia El trauma ocular y las quemaduras químicas son emergencias frecuentes en el entorno laboral y doméstico que pueden ocasi"
      },
      {
        "slug": "perdida-subita-agudeza-visual",
        "titulo": "Pérdida súbita de la agudeza visual",
        "kw": "Pérdida súbita de la agudeza visual Urgencias oftalmológicas y ojo rojo en guardia La pérdida súbita de la agudeza visual no dolorosa o con dolor leve suele corresponder a una urgencia neurovascular o re"
      }
    ]
  },
  "orl": {
    "nombre": "Otorrinolaringología",
    "corto": "ORL",
    "temas": [
      {
        "slug": "epistaxis-anterior-posterior",
        "titulo": "Epistaxis anterior y posterior",
        "kw": "Epistaxis anterior y posterior Urgencias de cabeza, cuello, oído y vía aérea superior La epistaxis es una de las urgencias otorrinolaringológicas más comunes en todos los niveles de atención. Alrededor del"
      },
      {
        "slug": "vertigo-periferico-central-hints",
        "titulo": "Vértigo agudo: periférico frente a central y protocolo HINTS",
        "kw": "Vértigo agudo: periférico frente a central y protocolo HINTS Urgencias de cabeza, cuello, oído y vía aérea superior El mareo y el vértigo en urgencias obligan a distinguir de inmediato las causas vestibulares periféricas benignas (vérti"
      },
      {
        "slug": "otitis-media-externa-complicaciones",
        "titulo": "Otitis media, otitis externa y complicaciones",
        "kw": "Otitis media, otitis externa y complicaciones Urgencias de cabeza, cuello, oído y vía aérea superior La otalgia es un motivo frecuente en urgencias pediátricas y de adultos. Diferenciar en la exploración clínica la otitis"
      },
      {
        "slug": "absceso-periamigdalino-infecciones-cuello",
        "titulo": "Absceso periamigdalino e infecciones profundas de cuello",
        "kw": "Absceso periamigdalino e infecciones profundas de cuello Urgencias de cabeza, cuello, oído y vía aérea superior El absceso periamigdalino es la infección profunda de cabeza y cuello más frecuente en adolescentes y adultos jóvenes, m"
      }
    ]
  },
  "derma": {
    "nombre": "Dermatología",
    "corto": "Derma",
    "temas": [
      {
        "slug": "reacciones-adversas-cutaneas-graves-ssj-net",
        "titulo": "Reacciones adversas cutáneas graves: SJS, NET y DRESS",
        "kw": "Reacciones adversas cutáneas graves: SJS, NET y DRESS Urgencias dermatológicas y dermatosis frecuentes El síndrome de Stevens-Johnson y la necrólisis epidérmica tóxica forman un espectro continuo de toxicodermia grave con n"
      },
      {
        "slug": "infecciones-piel-tejidos-blandos-celulitis-fascitis",
        "titulo": "Infecciones de piel y tejidos blandos: celulitis y fascitis necrosante",
        "kw": "Infecciones de piel y tejidos blandos: celulitis y fascitis necrosante Urgencias dermatológicas y dermatosis frecuentes Las infecciones de piel y tejidos blandos abarcan desde cuadros superficiales ambulatorios como erisipela, impétigo y ce"
      },
      {
        "slug": "urticaria-angioedema-dermatologia",
        "titulo": "Urticaria, angioedema y reconocimiento de anafilaxia",
        "kw": "Urticaria, angioedema y reconocimiento de anafilaxia Urgencias dermatológicas y dermatosis frecuentes La urticaria se caracteriza por habones pruriginosos evanescentes, angioedema o ambos, y requiere distinguir de inmediat"
      },
      {
        "slug": "dermatitis-atopica-contacto-esteroides",
        "titulo": "Dermatitis atópica, dermatitis de contacto y uso seguro de esteroides tópicos",
        "kw": "Dermatitis atópica, dermatitis de contacto y uso seguro de esteroides tópicos Urgencias dermatológicas y dermatosis frecuentes La dermatitis atópica y la dermatitis de contacto representan motivos diarios de consulta en primer contacto y dermatolo"
      }
    ]
  },
  "radio": {
    "nombre": "Imagenología y Radiología",
    "corto": "Radio",
    "temas": [
      {
        "slug": "radiografia-torax-lectura-sistematica",
        "titulo": "Radiografía de tórax: lectura sistemática y urgencias",
        "kw": "Radiografía de tórax: lectura sistemática y urgencias Lectura sistemática de guardia y seguridad radiológica La radiografía de tórax es el estudio de imagen más solicitado en guardias de urgencias, medicina interna y terapia inte"
      },
      {
        "slug": "tomografia-craneo-trauma-evc",
        "titulo": "Tomografía de cráneo en trauma y EVC agudo",
        "kw": "Tomografía de cráneo en trauma y EVC agudo Lectura sistemática de guardia y seguridad radiológica La tomografía computarizada simple de cráneo es el estudio inicial de elección en traumatismo craneoencefálico moderado-"
      },
      {
        "slug": "ultrasonido-fast-efast-urgencias",
        "titulo": "Ultrasonido FAST y eFAST en urgencias",
        "kw": "Ultrasonido FAST y eFAST en urgencias Lectura sistemática de guardia y seguridad radiológica El ultrasonido extendido en trauma (eFAST) permite detectar en menos de 3 a 5 minutos líquido libre intraperitoneal, hem"
      },
      {
        "slug": "medios-contraste-seguridad-nefroproteccion",
        "titulo": "Medios de contraste: seguridad y nefroprotección",
        "kw": "Medios de contraste: seguridad y nefroprotección Lectura sistemática de guardia y seguridad radiológica El uso seguro de medios de contraste yodados y basados en gadolinio exige distinguir mitos clínicos frecuentes de los ri"
      }
    ]
  }
};

  function hasOwn(obj, key) {
    return !!obj && Object.prototype.hasOwnProperty.call(obj, key);
  }

  function norm(s) {
    var txt = String(s === null || s === undefined ? "" : s).toLowerCase();
    var map = [
      [/[áàäâ]/g, "a"],
      [/[éèëê]/g, "e"],
      [/[íìïî]/g, "i"],
      [/[óòöô]/g, "o"],
      [/[úùüû]/g, "u"],
      [/ñ/g, "n"]
    ];
    var i;
    if (typeof txt.normalize === "function") {
      try { txt = txt.normalize("NFD").replace(/[\u0300-\u036f]/g, ""); } catch (e) {}
    }
    for (i = 0; i < map.length; i++) txt = txt.replace(map[i][0], map[i][1]);
    return txt.replace(/[^a-z0-9]+/g, " ").replace(/^\s+|\s+$/g, "");
  }

  function getModule(appId) {
    return typeof appId === "string" && hasOwn(CATALOG, appId) ? CATALOG[appId] : null;
  }

  function getTopics(appId) {
    var mod = getModule(appId);
    return mod && Array.isArray(mod.temas) ? mod.temas.slice() : [];
  }

  function findTopic(appId, slug) {
    var temas = getTopics(appId);
    var i;
    if (typeof slug !== "string" || !/^[a-z0-9-]+$/.test(slug)) return null;
    for (i = 0; i < temas.length; i++) {
      if (temas[i].slug === slug) return temas[i];
    }
    return null;
  }

  function buildHref(appId, slug) {
    if (!getModule(appId)) return "";
    if (slug && findTopic(appId, slug)) {
      return "../study/#mod=" + appId + "&tema=" + slug;
    }
    return "../study/#mod=" + appId;
  }

  function matchContext(appId, hintText) {
    var temas = getTopics(appId);
    var q = norm(hintText);
    var tokens, i, j, best, bestScore, score, hay, slugNorm;
    if (!temas.length) return null;
    if (!q) return temas[0];
    tokens = q.split(/\s+/);
    best = temas[0];
    bestScore = -1;
    for (i = 0; i < temas.length; i++) {
      score = 0;
      slugNorm = norm(temas[i].slug);
      hay = norm(temas[i].titulo + " " + temas[i].kw + " " + slugNorm);
      for (j = 0; j < tokens.length; j++) {
        if (tokens[j].length < 3) continue;
        if (tokens[j] === "agua" || tokens[j] === "aguda" || tokens[j] === "agudo" || tokens[j] === "sindrome" || tokens[j] === "adulto" || tokens[j] === "paciente" || tokens[j] === "manejo") {
          if (hay.indexOf(tokens[j]) !== -1) score += 1;
          continue;
        }
        if (slugNorm.indexOf(tokens[j]) !== -1) score += 5;
        else if (norm(temas[i].titulo).indexOf(tokens[j]) !== -1) score += 4;
        else if (hay.indexOf(tokens[j]) !== -1) score += 2;
      }
      if (score > bestScore) {
        bestScore = score;
        best = temas[i];
      }
    }
    return best;
  }

  function el(tag, cls, txt) {
    var node = document.createElement(tag);
    if (cls) node.className = cls;
    if (txt !== undefined && txt !== null) node.textContent = String(txt);
    return node;
  }

  function mount(opts) {
    var cfg = opts || {};
    var host = cfg.host;
    var appId = String(cfg.app || "");
    var mod = getModule(appId);
    var wrap, btnOpen, modalBg, modal, hd, hdCopy, hdTitle, hdSub, btnClose, bodyBox, sugBox, sugTitle, sugLink, filterIn, listBox, ft, linkAll;
    if (!host || !mod || typeof document === "undefined") return null;

    function currentHint() {
      try {
        return typeof cfg.getContext === "function" ? String(cfg.getContext() || "") : "";
      } catch (e) {
        return "";
      }
    }

    function currentSuggested() {
      return matchContext(appId, currentHint()) || mod.temas[0] || null;
    }

    function renderList(qText) {
      var q = norm(qText);
      var temas = getTopics(appId);
      var i, t, a, count = 0;
      listBox.textContent = "";
      for (i = 0; i < temas.length; i++) {
        t = temas[i];
        if (q && norm(t.titulo + " " + t.kw + " " + t.slug).indexOf(q) === -1) continue;
        a = el("a", "rasl-item", t.titulo);
        a.href = buildHref(appId, t.slug);
        listBox.appendChild(a);
        count++;
      }
      if (!count) {
        listBox.appendChild(el("div", "rasl-sub", "Sin coincidencias en " + mod.corto + "."));
      }
    }

    function refreshSuggested() {
      var t = currentSuggested();
      if (!t) return;
      sugLink.textContent = t.titulo;
      sugLink.href = buildHref(appId, t.slug);
    }

    function open() {
      refreshSuggested();
      filterIn.value = "";
      renderList("");
      modalBg.classList.add("open");
    }

    function close() {
      modalBg.classList.remove("open");
    }

    host.textContent = "";
    wrap = el("div", "rasl-wrap");
    btnOpen = el("button", "rasl-launch", "Estudiar este tema");
    btnOpen.type = "button";
    btnOpen.id = "btn-ra-study-open";
    wrap.appendChild(btnOpen);
    host.appendChild(wrap);

    modalBg = document.getElementById("ra-study-modal");
    if (modalBg && modalBg.parentNode) modalBg.parentNode.removeChild(modalBg);

    modalBg = el("div", "rasl-bg no-print");
    modalBg.id = "ra-study-modal";
    modal = el("div", "rasl-modal");
    modal.setAttribute("role", "dialog");
    modal.setAttribute("aria-modal", "true");
    modal.setAttribute("aria-labelledby", "ra-study-title");

    hd = el("div", "rasl-hd");
    hdCopy = el("div", "");
    hdTitle = el("h3", "", "Resident Study · " + mod.nombre);
    hdTitle.id = "ra-study-title";
    hdSub = el("div", "rasl-sub", mod.temas.length + " temas offline en Resident Study v1.0");
    hdCopy.appendChild(hdTitle);
    hdCopy.appendChild(hdSub);
    btnClose = el("button", "rasl-close", "×");
    btnClose.type = "button";
    btnClose.id = "btn-ra-study-close";
    btnClose.setAttribute("aria-label", "Cerrar selector de estudio");
    hd.appendChild(hdCopy);
    hd.appendChild(btnClose);

    bodyBox = el("div", "rasl-body");
    sugBox = el("div", "rasl-sug");
    sugTitle = el("div", "rasl-sug-lbl", "Sugerido para tu consulta actual");
    sugLink = el("a", "rasl-sug-link", mod.temas[0].titulo);
    sugLink.id = "ra-study-suggested-link";
    sugLink.href = buildHref(appId, mod.temas[0].slug);
    sugBox.appendChild(sugTitle);
    sugBox.appendChild(sugLink);

    filterIn = el("input", "rasl-filter");
    filterIn.type = "search";
    filterIn.id = "ra-study-filter";
    filterIn.placeholder = "Filtrar tema de " + mod.corto + "...";
    filterIn.setAttribute("aria-label", "Filtrar temas de estudio");

    listBox = el("div", "rasl-list");
    listBox.id = "ra-study-list";

    bodyBox.appendChild(sugBox);
    bodyBox.appendChild(filterIn);
    bodyBox.appendChild(listBox);

    ft = el("div", "rasl-ft");
    linkAll = el("a", "rasl-all", "Ver todo el temario de " + mod.corto);
    linkAll.href = buildHref(appId);
    ft.appendChild(linkAll);

    modal.appendChild(hd);
    modal.appendChild(bodyBox);
    modal.appendChild(ft);
    modalBg.appendChild(modal);
    document.body.appendChild(modalBg);

    btnOpen.addEventListener("click", open);
    btnClose.addEventListener("click", close);
    modalBg.addEventListener("click", function (e) { if (e.target === modalBg) close(); });
    filterIn.addEventListener("input", function () { renderList(filterIn.value); });

    refreshSuggested();
    return {
      open: open,
      close: close,
      getSuggestedHref: function () {
        var t = currentSuggested();
        return t ? buildHref(appId, t.slug) : buildHref(appId);
      }
    };
  }

  function selfTest() {
    var mods = Object.keys(CATALOG);
    var total = 0, i;
    var results = [];
    function check(name, fn) {
      var ok = false;
      try { ok = !!fn(); } catch (e) { ok = false; }
      results.push({ name: name, pass: ok });
    }
    for (i = 0; i < mods.length; i++) total += CATALOG[mods[i]].temas.length;
    check("01. CATALOG contiene 15 módulos y 120 temas", function () { return mods.length === 15 && total === 120; });
    check("02. buildHref genera enlaces seguros ../study/#mod=&tema=", function () {
      return buildHref("tyo", "fractura-cadera") === "../study/#mod=tyo&tema=fractura-cadera" &&
        buildHref("mi", "cetoacidosis-diabetica") === "../study/#mod=mi&tema=cetoacidosis-diabetica";
    });
    check("03. buildHref rechaza constructor, __proto__ y módulo cruzado", function () {
      return buildHref("constructor", "fractura-cadera") === "" &&
        buildHref("tyo", "__proto__") === "../study/#mod=tyo" &&
        buildHref("tyo", "cetoacidosis-diabetica") === "../study/#mod=tyo";
    });
    check("04. matchContext TyO acierta síndrome compartimental", function () {
      return matchContext("tyo", "Síndrome compartimental agudo").slug === "sindrome-compartimental";
    });
    check("05. matchContext MG acierta hipertensión arterial", function () {
      return matchContext("mg", "Hipertensión arterial crónica").slug === "hipertension-arterial-primer-contacto";
    });
    check("06. matchContext MI acierta cetoacidosis diabética", function () {
      return matchContext("mi", "Cetoacidosis diabética e insulina").slug === "cetoacidosis-diabetica";
    });
    check("07. matchContext Cx acierta apendicitis aguda", function () {
      return matchContext("cx", "Apendicitis aguda Alvarado").slug === "apendicitis-aguda";
    });
    check("08. getTopics retorna copia defensiva", function () {
      var a = getTopics("tyo");
      a.pop();
      return getTopics("tyo").length === 20;
    });
    return results;
  }

  root.RAStudyLink = {
    version: VERSION,
    CATALOG: CATALOG,
    getTopics: getTopics,
    buildHref: buildHref,
    matchContext: matchContext,
    mount: mount,
    selfTest: selfTest
  };
})(typeof window !== "undefined" ? window : globalThis);
