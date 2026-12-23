# MIR · Epidemiología y bioestadística

**Módulo:** epidemiologia · **Estado:** Aprobado 2026-12-22 · **Archivo:** `apps/mir/data/epidemiologia.json` · **Casos:** 24 · **Preguntas:** 24

[← Volver al índice](LEEME.md)

## 1. mir_epidemiologia_c001 — Rendimiento en personas enfermas

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Pruebas diagnósticas, sensibilidad y especificidad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/pruebas-diagnosticas-sensibilidad-especificidad/)

> En un estudio de precisión diagnóstica se confirman 120 pacientes enfermos y 180 sanos. La nueva prueba resulta positiva en 108 enfermos y 36 sanos.

### mir_epidemiologia_c001_r1 (bioestadistica)

**¿Cuál es la sensibilidad de la prueba?**

- **A)** 80 %
- ✅ **B)** 90 %
- **C)** 75 %
- **D)** 10 %

**Explicación:** Se identifican 108 de los 120 enfermos. La sensibilidad es 108/120.

**Descarte de distractores:**
- **A):** Es la especificidad, 144 de 180 sanos.
- **C):** Es el valor predictivo positivo, 108 de 144 positivos.
- **D):** Es la proporción de falsos negativos.

## 2. mir_epidemiologia_c002 — Resultados en sujetos sanos

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Pruebas diagnósticas, sensibilidad y especificidad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/pruebas-diagnosticas-sensibilidad-especificidad/)

> Una prueba de cribado se realiza a 500 personas. El patrón de referencia descarta la enfermedad en 400, de las que 60 tienen una prueba positiva.

### mir_epidemiologia_c002_r1 (bioestadistica)

**¿Qué especificidad tiene la prueba de cribado?**

- ✅ **A)** 85 %
- **B)** 15 %
- **C)** 80 %
- **D)** 68 %

**Explicación:** Hay 340 verdaderos negativos entre 400 personas sanas. La especificidad es 340/400.

**Descarte de distractores:**
- **B):** Es la tasa de falsos positivos.
- **C):** Es la proporción de personas sanas en la muestra.
- **D):** Divide los verdaderos negativos por la muestra completa.

## 3. mir_epidemiologia_c003 — Resultado negativo en urgencias

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Pruebas diagnósticas, sensibilidad y especificidad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/pruebas-diagnosticas-sensibilidad-especificidad/)

> En una serie consecutiva, 180 pacientes presentan un resultado negativo en una prueba rápida. La prueba de referencia, aplicada a todos, confirma enfermedad en 9 de esos 180.

### mir_epidemiologia_c003_r1 (bioestadistica)

**¿Cuál es el valor predictivo negativo en esta serie?**

- **A)** No puede calcularse sin los positivos
- **B)** 5 %
- ✅ **C)** 95 %
- **D)** 90 %

**Explicación:** De los 180 resultados negativos, 171 son verdaderos negativos. La probabilidad de no estar enfermo tras el negativo es 171/180.

**Descarte de distractores:**
- **A):** El denominador incluye solo las pruebas negativas.
- **B):** Es el riesgo residual de enfermedad tras el negativo.
- **D):** Implicaría 18 falsos negativos.

## 4. mir_epidemiologia_c004 — Razón de verosimilitud positiva

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Pruebas diagnósticas, sensibilidad y especificidad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/pruebas-diagnosticas-sensibilidad-especificidad/)

> Un test para detectar una infección tiene sensibilidad del 80 % y especificidad del 90 %. Se desea saber cuánto multiplica un resultado positivo las odds previas.

### mir_epidemiologia_c004_r1 (bioestadistica)

**¿Qué cociente de probabilidad positivo se debe utilizar?**

- **A)** 4,5
- ✅ **B)** 8
- **C)** 0,89
- **D)** 0,22

**Explicación:** Se divide la sensibilidad entre uno menos la especificidad. El resultado es 0,80/0,10.

**Descarte de distractores:**
- **A):** Se ha dividido la especificidad entre uno menos la sensibilidad.
- **C):** Es el cociente directo entre sensibilidad y especificidad.
- **D):** Corresponde al cociente de probabilidad negativo.

