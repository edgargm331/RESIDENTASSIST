import asyncio
import copy
import ctypes
import hashlib
import json
import os
import pathlib
import re
import subprocess
import sys
import time
import wave

rdir = pathlib.Path(os.environ['TEMP']) / 'ra-pdf_tools'
p = rdir / 'edicion' / 'galeria'
dv = rdir / 'voces'
audio = dv / 'narraciones_v4'
audio.mkdir(parents=True, exist_ok=True)

for _extra in (str(dv / 'lib'), str(dv / 'runtime'), str(rdir)):
    if _extra not in sys.path:
        sys.path.insert(0, _extra)

import imageio_ffmpeg
import numpy as np
import soundfile as sf

ff = imageio_ffmpeg.get_ffmpeg_exe()

_PRON = {
    'Galeazzi': 'Galeátsi',
    'Monteggia': 'Montéyia',
    'Rockwood': 'Rócud',
    'Frykman': 'Fríkman',
    'Daniels': 'Dániels',
    'Phalen': 'Fálen',
    'Lachman': 'Lájman',
    'Salter': 'Sálter',
    'Mason': 'Méison',
    'Johnston': 'Yónston',
    'Essex-Lopresti': 'Ésex Loprésti',
    'Lafontaine': 'Lafontén',
    'Colles': 'Cóles',
    'Smith': 'Esmit',
    'Jones': 'Youns',
    'Weber': 'Véber',
    'Kocher': 'Kójer',
    'Kanavel': 'Kanável',
    'Henry': 'Jénri',
    'Barton': 'Bárton',
    'Lisfranc': 'Lisfránc',
    'Ottawa': 'Ótawa',
    'Young': 'Yung',
    'Dupuytren': 'Dupuitrén',
    'Lauge-Hansen': 'Láugue Jánsen',
    'Böhler': 'Béler',
    'Neer': 'Nir',
    'Kirschner': 'Kirshner',
    'Schanz': 'Shants',
    'Küntscher': 'Kuntcher',
    'FADIR': 'fadir',
    'FABER': 'fáber',
    'RUST': 'rust',
    'NICE': 'Nais',
    'FAST': 'fast',
    'ATLS': 'a te ele ese',
    'AAOS': 'academia americana de cirugía ortopédica',
    'BOAST': 'boast',
    'MRC': 'eme erre ce',
    'NOM-004': 'norma oficial mexicana cero cero cuatro',
    'NOM-007': 'norma oficial mexicana cero cero siete',
    'NOM': 'norma oficial mexicana',
    'CDC': 'ce de ce',
    'VIH': 've i hache',
    'RM': 'resonancia magnética',
    'RMN': 'resonancia magnética',
    'TC': 'tomografía',
    'TAC': 'tomografía',
    'USG': 'ultrasonido',
    'AP': 'a pe',
    'AO/OTA': 'a o, o te a',
    'AO': 'a o',
    'OTA': 'o te a',
    'R1': 'erre uno',
    'R2': 'erre dos',
    'R3': 'erre tres',
    'R4': 'erre cuatro',
    'T1': 'te uno',
    'T2': 'te dos',
    'DP': 'densidad protónica',
    'mmHg': 'milímetros de mercurio',
    'mm²': 'milímetros cuadrados',
    'mm': 'milímetros',
    'cm': 'centímetros',
    'kg': 'kilogramos',
    'GPa': 'gigapascales',
    'MPa': 'megapascales',
    'N/mm': 'newtons por milímetro',
    'IIIC': 'tres ce',
    'IIIB': 'tres be',
    'IIIA': 'tres a',
    'VIII': 'ocho',
    'VII': 'siete',
    'VI': 'seis',
    'IV': 'cuatro',
    'III': 'tres',
    'II': 'dos',
    'V': 'cinco',
    'I': 'uno',
    'EVA': 'eva',
    'TIG': 'inmunoglobulina antitetánica',
    'TVP': 'trombosis venosa profunda',
    'TEP': 'tromboembolia pulmonar',
    'INR': 'i ene erre',
    'TTPa': 'tiempo de tromboplastina parcial activada',
    'PCR': 'proteína ce reactiva',
    'VSG': 'velocidad de sedimentación globular',
    'ITB': 'índice tobillo brazo',
    'DRUJ': 'articulación radiocubital distal',
    'MCP': 'metacarpofalángicas',
    'DIP': 'interfalángica distal',
    'IAMCEST': 'infarto con elevación del segmento ese te',
    'IAMSEST': 'infarto sin elevación del segmento ese te',
    'FEVI': 'fracción de eyección del ventrículo izquierdo',
    'ICFEr': 'insuficiencia cardiaca con fracción de eyección reducida',
    'ICFEp': 'insuficiencia cardiaca con fracción de eyección preservada',
    'ECG': 'electrocardiograma',
    'EKG': 'electrocardiograma',
    'CHA2DS2-VASc': 'chads vasc',
    'CHA₂DS₂-VASc': 'chads vasc',
    'HAS-BLED': 'jas bled',
    'RCRI': 'índice de riesgo cardiaco revisado',
    'CURB-65': 'curb sesenta y cinco',
    'PSI': 'índice de severidad de neumonía',
    'GINA': 'gina',
    'GOLD': 'gold',
    'EPOC': 'epoc',
    'VMNI': 'ventilación mecánica no invasiva',
    'CNAF': 'cánula nasal de alto flujo',
    'TAES': 'tratamiento acortado estrictamente supervisado',
    'DOTS': 'dots',
    'DM2': 'diabetes mellitus tipo dos',
    'HbA1c': 'hemoglobina glucosilada',
    'iSGLT2': 'inhibidores de ese ge ele te dos',
    'aGLP-1': 'agonistas de ge ele pe uno',
    'IECA': 'ieca',
    'ARA-II': 'ara dos',
    'ARNI': 'arni',
    'CAD': 'cetoacidosis diabética',
    'EHH': 'estado hiperosmolar hiperglucémico',
    'TSH': 'te ese hache',
    'T4L': 'te cuatro libre',
    'T3': 'te tres',
    'PTH': 'paratohormona',
    'LDL': 'ele de ele',
    'HDL': 'hache de ele',
    'IBP': 'inhibidores de bomba de protones',
    'ERGE': 'enfermedad por reflujo gastroesofágico',
    'PBE': 'peritonitis bacteriana espontánea',
    'GASA': 'gradiente albúmina suero ascitis',
    'SAAG': 'gradiente albúmina suero ascitis',
    'DILI': 'lesión hepática inducida por fármacos',
    'LRA': 'lesión renal aguda',
    'ERC': 'enfermedad renal crónica',
    'KDIGO': 'cadigo',
    'TFG': 'tasa de filtrado glomerular',
    'TFGe': 'tasa de filtrado glomerular estimada',
    'IVU': 'infección de vías urinarias',
    'VCM': 'volumen corpuscular medio',
    'EGO': 'examen general de orina',
    'EVC': 'evento vascular cerebral',
    'NIHSS': 'escala en ai hache ese ese',
    'LCR': 'líquido cefalorraquídeo',
    'ACLS': 'soporte vital cardiovascular avanzado',
    'RCP': 'reanimación cardiopulmonar',
    'SOFA': 'sofa',
    'qSOFA': 'cu sofa',
    'BNP': 'be ene pe',
    'NT-proBNP': 'ene te pro be ene pe',
    'SpO2': 'saturación de oxígeno',
    'FiO2': 'fracción inspirada de oxígeno',
    'PaO2': 'presión arterial de oxígeno',
    'PaCO2': 'presión arterial de dióxido de carbono',
    'pH': 'pe hache',
    'HCO3': 'bicarbonato',
    'mEq/L': 'miliequivalentes por litro',
    'mmol/L': 'milimoles por litro',
    'mg/dL': 'miligramos por decilitro',
    'mOsm/kg': 'miliosmoles por kilogramo',
    'mL/min': 'mililitros por minuto',
    'mL/kg': 'mililitros por kilogramo',
    'UI': 'unidades internacionales',
    'IV': 'intravenoso',
    'VO': 'vía oral',
    'SC': 'subcutáneo',
    'IM': 'intramuscular',
    'H. pylori': 'Helicobacter pylori',
    'C. difficile': 'Clostridioides difficile',
    'S. aureus': 'Staphylococcus aureus',
    'SARM': 'estafilococo áureo resistente a meticilina',
    'BLEE': 'betalactamasas de espectro extendido',
    'SNC': 'sistema nervioso central',
    'BH': 'biometría hemática',
    'QS': 'química sanguínea',
    'PFH': 'pruebas de función hepática',
    'MBE': 'medicina basada en evidencia',
    'TAVI': 'tavi',
    'PCSK9': 'pe ce ese ka nueve',
    'EPID': 'enfermedades pulmonares intersticiales difusas',
    'FPI': 'fibrosis pulmonar idiopática',
    'ABPA': 'aspergilosis broncopulmonar alérgica',
    'SAOS': 'apnea obstructiva del sueño',
    'CPAP': 'ce pap',
    'BiPAP': 'bi pap',
    'EII': 'enfermedad inflamatoria intestinal',
    'CUCI': 'colitis ulcerosa crónica idiopática',
    'MASLD': 'masld',
    'MASH': 'mash',
    'FIB-4': 'fib cuatro',
    'VHB': 'virus de hepatitis be',
    'VHC': 'virus de hepatitis ce',
    'CBP': 'colangitis biliar primaria',
    'CEP': 'colangitis esclerosante primaria',
    'SHR': 'síndrome hepatorrenal',
    'CHC': 'carcinoma hepatocelular',
    'SIBO': 'sibo',
    'GEFS': 'glomeruloesclerosis focal y segmentaria',
    'IgA': 'inmunoglobulina a',
    'ANCA': 'anca',
    'TRR': 'terapia de reemplazo renal',
    'FARME': 'fármacos modificadores de enfermedad',
    'LES': 'lupus eritematoso sistémico',
    'SLEDAI': 'esledai',
    'SAF': 'síndrome antifosfolípido',
    'CPPD': 'enfermedad por pirofosfato de calcio',
    'SMD': 'síndrome mielodisplásico',
    'NMP': 'neoplasia mieloproliferativa',
    'LMC': 'leucemia mieloide crónica',
    'LMA': 'leucemia mieloide aguda',
    'LNH': 'linfoma no Hodgkin',
    'CID': 'coagulación intravascular diseminada',
    'PTT': 'púrpura trombocitopénica trombótica',
    'SHU': 'síndrome hemolítico urémico',
    'HIT': 'trombocitopenia inducida por heparina',
    'TAR': 'terapia antirretroviral',
    'CMV': 'citomegalovirus',
    'POCUS': 'pocus',
    'VCI': 'vena cava inferior',
    'PICO': 'pico',
    'SDRA': 'síndrome de dificultad respiratoria aguda',
    'PEEP': 'presión positiva al final de la espiración',
    'RASS': 'escala rass',
    'CAM-ICU': 'cam uci',
    'MDR': 'multidrogorresistente',
    'XDR': 'extensamente drogorresistente',
    'FOD': 'fiebre de origen desconocido',
    'PET-TC': 'pet tomografía computarizada',
    'PROA': 'programa de optimización de uso de antimicrobianos',
    'PK/PD': 'farmacocinética y farmacodinamia',
    'HLH': 'linfohistiocitosis hemofagocítica',
    'FMF': 'fiebre mediterránea familiar',
    'IgG4': 'inmunoglobulina ge cuatro',
    'ATTR': 'amiloidosis por transtiretina',
    'SIADH': 'síndrome de secreción inapropiada de hormona antidiurética',
    'LAM': 'linfangioleiomiomatosis',
    'HAD': 'hemorragia alveolar difusa',
    'HELLP': 'síndrome de help',
    'MINS': 'lesión miocárdica tras cirugía no cardiaca',
    'NET': 'necrólisis epidérmica tóxica',
    'DRESS': 'reacción a fármacos con eosinofilia y síntomas sistémicos',
    'AGEP': 'pustulosis exantemática generalizada aguda',
    'ECOG': 'escala ecog',
    'irAEs': 'eventos adversos relacionados con inmunoterapia',
    'CRS': 'síndrome de liberación de citocinas',
    'ICANS': 'síndrome de neurotoxicidad asociado a células efectoras inmunes',
    'ACOD': 'anticoagulantes orales directos',
    'HBPM': 'heparina de bajo peso molecular',
    'PBM': 'manejo de sangre del paciente',
    'TRALI': 'lesión pulmonar aguda relacionada con transfusión',
    'TACO': 'sobrecarga circulatoria asociada a transfusión',
    'SNM': 'síndrome neuroléptico maligno',
    'CIWA-Ar': 'escala ciwa',
    'GLIM': 'criterios glim',
    'NRS-2002': 'escala ene erre ese dos mil dos',
    'VExUS': 'protocolo vexus',
    'TVP': 'trombosis venosa profunda',
    'AET': 'adecuación del esfuerzo terapéutico',
    'CPC': 'sesión clínico patológica',
    'JAK': 'jac',
    'siRNA': 'ARN pequeño de interferencia',
    'NNT': 'número necesario a tratar',
    'NNH': 'número necesario para dañar',
    'CDSS': 'sistemas de apoyo a la decisión clínica',
    'LFPDPPP': 'ley federal de protección de datos personales',
    'RWE': 'evidencia del mundo real',
    'ACR': 'análisis causa raíz',
    'AMFE': 'análisis modal de fallos y efectos',
    'CSG': 'Consejo de Salubridad General',
    'CONAMED': 'CONAMED',
    'BPC': 'buenas prácticas clínicas',
    'CONSORT': 'Consort',
    'STROBE': 'Strobe',
    'PRISMA': 'Prisma',
    'CARE': 'Care',
    'Mini-CEX': 'mini cex',
    'CMMI': 'Consejo Mexicano de Medicina Interna',
    'ISQ': 'infección de sitio quirúrgico',
    'ERAS': 'protocolo eras',
    'ASA': 'clasificación asa',
    'AIR': 'escala air',
    'TG18': 'guías de Tokio dieciocho',
    'CVS': 'visión crítica de seguridad',
    'EHS': 'sociedad europea de hernia',
    'LRINEC': 'escala elrinec',
    'ATLS': 'atls',
    'ABCDE': 'a be ce de e',
    'eFAST': 'e fast',
    'ABC': 'a be ce',
    'SBAR': 'esbar',
    'I-PASS': 'ai pass',
    'OMS': 'Organización Mundial de la Salud',
    'PTM': 'protocolo de transfusión masiva',
    'TEG': 'tromboelastografía',
    'ROTEM': 'rotem',
    'TXA': 'ácido tranexámico',
    'CVC': 'catéter venoso central',
    'BI-RADS': 'bi rads',
    'TI-RADS': 'ti rads',
    'PAAF': 'punción con aguja fina',
    'BAAF': 'biopsia por aspiración con aguja fina',
    'POEM': 'miotomía endoscópica peroral',
    'GIST': 'tumor del estroma gastrointestinal',
    'CPRE': 'colangiopancreatografía retrógrada endoscópica',
    'OPSI': 'infección fulminante posesplenectomía',
    'PTI': 'trombocitopenia inmune primaria',
    'TAPP': 'reparación transabdominal preperitoneal',
    'IPOM': 'malla intraperitoneal onlay',
    'TPN': 'terapia de presión negativa',
    'SOWATS': 'protocolo sowats',
    'CCD': 'cirugía de control de daños',
    'TNM': 'estadificación te ene eme',
    'LIFT': 'ligadura interesfintérica del trayecto fistuloso',
    'CO2': 'dióxido de carbono',
    'CO₂': 'dióxido de carbono',
    'BGYR': 'bypass gástrico en ye de Roux',
    'WSES': 'sociedad mundial de cirugía de urgencia',
    'AAST': 'asociación americana para la cirugía del trauma',
    'SCA': 'síndrome compartimental abdominal',
    'PIA': 'presión intraabdominal',
    'GC': 'ganglio centinela',
    'NLR': 'nervio laríngeo recurrente',
    'NOMI': 'isquemia mesentérica no oclusiva',
    'UCI': 'unidad de cuidados intensivos',
    'USE': 'ultrasonido endoscópico',
    'PET': 'pet',
    'FLOT': 'esquema flot',
    'CROSS': 'protocolo cross',
    'HPB': 'hepatopancreatobiliar',
    'BCLC': 'estadificación de Barcelona',
    'IPMN': 'neoplasia mucinosa papilar intraductal',
    'TME': 'escisión total del mesorrecto',
    'CME': 'escisión completa del mesocolon',
    'TNT': 'terapia neoadyuvante total',
    'LARS': 'síndrome de resección anterior baja',
    'PAF': 'poliposis adenomatosa familiar',
    'MELD': 'escala meld',
    'ECMO': 'ecmo',
    'CRRT': 'terapia de reemplazo renal continua',
    'ISGPS': 'grupo internacional de estudio de cirugía pancreática',
    'ISGPF': 'grupo internacional de estudio de fístula pancreática',
    'PHLF': 'falla hepática poshepatectomía',
    'FLR': 'volumen hepático remanente futuro',
    'PVE': 'embolización de vena porta',
    'NCCN': 'guías ene ce ce ene',
    'ESMO': 'guías esmo',
    'SAGES': 'guías sages',
    'ATA': 'asociación americana de tiroides',
    'AJCC': 'clasificación a jota ce ce',
    'MEN': 'neoplasia endocrina múltiple',
    'FAV': 'fístula arteriovenosa',
    'R0': 'erre cero',
    'MTC': 'carcinoma medular de tiroides',
    'HIPEC': 'jaipec',
    'PCI': 'índice de carcinomatosis peritoneal',
    'ALPPS': 'alps',
    'TAMIS': 'tamis',
    'TaTME': 'ta te eme e',
    'LECS': 'lecs',
    'ICG': 'verde de indocianina',
    'SADI-S': 'sadi ese',
    'CENATRA': 'cenatra',
    'EndoVAC': 'endovac',
    'NSQIP': 'ene ese cu i pe',
    'IDEAL': 'marco ideal',
    'STROCSS': 'estrócs',
    'SCARE': 'escare',
    'OSATS': 'osats',
    'CMCG': 'Consejo Mexicano de Cirugía General',
    'IONM': 'monitorización nerviosa intraoperatoria',
    'BID': 'be i de',
    'SDG': 'semanas de gestación',
    'FIGO': 'figo',
    'ACOG': 'acog',
    'SMFM': 'sociedad de medicina materno fetal',
    'RCOG': 'real colegio de obstetras y ginecólogos',
    'VPH': 'virus del papiloma humano',
    'DIU': 'dispositivo intrauterino',
    'SIU': 'sistema intrauterino',
    'EPI': 'enfermedad pélvica inflamatoria',
    'SGB': 'estreptococo del grupo be',
    'HPP': 'hemorragia posparto',
    'CTG': 'cardiotocografía',
    'RCTG': 'registro cardiotocográfico',
    'PALM-COEIN': 'palm coein',
    'ILA': 'índice de líquido amniótico',
    'BVM': 'bolsillo vertical máximo',
    'FPP': 'fecha probable de parto',
    'FUM': 'fecha de última menstruación',
    'RPM': 'ruptura prematura de membranas',
    'AMEU': 'aspiración manual endouterina',
    'LUI': 'legrado uterino instrumentado',
    'LCC': 'longitud cráneo caudal',
    'DBP': 'diámetro biparietal',
    'PBF': 'perfil biofísico',
    'NICHD': 'ene i ce hache de',
    'ALARA': 'principio alara',
    'ITS': 'infecciones de transmisión sexual',
    'β-hCG': 'beta hache ce ge',
    'hCG': 'hache ce ge',
    'FSH': 'hormona foliculoestimulante',
    'LH': 'hormona luteinizante',
    'GnRH': 'hormona liberadora de gonadotropinas',
    'PRL': 'prolactina',
    'NOM-005': 'norma oficial mexicana cero cero cinco',
    'NOM-014': 'norma oficial mexicana cero catorce',
    'NOM-041': 'norma oficial mexicana cero cuarenta y uno',
    'NOM-046': 'norma oficial mexicana cero cuarenta y seis',
    'CENSIA': 'censia',
    'MgSO4': 'sulfato de magnesio',
    'Tdpa': 'te de pe a',
    'VDRL': 've de erre ele',
    'RPR': 'erre pe erre',
    'TANN': 'traje antichoque no neumático',
    'NAAT': 'pruebas de amplificación de ácidos nucleicos',
    'MEC': 'criterios médicos de elegibilidad',
    'USMEC': 'u ese mec',
    'O-RADS': 'o rads',
    'ISUOG': 'isuog',
    'ISSHP': 'isshp',
    'USPSTF': 'u ese pe ese te efe',
    'SIU-LNG': 'sistema intrauterino de levonorgestrel',
    'LARC': 'anticonceptivos reversibles de larga duración',
    'FCF': 'frecuencia cardiaca fetal',
    'OCI': 'orificio cervical interno',
    'SUA': 'sangrado uterino anormal',
    'PFE': 'peso fetal estimado',
    'OASIS': 'lesión obstétrica del esfínter anal',
    'AMH': 'hormona antimülleriana',
    'PLLR': 'regla de etiquetado en embarazo y lactancia',
    'APEO': 'anticoncepción posevento obstétrico',
    'EPDS': 'escala de depresión posnatal de Edimburgo',
    'AINE': 'aine',
    'AINEs': 'aines',
    'CTOG': 'curva de tolerancia oral a la glucosa',
    'mWHO': 'clasificación eme de la Organización Mundial de la Salud',
    'TORCH': 'complejo torch',
    'RCIU': 'restricción del crecimiento intrauterino',
    'PEG': 'pequeño para la edad gestacional',
    'ACM': 'arteria cerebral media',
    'DPPNI': 'desprendimiento prematuro de placenta normoinserta',
    'STFF': 'síndrome de transfusión feto fetal',
    'VCE': 'versión cefálica externa',
    'rASRM': 'clasificación revisada de la sociedad americana de medicina reproductiva',
    'ATO': 'absceso tubo ovárico',
    'SOP': 'síndrome de ovario poliquístico',
    'IOP': 'insuficiencia ovárica prematura',
    'AFC': 'conteo de folículos antrales',
    'HSG': 'histerosalpingografía',
    'THM': 'terapia hormonal de la menopausia',
    'SGUM': 'síndrome genitourinario de la menopausia',
    'IFCPC': 'federación internacional de patología cervical y colposcopía',
    'LIEBG': 'lesión intraepitelial escamosa de bajo grado',
    'LIEAG': 'lesión intraepitelial escamosa de alto grado',
    'LEEP': 'escisión electroquirúrgica con asa',
    'VaIN': 'neoplasia intraepitelial vaginal',
    'VIN': 'neoplasia intraepitelial vulvar',
    'POP-Q': 'cuantificación del prolapso de órganos pélvicos',
    'IUE': 'incontinencia urinaria de esfuerzo',
    'IUU': 'incontinencia urinaria de urgencia',
    'IUM': 'incontinencia urinaria mixta',
    'ELA': 'embolia de líquido amniótico',
    'ILE': 'interrupción legal del embarazo',
    'ASCCP': 'sociedad americana de colposcopía y patología cervical',
    'IADPSG': 'asociación internacional de grupos de estudio de diabetes y embarazo',
    'ISSVD': 'sociedad internacional para el estudio de enfermedades vulvovaginales',
    'ICS': 'sociedad internacional de continencia',
    'IUGA': 'asociación internacional de uroginecología',
    'HBsAg': 'antígeno de superficie de hepatitis be',
    'MRKH': 'síndrome de Mayer Rokitansky Küster Hauser',
    'NIPT': 'tamizaje prenatal no invasivo en sangre materna',
    'PSV-ACM': 'velocidad pico sistólica de la arteria cerebral media',
    'NTG': 'neoplasia trofoblástica gestacional',
    'EMA-CO': 'esquema ema co',
    'IOTA': 'criterios iota',
    'HTL': 'histerectomía total laparoscópica',
    'TVT': 'cinta vaginal libre de tensión retropúbica',
    'TOT': 'cinta transobturadora',
    'IIU': 'inseminación intrauterina',
    'FIV': 'fertilización in vitro',
    'ICSI': 'inyección intracitoplasmática de espermatozoides',
    'SHO': 'síndrome de hiperestimulación ovárica',
    'ESHRE': 'sociedad europea de reproducción humana y embriología',
    'ASRM': 'sociedad americana de medicina reproductiva',
    'MMEG': 'morbilidad materna extremadamente grave',
    'POLE': 'subtipo molecular pole',
    'MMRd': 'deficiencia de reparación de errores de apareamiento',
    'NSMP': 'perfil molecular no específico',
    'B-Lynch': 'sutura compresiva de bi linch',
    'Querleu-Morrow': 'clasificación de querló mórou',
    'Lasmar': 'escala de lasmar',
    'Asherman': 'síndrome de ásherman',
    'Latzko': 'técnica de látsko',
    'Hayman': 'sutura de jéiman',
    'HGAE': 'hígado graso agudo del embarazo',
    'MCPP': 'miocardiopatía periparto',
    'WPATH': 'guías w path',
}


