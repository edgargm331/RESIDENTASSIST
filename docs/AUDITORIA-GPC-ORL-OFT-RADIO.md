# Auditoría de citas GPC: ORL, Oftalmo y Radio (auditor clínico, 4 dic 2026)

Pendiente del plan, punto 8: citar la GPC mexicana que corresponda en cada protocolo. Este documento **solo agrega citas**: no cambia dosis ni criterios.

## Reglas para citar
- La GPC se cita como **marco nacional**, junto a la guía internacional vigente y sin reemplazarla. Ejemplo: «Marco nacional: GPC IMSS-180-09 (2009)». Si la dosis de la app sigue la guía internacional y no la GPC, se dice así.
- **No enlazar nunca a `cenetec-difusion.com`.** Desde 2026 ese dominio sirve un sitio de casinos. Las URL oficiales son las del portal del IMSS (`imss.gob.mx/sites/all/statics/guiasclinicas/NNNGER.pdf`), DOF y gob.mx.
- **Cómo leer el estado:**
  - «Verificada»: la clave y el título se confirmaron en el listado oficial del IMSS.
  - El año sale del sufijo de la clave o de la leyenda «Debe ser citado como».
  - Si algo no se pudo confirmar, dice «POR PRECISAR».

## ORL (`apps/orl/index.html`, fuentes en las líneas ~1550–1559)
| Protocolo | GPC (clave, año) | Estado |
|---|---|---|
| hints (vértigo) | IMSS-410-10 VPPB en el adulto (2010). Solo cubre VPPB; para HINTS no hay GPC, se queda GRACE-3 2023 | Verificada (VPPB) |
| epistaxis | IMSS-180-09 Epistaxis (2009) | Verificada |
| oma | IMSS-496-11 Otitis media aguda en la edad pediátrica (2011) | Verificada (URL oficial POR PRECISAR) |
| oea | IMSS-438-11 Otitis externa aguda en adultos (2011) | Verificada |
| faringo / Centor | IMSS-073-08 Faringoamigdalitis aguda (2009) | Verificada (revisión 2014 POR PRECISAR) |
| apa | IMSS-326-10 Absceso profundo de cuello (2009) | Verificada (que cubra el absceso periamigdalino a detalle: POR PRECISAR) |
| rsa | Adulto: IMSS-080-08 Sinusitis aguda (2008/2009, año POR PRECISAR). Niños: IMSS-261-10 (2010) | Verificadas |
| bell / House-Brackmann | IMSS-066-08 Parálisis de Bell (2008; actualización 2010 POR PRECISAR) | Verificada |
| hsn | IMSS-416-10 Hipoacusia sensorineural súbita idiopática (2010) | Verificada |
| audio | Sin GPC mexicana; se queda OMS 2021 | — |

## Oftalmo (`apps/oftalmo/index.html`, `OFT_PROTOS` en las líneas ~1900–1987)
| Protocolo | GPC (clave, año) | Estado |
|---|---|---|
| rojo / conj* | IMSS-035-08 Conjuntivitis en primer nivel (actualización 2015) | Verificada |
| av | Sin GPC mexicana para adultos; se queda AAO 2020 | — |
| ots / globo | IMSS-424-10 Contusión ocular y orbitaria (2010) e IMSS-520-11 Trauma de conjuntiva y abrasión corneal (2011). No hay GPC de globo abierto | Verificada |
| quim / química | Sin GPC mexicana; se queda Dua 2020 | — |
| acg / glaucoma | IMSS-163-09 Glaucoma primario de ángulo cerrado (actualización 2016) | Verificada (URL POR PRECISAR) |
| pvs / desprendimiento | IMSS-427-10 Desprendimiento de retina regmatógeno no traumático (2010) | Verificada |
| OACR | Sin GPC mexicana; se queda AHA/ASA 2021 | — |
| arteritis | Sin GPC mexicana; se queda ACR/VF 2021 | — |

**Error de cita:** en la línea ~1967 dice «AAO-HNSF/AHA-ASA 2021». AAO-HNSF es la academia de otorrinolaringología; debe decir «AHA/ASA 2021».

## Radio (`apps/radio/index.html`, objeto `GUIAS` en la línea ~1212)
| Protocolo | Marco nacional | Estado |
|---|---|---|
| birads | NOM-041-SSA2-2011 (DOF 09/06/2011; exige reporte BI-RADS) + IMSS-232-09 Cáncer de mama 2.º y 3.er nivel (año POR PRECISAR) | NOM verificada |
| tirads | IMSS-354-09 Nódulo tiroideo (2009); no usa TI-RADS, se cita como marco | Clave verificada |
| lirads | Sin GPC; II Consenso Mexicano de CHC, Rev Gastroenterol Mex 2022 | — |
| lungrads | GPC-IMSS-030-19 Cáncer pulmonar de células no pequeñas (2019; tamizaje con TC de baja dosis) | Verificada (URL POR PRECISAR) |
| pirads | GPC-IMSS-140-08 Cáncer de próstata (actualización 2018) | Verificada |
| orads | GPC-SS-511-2022 Tumores anexiales benignos | POR PRECISAR |
| bosniak, fleischner, yod, pre, gd | Sin GPC mexicana | — |
| emb | NOM-229-SSA1-2002 (DOF 15/09/2006; num. 18.18: investigar embarazo) | NOM verificada (vigencia 2026 POR PRECISAR) |

## Diferencias GPC frente a la app (las decide el médico; no se cambian)
- **Bell:** IMSS-066-08 da prednisona 50 mg por 3 días con reducción a 7 días, y valaciclovir 1.5–2 g/día o aciclovir 2 g/día por 5 días. La app sigue AAO-HNSF 2013: 50 mg/día por 10 días y valaciclovir 1 g c/8 h por 7 días.
- **Rinosinusitis del adulto:** IMSS-080-08 da amoxicilina 500 mg c/8 h por 10–14 días. La app sigue AAO-HNSF 2015: amoxicilina-clavulanato 875/125 c/12 h por 7 días.
- **Otitis externa:** el primer tratamiento de IMSS-438-11 es neomicina-polimixina-fluocinolona. La app usa ciprofloxacino-dexametasona.
- **Faringoamigdalitis:** IMSS-073-08 (2009) incluye penicilina compuesta y TMP-SMX en alérgicos, esquemas que ya no siguen las guías internacionales vigentes.
- **Audiometría:** IMSS-416-10 usa otros cortes de grado que la OMS 2021.