## 5. mir_epidemiologia_c005 — Del riesgo previo al posterior

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Pruebas diagnósticas, sensibilidad y especificidad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/pruebas-diagnosticas-sensibilidad-especificidad/)

> Antes de una prueba, la probabilidad estimada de enfermedad es del 20 %. El resultado es positivo y el cociente de probabilidad positivo vale 4.

### mir_epidemiologia_c005_r1 (bioestadistica)

**¿Cuál es la probabilidad posterior aproximada?**

- **A)** 80 %
- **B)** 100 %
- **C)** 25 %
- ✅ **D)** 50 %

**Explicación:** Las odds previas son 0,20/0,80 o 0,25. Al multiplicarlas por 4 resultan odds de 1, equivalentes a una probabilidad del 50 %.

**Descarte de distractores:**
- **A):** Multiplica directamente la probabilidad en vez de las odds.
- **B):** Unas odds de 1 representan igual probabilidad de ambos estados.
- **C):** Confunde las odds previas con una probabilidad posterior.

## 6. mir_epidemiologia_c006 — Umbral de una prueba cuantitativa

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Curvas ROC (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/curvas-roc/)

> Una prueba considera positivo cualquier valor igual o superior al punto de corte. Para reducir los casos omitidos se baja ese umbral en la misma población.

### mir_epidemiologia_c006_r1 (bioestadistica)

**¿Qué cambio cabe esperar si hay sanos y enfermos entre ambos umbrales?**

- **A)** Disminuye la sensibilidad y aumenta la especificidad
- ✅ **B)** Aumenta la sensibilidad y disminuye la especificidad
- **C)** Aumentan ambas medidas
- **D)** Disminuyen ambas medidas

**Explicación:** Se recuperan enfermos previamente negativos y también se clasifican más sanos como positivos.

**Descarte de distractores:**
- **A):** Es el efecto de elevar el umbral.
- **C):** Los sanos reclasificados generan falsos positivos.
- **D):** Se detectan más enfermos.

## 7. mir_epidemiologia_c007 — Comparación de modelos predictivos

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Curvas ROC (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/curvas-roc/)

> Se aplica una escala de gravedad a pacientes hospitalizados. El área bajo la curva ROC para mortalidad a 30 días es 0,82. No hay empates.

### mir_epidemiologia_c007_r1 (bioestadistica)

**¿Cómo se interpreta el valor obtenido?**

- **A)** El riesgo pronosticado coincide con el observado en el 82 % de los casos
- **B)** La sensibilidad es del 82 % para cualquier umbral
- ✅ **C)** En el 82 % de parejas fallecido-superviviente puntúa más alto el fallecido
- **D)** El 82 % de los clasificados como graves fallece antes de un mes

**Explicación:** El área ROC estima la capacidad de ordenar un par elegido al azar según el desenlace.

**Descarte de distractores:**
- **A):** La calibración es diferente de la discriminación.
- **B):** Cada umbral produce una sensibilidad distinta.
- **D):** Eso describiría un valor predictivo concreto.

## 8. mir_epidemiologia_c008 — Casos presentes en una zona básica

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Medidas de frecuencia de enfermedad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/mbe/investiga/medidas_frecuencia/med_frec2.pdf)

> El 1 de enero hay 240 personas con diabetes entre 6.000 residentes de una zona básica de salud. Durante el año anterior se diagnosticaron 36 de esos casos.

### mir_epidemiologia_c008_r1 (bioestadistica)

**¿Cuál es la prevalencia puntual de diabetes el 1 de enero?**

- ✅ **A)** 4 %
- **B)** 3,4 %
- **C)** 4,6 %
- **D)** 0,6 %

**Explicación:** Se incluyen los 240 casos existentes en esa fecha sobre 6.000 residentes, incluidos los diagnosticados recientemente.

**Descarte de distractores:**
- **B):** Excluye indebidamente los casos recientes.
- **C):** Cuenta dos veces los casos nuevos.
- **D):** Usa solo los 36 diagnósticos recientes.