def getlesson(slug):
    for f in sorted(p.glob('*-r*-b*.json')):
        data = json.loads(f.read_bytes())
        for t in data:
            if t['slug'] == slug:
                return t, data, f
    raise KeyError(slug)


def pronuncia(txt):
    txt = str(txt or '').replace('«', '').replace('»', '').replace('–', ', ').replace('…', '.').replace('Δ', 'delta ')
    txt = txt.replace('mm²', 'milímetros cuadrados').replace(' %', ' por ciento').replace('%', ' por ciento')
    for a, b in _PRON.items():
        txt = re.sub(r'(?<!\w)' + re.escape(a) + r'(?!\w)', b, txt)
    txt = txt.replace('°', ' grados').replace(' ≥ ', ' mayor o igual a ').replace(' ≤ ', ' menor o igual a ')
    txt = txt.replace(' > ', ' mayor que ').replace(' < ', ' menor que ')
    txt = re.sub(r'\s+', ' ', txt).strip()
    if txt and not txt.endswith(('.', '!', '?')):
        txt += '.'
    return txt


def draft(t):
    import voz as anterior
    anterior.p = p
    t2 = copy.deepcopy(t)
    guion = t2.get('guion', {})
    if guion:
        assert len(guion['puentes']) == len(t2['resumen']['secciones']), (
            t2['slug'], len(guion['puentes']), len(t2['resumen']['secciones'])
        )
        t2['resumen']['intro'] = guion['entrada']
        t2['resumen']['perlas'] = [guion['cierre']]
    escenas = anterior.draft(t2)
    k = 0
    for s in escenas:
        if s['kind'] == 'capitulo' and guion:
            if k < len(guion['puentes']):
                frase = guion['puentes'][k]
                s['script'] = frase
                s['say'] = frase
                k += 1
            elif s['ch'].startswith('Caso · '):
                s['script'] = 'Vamos a ponerlo a prueba en un caso. ' + s['title'] + '.'
                s['say'] = s['script']
            elif s['ch'] == 'Para recordar':
                s['script'] = 'Antes de cerrar, trata de explicarlo con tus propias palabras.'
                s['say'] = s['script']
        if s['kind'] == 'opcion':
            s['script'] = s['script'].replace('Opción 1. ', 'Primera opción. ').replace('Opción 2. ', 'Segunda opción. ')
            s['say'] = s['say'].replace('Opción 1. ', 'Primera opción. ').replace('Opción 2. ', 'Segunda opción. ')
        if s['kind'] == 'respuesta':
            for a, b in [
                ('La respuesta correcta es la opción 1.', 'Me quedo con la primera opción.'),
                ('La respuesta correcta es la opción 2.', 'La segunda opción es la más adecuada.'),
            ]:
                s['script'] = s['script'].replace(a, b)
                s['say'] = s['say'].replace(a, b)
        if s['kind'] == 'pregunta':
            s['gap'] = 2.25
        if s['kind'] == 'capitulo':
            s['gap'] = 0.42
        if s['kind'] == 'opcion' and s['gap'] > 1:
            s['gap'] = 2.25
        if s['kind'] == 'concepto' and s['gap'] > 0.3:
            s['gap'] = 0.44
        if s['kind'] == 'apertura':
            s['gap'] = 0.58
        if s['kind'] == 'cierre':
            s['gap'] = 0.50
        s['say'] = pronuncia(s['say'])
        s['key'] = hashlib.sha256(('V4MX.' + s['kind'] + ' ' + s['say']).encode('utf-8')).hexdigest()[:24]
    return escenas


