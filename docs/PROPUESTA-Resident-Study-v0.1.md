# Propuesta — Resident Study v0.1 (5 dic 2026)

Estado: **construida** (5 dic 2026, «Adelante con TyO»). Contenido en borrador hasta la aprobación del médico.

## Qué es
Plataforma de estudio **offline-first** para **residentes y especialistas**, con la misma arquitectura e interfaz Base44 que Resident Assist: un Study Hub y un módulo por especialidad, cada uno con su temario.

- **Residentes:** temario por año (R1–R4) basado en el Plan Único de Especializaciones Médicas (PUEM) de la especialidad. Cada tema se puede marcar como visto, dominado o por repasar.
- **Especialistas:** modo «Certificación / recertificación» (repaso del temario del Consejo de la especialidad) y una sección **«Qué cambió»** con las actualizaciones de guías del año (por ejemplo, lo que ya se aplicó en MG v1.6.x: ACC/AHA 2026, ADA 2026, KDIGO).

## Decisiones por defecto
| Tema | Decisión |
|---|---|
| Dónde vive | Mismo repo y origen: `residentassist.app/apps/study/`, un solo motor; el contenido de cada especialidad vive en `apps/study/contenido/<id>/` (así cada especialidad nueva solo agrega JSON) |
| Datos del usuario | Claves nuevas `ra_v1_study_*` (avance, tarjetas, resultados). Compartido: `theme`, `med_*`, `conn_mode`/`proxy_*` sin cambios |
| Contenido | Un archivo JSON por tema en `study/<id>/temas/`, guardado en caché por el `sw.js` del módulo al abrirlo (no en `localStorage`) |
| Especialidad piloto | **TyO** (Traumatología y Ortopedia): es la especialidad del autor, quien puede validar cada tema. Segunda: MI |
| Diseño | Base44 (oscuro `#0b0b0c`, dorado `#d6a540`, papel `#f6f3ee`), `ra-ds-1.0.css`, 5 pestañas: Inicio · Temario · Repaso · Simulacro · Ajustes |
| IA | Opcional, solo para «Explícalo tú». Sin datos de pacientes. Puede requerir que el puente reconozca `specialty: "study-tyo"` (cambio en `tyoassist-v29`, versión aparte) |
| Respaldo | Cifrado igual que las apps (AES-GCM 256, PBKDF2 600,000), propio de Study, no pisa a las demás |

## Métodos de estudio por tema (v0.1 = los 4 primeros)
1. **Resumen** con guía citada (nombre y año), puntos clave y «POR PRECISAR» donde falte verificar.
2. **Tarjetas con repetición espaciada** (algoritmo SM-2, local).
3. **Cuestionario** de caso clínico con explicación de cada opción.
4. **Caso clínico interactivo** con decisiones ramificadas.
5. (v0.2) Algoritmos/diagramas de decisión.
6. (v0.2) Escuchar el resumen (`speechSynthesis`, sin internet).
7. (v0.3) «Explícalo tú» con revisión por IA.
8. (v0.3) Simulacro cronometrado y mapa de temas débiles.

Base pedagógica: práctica de recuperación, repetición espaciada e intercalado de temas. La app recomienda el método según los resultados de cada quien, no según «estilos de aprendizaje».

## Temas piloto TyO (10)
1. Fractura de cadera del adulto mayor
2. Fractura distal de radio
3. Fracturas expuestas (Gustilo-Anderson, antibiótico y tiempos)
4. Síndrome compartimental agudo
5. Lesión del ligamento cruzado anterior
6. Lumbalgia y hernia discal lumbar (banderas rojas)
7. Artritis séptica y osteomielitis
8. Displasia del desarrollo de la cadera
9. Abordaje del tumor óseo
10. Paciente politraumatizado: control de daños ortopédico

Cada tema: 1 resumen, 15–16 tarjetas, 10 preguntas y 1 caso interactivo. Contenido **original** a partir de GPC CENETEC, NOM y guías internacionales citadas; nada copiado de libros ni de bancos de preguntas comerciales. Revisión por `auditor-clinico` y aprobación escrita del médico antes de quitar la marca «Borrador».

## Puente con las apps de guardia
Botón «Estudiar este tema» en TyO Assist (y luego en las demás) que abre `study/<id>/#tema=<slug>`. Va en una versión aparte de cada app.

## Pruebas
- Autodiagnóstico propio de Study (esquema JSON válido de cada tema, SM-2, guardado/restaurado del avance, sin claves sin prefijo).
- `pruebas/e2e_ra.cjs` ampliado a `/study/`. Tema oscuro y claro, 390 px.

## Fuera de v0.1
Otras especialidades, IA, audio, simulacro, sincronización entre dispositivos.