## 9. mir_epidemiologia_c009 — Riesgo en una cohorte cerrada

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Medidas de frecuencia de enfermedad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/mbe/investiga/medidas_frecuencia/med_frec2.pdf)

> Al inicio de un año hay 1.000 trabajadores, de los que 100 ya padecen dermatitis. Entre quienes no la padecían aparecen 45 casos durante el año, sin pérdidas.

### mir_epidemiologia_c009_r1 (bioestadistica)

**¿Cuál es la incidencia acumulada anual?**

- **A)** 10 %
- **B)** 4,5 %
- ✅ **C)** 5 %
- **D)** 14,5 %

**Explicación:** El denominador es la población inicialmente libre de enfermedad. Se divide 45 entre 900.

**Descarte de distractores:**
- **A):** Es la prevalencia inicial.
- **B):** Incluye en el denominador a los casos previos.
- **D):** Suma casos previos y nuevos.

## 10. mir_epidemiologia_c010 — Seguimientos de distinta duración

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Medidas de frecuencia de enfermedad (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/mbe/investiga/medidas_frecuencia/med_frec2.pdf)

> En una cohorte abierta de pacientes con catéter se registran 18 primeras infecciones durante 4.500 días de catéter en riesgo. Cada paciente deja de aportar tiempo al infectarse.

### mir_epidemiologia_c010_r1 (bioestadistica)

**¿Cuál es la densidad de incidencia por 1.000 días de catéter?**

- **A)** 0,004
- **B)** 250
- **C)** 0,4
- ✅ **D)** 4

**Explicación:** Se divide el número de eventos entre el tiempo acumulado en riesgo y se multiplica por 1.000. El resultado es 18/4.500 × 1.000.

**Descarte de distractores:**
- **A):** Es el valor por un día de catéter.
- **B):** Es el número medio de días en riesgo por evento.
- **C):** Se ha expresado por 100 días.

## 11. mir_epidemiologia_c011 — Riesgo entre personas expuestas

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Determinación de los factores de riesgo (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/determinacion-factores-riesgo/)

> De 200 trabajadores expuestos a un irritante, 40 desarrollan dermatitis durante un año. En 300 no expuestos aparecen 15 casos. No se pierde ningún participante.

### mir_epidemiologia_c011_r1 (bioestadistica)

**¿Cuál es el riesgo relativo de los expuestos frente a los no expuestos?**

- **A)** 0,25
- ✅ **B)** 4
- **C)** 0,15
- **D)** 2,67

**Explicación:** Los riesgos son 40/200 y 15/300. Su cociente es 0,20/0,05, igual a 4.

**Descarte de distractores:**
- **A):** Invierte la comparación.
- **C):** Es la diferencia absoluta de riesgos.
- **D):** Divide casos sin considerar los tamaños de los grupos.

## 12. mir_epidemiologia_c012 — Impacto absoluto de una intervención

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Determinación de los factores de riesgo (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/determinacion-factores-riesgo/)

> Un ensayo con seguimiento completo registra recaídas en el 15 % de los controles y en el 9 % de quienes reciben el tratamiento durante seis meses.

### mir_epidemiologia_c012_r1 (bioestadistica)

**¿Cuál es la reducción absoluta del riesgo a los seis meses?**

- ✅ **A)** 6 puntos porcentuales
- **B)** 40 puntos porcentuales
- **C)** 9 puntos porcentuales
- **D)** 60 puntos porcentuales

**Explicación:** La diferencia entre los riesgos es 15 % menos 9 %, equivalente a 0,06.

**Descarte de distractores:**
- **B):** El 40 % es la reducción relativa.
- **C):** Es el riesgo observado bajo tratamiento.
- **D):** El cociente 0,60 es el riesgo relativo.

## 13. mir_epidemiologia_c013 — Comunicación del efecto relativo

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Determinación de los factores de riesgo (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/determinacion-factores-riesgo/)

> En un ensayo aleatorizado, el riesgo anual de reingreso es del 8 % con la atención habitual y del 6 % con un programa de seguimiento telefónico.

### mir_epidemiologia_c013_r1 (bioestadistica)