def _trim_and_save(y, sr, dst_wav):
    y = np.asarray(y, dtype=np.float32)
    if y.ndim > 1:
        y = np.mean(y, axis=1)
    if sr != 22050:
        n = max(1, int(round(len(y) * 22050 / sr)))
        y = np.interp(np.linspace(0, len(y) - 1, n), np.arange(len(y)), y).astype(np.float32)
        sr = 22050
    idx = np.where(np.abs(y) > 0.0035)[0]
    if idx.size > 20:
        y = y[max(int(idx[0]) - 1500, 0):min(int(idx[-1]) + 1750, len(y))]
    peak = float(np.max(np.abs(y))) if len(y) else 1.0
    if peak > 0.94:
        y = y * (0.92 / peak)
    dur = len(y) / sr
    assert dur > 0.22 and np.max(np.abs(y)) < 1.02, (dur, dst_wav)
    tmp = dst_wav.with_name(f'{os.getpid()}.{dst_wav.stem}.part.wav')
    sf.write(str(tmp), y, sr, subtype='PCM_16')
    tmp.replace(dst_wav)
    return dur


_KOKORO = None


def _get_kokoro():
    global _KOKORO
    if _KOKORO is None:
        crt = max((pathlib.Path(os.environ['ProgramFiles(x86)']) / 'Microsoft' / 'Edge' / 'Application').glob('*/msvcp140.dll'))
        ctypes.WinDLL(str(crt))
        from kokoro_onnx import Kokoro
        _KOKORO = Kokoro(str(dv / 'kokoro' / 'kokoro-v1.0.onnx'), str(dv / 'kokoro' / 'voices-v1.0.bin'))
    return _KOKORO


async def _synth_edge_one(s, voice='es-MX-DaliaNeural'):
    import edge_tts
    dst = audio / (s['key'] + '.wav')
    if dst.exists():
        with wave.open(str(dst), 'rb') as w:
            return w.getnframes() / w.getframerate()
    rate_map = {
        'apertura': '-3%',
        'pregunta': '-6%',
        'caso': '-4%',
        'capitulo': '-2%',
        'respuesta': '-4%',
        'cierre': '-5%',
        'paso': '-4%',
        'opcion': '-4%',
    }
    rate = rate_map.get(s['kind'], '-3%')
    mp3 = dst.with_suffix('.part.mp3')
    for attempt in range(3):
        try:
            comm = edge_tts.Communicate(s['say'], voice, rate=rate)
            await comm.save(str(mp3))
            tmp_wav = dst.with_suffix('.raw.wav')
            subprocess.run([ff, '-v', 'error', '-y', '-i', str(mp3), '-ar', '22050', '-ac', '1', str(tmp_wav)], check=True)
            y, sr = sf.read(str(tmp_wav), dtype='float32')
            mp3.unlink(missing_ok=True)
            tmp_wav.unlink(missing_ok=True)
            return _trim_and_save(y, sr, dst)
        except Exception:
            mp3.unlink(missing_ok=True)
            if attempt == 2:
                k = _get_kokoro()
                y, sr = k.create(s['say'], voice='ef_dora', speed=0.95, lang='es')
                return _trim_and_save(y, sr, dst)
            await asyncio.sleep(0.8 * (attempt + 1))