**¿Qué reducción relativa del riesgo debe comunicarse?**

- **A)** 2 %
- **B)** 75 %
- ✅ **C)** 25 %
- **D)** 33,3 %

**Explicación:** La diferencia de dos puntos se divide por el riesgo basal del 8 %. Así, 2/8 equivale a 0,25.

**Descarte de distractores:**
- **A):** Expresa la diferencia absoluta en puntos.
- **B):** Es el riesgo relativo expresado como porcentaje.
- **D):** Utiliza el riesgo del grupo intervenido como denominador.

## 14. mir_epidemiologia_c014 — Exposición previa en una enfermedad rara

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Determinación de los factores de riesgo · Fisterra · Tipos de estudios epidemiológicos (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/determinacion-factores-riesgo/) · [www.fisterra.com](https://www.fisterra.com/mbe/investiga/6tipos_estudios/6tipos_estudios2.pdf)

> Se seleccionan 100 casos y 100 controles. La exposición a un fármaco se documenta en 60 casos y 30 controles.

### mir_epidemiologia_c014_r1 (bioestadistica)

**¿Cuál es la odds ratio de exposición en casos frente a controles?**

- ✅ **A)** 3,5
- **B)** 0,29
- **C)** 2
- **D)** 1,5

**Explicación:** Las odds de exposición son 60/40 y 30/70. El cociente equivale a 60 × 70 dividido entre 40 × 30.

**Descarte de distractores:**
- **B):** Aproxima la odds ratio inversa.
- **C):** Es el cociente de proporciones de expuestos.
- **D):** Es la odds de exposición solo entre casos.

## 15. mir_epidemiologia_c015 — Diseño a partir de historias antiguas

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Tipos de estudios epidemiológicos (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/mbe/investiga/6tipos_estudios/6tipos_estudios2.pdf)

> Un hospital identifica en registros de 2015 a personas con y sin exposición laboral a sílice que entonces no tenían enfermedad pulmonar. Revisa sus diagnósticos hasta 2025 y compara incidencias.

### mir_epidemiologia_c015_r1 (bioestadistica)

**¿Qué diseño se ha utilizado?**

- **A)** Ensayo clínico aleatorizado
- **B)** Estudio transversal
- **C)** Casos y controles
- ✅ **D)** Cohorte retrospectiva

**Explicación:** La selección parte de la exposición y se reconstruye el seguimiento con datos ya registrados.

**Descarte de distractores:**
- **A):** Nadie asignó la exposición.
- **B):** No habría seguimiento temporal de incidencia.
- **C):** Se partiría de la presencia o ausencia del desenlace.

## 16. mir_epidemiologia_c016 — Datos agregados por provincias

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Tipos de estudios epidemiológicos (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/mbe/investiga/6tipos_estudios/6tipos_estudios2.pdf)

> Se compara el consumo medio de sal de cada provincia con su tasa de ictus. No se dispone de datos individuales de consumo ni de enfermedad vinculados entre sí.

### mir_epidemiologia_c016_r1 (bioestadistica)

**¿Qué error supone afirmar a partir de esta correlación que los individuos que más sal consumen son quienes sufrieron los ictus?**

- **A)** Error de transcripción
- **B)** Sesgo de adelanto diagnóstico
- ✅ **C)** Falacia ecológica
- **D)** Sesgo de memoria

**Explicación:** Una asociación entre promedios de grupos no establece una asociación equivalente entre individuos.

**Descarte de distractores:**
- **A):** No se describe una copia incorrecta de datos.
- **B):** No se compara supervivencia tras un cribado.
- **D):** No se recogen recuerdos individuales.

## 17. mir_epidemiologia_c017 — Estancias con valores extremos

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Estadística descriptiva de los datos (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/estadistica-descriptiva-datos/)

> En una unidad se registran estancias de 2, 2, 3, 3, 4, 5 y 65 días. Se quiere presentar un valor central poco sensible a la estancia excepcionalmente larga.

### mir_epidemiologia_c017_r1 (bioestadistica)

**¿Qué medida y valor elegiría?**