async def _synth_batch(missing, voice='es-MX-DaliaNeural', workers=6):
    sem = asyncio.Semaphore(workers)
    async def run_one(s):
        async with sem:
            return await _synth_edge_one(s, voice=voice)
    return await asyncio.gather(*(run_one(s) for s in missing))


def voz(slugs, precargar=False, voice='es-MX-DaliaNeural'):
    for slug in slugs:
        t, _, _ = getlesson(slug)
        escenas = draft(t)
        te = time.perf_counter()
        todo = []
        segundos = 0.0
        for s in escenas:
            if precargar and s['kind'] in ('capitulo', 'apertura', 'cierre'):
                continue
            wav = audio / (s['key'] + '.wav')
            if wav.exists():
                with wave.open(str(wav), 'rb') as w:
                    segundos += w.getnframes() / w.getframerate()
            else:
                todo.append(s)
        if todo:
            durs = asyncio.run(_synth_batch(todo, voice=voice))
            segundos += sum(durs)
        if not precargar:
            (rdir / f'aula-{slug}.json').write_bytes(json.dumps(escenas, ensure_ascii=False, indent=1).encode('utf-8'))
        print(f'{slug}: nuevas {len(todo)}/{len(escenas)}, audio {segundos:.1f}s en {time.perf_counter()-te:.1f}s', flush=True)


if __name__ == '__main__':
    voz(sys.argv[1:])