- ✅ **A)** Mediana de 3 días
- **B)** Media de 12 días
- **C)** Moda única de 2 días
- **D)** Rango de 63 días

**Explicación:** En siete observaciones ordenadas el cuarto valor es 3. Un extremo elevado apenas altera esta posición.

**Descarte de distractores:**
- **B):** Aunque es la media aritmética, queda muy desplazada por el extremo.
- **C):** El 3 también se repite dos veces.
- **D):** Mide dispersión, no tendencia central.

## 18. mir_epidemiologia_c018 — Potencia de un ensayo

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Cálculo del poder estadístico de un estudio (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/calculo-poder-estadistico-estudio/)

> Un ensayo se diseña para detectar una diferencia clínicamente importante. Si esa diferencia existe, la probabilidad de no rechazar la hipótesis nula se estima en 0,15.

### mir_epidemiologia_c018_r1 (bioestadistica)

**¿Cuál es la potencia prevista para esa diferencia?**

- **A)** 15 %
- **B)** 95 %
- **C)** 5 %
- ✅ **D)** 85 %

**Explicación:** La probabilidad de error de tipo II es beta. La potencia es 1 menos beta, en este caso 0,85.

**Descarte de distractores:**
- **A):** Es el error de tipo II.
- **B):** Confunde potencia con un nivel de confianza habitual.
- **C):** Es un valor frecuente de alfa, que no se especifica.

## 19. mir_epidemiologia_c019 — Precisión de una encuesta

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Determinación del tamaño muestral (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/determinacion-tamano-muestral/)

> Un equipo calcula una muestra para estimar una proporción en una población muy grande por muestreo aleatorio simple. Mantiene la prevalencia esperada y el nivel de confianza, pero reduce el margen de error de cuatro a dos puntos.

### mir_epidemiologia_c019_r1 (bioestadistica)

**¿Cómo cambia aproximadamente el tamaño muestral necesario?**

- ✅ **A)** Se cuadruplica
- **B)** Se reduce a la mitad
- **C)** Permanece constante
- **D)** Se duplica

**Explicación:** El tamaño es inversamente proporcional al cuadrado del margen de error. Reducirlo a la mitad exige cuatro veces más participantes.

**Descarte de distractores:**
- **B):** Más precisión requiere más observaciones.
- **C):** La precisión interviene en el cálculo.
- **D):** La dependencia no es lineal.

## 20. mir_epidemiologia_c020 — Asignación en un ensayo multicéntrico

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Manual Cochrane · Cap. 8, riesgo de sesgo en ensayos aleatorizados (consulta de 2026) · **Etiquetas:** bioestadistica

[www.cochrane.org](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08)

> Un investigador conoce la siguiente asignación antes de decidir si incluye a cada candidato y podría retrasar la inclusión de los más graves.

### mir_epidemiologia_c020_r1 (bioestadistica)

**¿Qué medida evita específicamente esta manipulación de la selección?**

- **A)** Enmascarar al evaluador del desenlace
- **B)** Publicar la lista de asignaciones por anticipado
- **C)** Aumentar el tamaño muestral
- ✅ **D)** Asignación central oculta hasta completar la inclusión

**Explicación:** La ocultación impide conocer el grupo futuro al decidir quién entra en el ensayo.

**Descarte de distractores:**
- **A):** Reduce sesgo de medición posterior.
- **B):** Facilita que se prediga el próximo grupo.
- **C):** Mejora precisión sin impedir la selección.

## 21. mir_epidemiologia_c021 — Cambios de tratamiento tras aleatorizar

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Manual Cochrane · Cap. 8, riesgo de sesgo en ensayos aleatorizados (consulta de 2026) · **Etiquetas:** bioestadistica

[www.cochrane.org](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-08)

> Un ensayo compara dos estrategias y consigue conocer el desenlace de todos los participantes. El 12 % de los asignados a la intervención pasa al grupo de tratamiento habitual.

### mir_epidemiologia_c021_r1 (bioestadistica)

**¿Cómo se realiza el análisis por intención de tratar?**

- **A)** Excluir a quienes cambiaron de grupo
- **B)** Excluir el mismo porcentaje de ambos grupos
- **C)** Reclasificar según el tratamiento recibido
- ✅ **D)** Analizar a cada participante en el grupo que se le asignó

**Explicación:** Mantener la asignación original conserva la comparación aleatorizada del efecto de ofrecer cada estrategia.

**Descarte de distractores:**
- **A):** Seleccionaría según adherencia posterior.
- **B):** Descarta resultados disponibles sin justificación.
- **C):** Pierde la protección de la aleatorización.

## 22. mir_epidemiologia_c022 — Seguimiento de supervivencia

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Fisterra · Análisis de supervivencia (consulta de 2026) · **Etiquetas:** bioestadistica

[www.fisterra.com](https://www.fisterra.com/formacion/metodologia-investigacion/analisis-supervivencia/)

> En un análisis de tiempo hasta la muerte, una participante se pierde al mes 14, fecha en que se sabe que estaba viva. No hay datos posteriores.

### mir_epidemiologia_c022_r1 (bioestadistica)

**¿Cómo se incorpora en la estimación de Kaplan-Meier con censura no informativa?**

- **A)** Se considera viva hasta el cierre del estudio
- ✅ **B)** Aporta tiempo hasta el mes 14 y entonces se censura
- **C)** Se registra como fallecida al mes 14
- **D)** Se excluye desde el comienzo

**Explicación:** La censura por la derecha utiliza el periodo conocido sin imputar una muerte ni prolongar artificialmente el seguimiento.

**Descarte de distractores:**
- **A):** Se desconoce su evolución posterior.
- **C):** No se ha observado el evento.
- **D):** Desperdicia tiempo de seguimiento válido.

## 23. mir_epidemiologia_c023 — Variabilidad en un metanálisis

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Manual Cochrane · Cap. 10, análisis de datos y metanálisis (consulta de 2026) · **Etiquetas:** bioestadistica

[www.cochrane.org](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-10)

> Un metanálisis de ensayos encuentra efectos muy diferentes entre estudios y un estadístico I² del 78 %. Se revisan diferencias de población y de dosis.

### mir_epidemiologia_c023_r1 (bioestadistica)

**¿Qué expresa principalmente este estadístico?**

- **A)** Probabilidad de que la intervención beneficie a un paciente concreto
- ✅ **B)** Proporción de variabilidad observada atribuible a heterogeneidad entre estudios
- **C)** Proporción de estudios no publicados por resultados negativos
- **D)** Porcentaje de ensayos con resultado estadísticamente significativo

**Explicación:** I² estima qué fracción de la variación de las estimaciones excede la esperable por error de muestreo.

**Descarte de distractores:**
- **A):** No es una probabilidad individual.
- **C):** No cuantifica estudios ausentes.
- **D):** No se obtiene contando valores de p.

## 24. mir_epidemiologia_c024 — Asimetría en una revisión sistemática

**Área:** prev · **Asignatura:** bioestadistica · **Guía:** Manual Cochrane · Cap. 13, sesgo por resultados no disponibles (consulta de 2026) · **Etiquetas:** bioestadistica

[www.cochrane.org](https://www.cochrane.org/authors/handbooks-and-manuals/handbook/current/chapter-13)

> En una revisión de 26 ensayos, los estudios pequeños muestran beneficios mayores que los grandes y el gráfico en embudo es asimétrico.

### mir_epidemiologia_c024_r1 (bioestadistica)

**¿Qué conclusión está justificada por esta observación?**

- **A)** Se puede descartar heterogeneidad entre las intervenciones
- **B)** Queda demostrado que se ocultaron ensayos negativos
- ✅ **C)** Hay efectos de estudios pequeños que requieren investigar sus causas
- **D)** Debe excluirse automáticamente todo estudio pequeño

**Explicación:** La publicación selectiva es una posibilidad, junto con heterogeneidad clínica, diferencias metodológicas o azar.

**Descarte de distractores:**
- **A):** Las diferencias clínicas pueden contribuir a la asimetría.
- **B):** El gráfico no identifica una causa única.
- **D):** El tamaño aislado no justifica la exclusión.

[← Volver al índice](LEEME.md)
