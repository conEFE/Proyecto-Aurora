# Handoff — Presentación de defensa del Informe Final (Proyecto Aurora)

**Fecha:** 27-11-2026 · **Rama:** `claude/bold-maxwell-13fkwp` · **Archivo vigente:** `Presentacion_Aurora_Informe_Final.pptx`
(31 diapositivas: 15 principales + 16 de respaldo; versión formal del 30-11-2026; la demostración se hace en vivo). Lee este documento antes de tocar la presentación.

## 1. Qué se pidió

- Una presentación **del Informe Final** (no de la Unidad 2), de unos **10 minutos**, que abarque todos los temas.
- **Estética:** la de la presentación de la Unidad 2 (`plantilla_u2.pptx`, subida por el usuario): portada INACAP,
  tarjetas grises `F2F2F2`, rosado `FBEDED`, rojo `C00000`, texto `535353`. Solo se usa como guía visual; la
  presentación de la U2 en sí «se verá después» (el usuario no pidió cambiarla).
- Se puede usar **más de una diapositiva por tema** si corresponde.
- **Pauta de la comisión** (texto del usuario). Contenido obligatorio:
  1. Identificación del problema: necesidad detectada, impacto y solución propuesta.
  2. Modelo de negocio CANVAS: sobre todo socios clave, segmentos de clientes, propuesta de valor, fuentes de
     ingresos y estructura de costos.
  3. Tecnologías seleccionadas.
  4. Evaluación y selección tecnológica, con al menos un ejemplo cualitativo y uno cuantitativo.
  5. Casos de uso principales y su relación con los requerimientos.
  6. Arquitectura e infraestructura: diagrama de infraestructura y componentes técnicos.
  7. Factibilidad económica: costos, beneficios y antecedentes de viabilidad.
  8. Demostración del software, ligada a los casos de uso.

  **Diapositivas de respaldo** para las preguntas de la comisión: levantamiento y análisis de requerimientos;
  objetivos general y específicos; justificación de la metodología; KPI y SLA; plan de pruebas y aseguramiento de
  calidad; plan de implementación y puesta en marcha.

## 2. Estructura actual (versión formal, 30-11-2026)

Pedido del usuario: que no parezca «hecha por Claude»: mantener el formato INACAP, formal y ceñida al informe. Se usa
**solo el marco de la plantilla** (portada, diseño «2_Contenido» con barras, logo y pie, y cierre). El contenido es
texto en párrafos o viñetas simples, tablas y figuras con la **numeración y la fuente del informe**. Se eliminaron las
tarjetas con íconos, los títulos en mayúsculas, las cifras gigantes, las flechas entre recuadros y la frase roja de
remate en cada diapositiva.

| # | Pauta | Diapositiva | Fuente en el informe |
|---|---|---|---|
| 1 | — | Portada «Informe final» | — |
| 2–3 | Problema | Identificación del problema · Soluciones existentes y diferenciación | Cap. II · Tabla 6 |
| 4 | CANVAS | Modelo de negocio CANVAS (tabla de 9 bloques) | Cap. IV y XIV (Tablas 40, 57, 58, 62) |
| 5–7 | Tecnologías | Tecnologías seleccionadas · Evaluación: pesos por AHP (matriz por pares, consistencia, fórmula) · Matriz de decisión ponderada completa con ejemplo de cálculo, robustez y criterio cualitativo | Tablas 20 a 27 |
| 8–9 | Casos de uso | Figura 8 con actores · Casos de uso y requerimientos | Figura 8; Tablas 4, 29 y 50 |
| 10–11 | Arquitectura | Figura 13 · Figura 12 (infraestructura en AWS) | Cap. X |
| 12–13 | Factibilidad | Costo, VAN, TIR, flujo (gráfico nativo), supuestos y beneficio esperado (ensayo MASAI) · Demanda y sensibilidad | Cap. XIV; Tablas 57, 58, 61, 62 y 63 |
| 14 | — | Conclusiones y recomendaciones principales | Cap. XVI |
| 15 | — | Gracias | — |
| 16–31 | Respaldo | Separador · Levantamiento de requerimientos · Requerimientos funcionales y no funcionales · Objetivos · Metodología · KPI · SLA · Plan de implementación: disponibilidad · continuidad · mantención (cap. XIII) · complementarias: Pruebas · Rendimiento · Componente de IA · Matriz de riesgos · Carta Gantt · Síntesis de factibilidad | Cap. III; Tablas 1, 4, 5, 8, 38, 40–44, 47, 48, 52–56, 64 y 69; Figuras 14 y 15 |

## 3. Cómo se genera

```bash
python3 generar_presentacion.py
```

Un solo script: abre `plantilla_u2.pptx`, deja la portada y el cierre, crea las diapositivas con el diseño
«2_Contenido» y las rellena con `nueva`, `texto` (párrafos, viñetas `("•", …)` y subtítulos `("h", …)`), `tabla`
(encabezado rojo `C00000`, filas alternas blanco y `F2F2F2`), `figura` (leyenda y fuente del informe) y `pie`.
Figuras desde `../figuras/` (incluidas las capturas `capturas_2.10.2/` y `capturas_2.11.0/`). Validación con
`scripts/office/validate.py` de la skill pptx y revisión visual convirtiendo a PDF con LibreOffice. La plantilla mide
26,67 × 15 in: los puntos se ven la mitad de grandes que en una diapositiva estándar (cuerpo 20–24 pt).

## 4. Decisiones y cuidados

- **Todo dato sale del Informe Final (1.8-rc)** y cada diapositiva cita su tabla o figura. Si el informe cambia
  (pendientes del equipo, PC-01 con la 2.12.0, diagramas de AWS), actualizar el script y regenerar.
- **El informe no tiene un CANVAS**: se armó con sus datos (cap. IV y XIV) y se rotula «Elaboración propia a partir
  de los capítulos IV y XIV». Actividades, recursos, relación y canales son derivados: **el equipo debe revisarlos**.
- Las cifras de GLOBOCAN y los plazos GES (diapositiva 2) tienen en el informe la marca «[FALTA INFORMACIÓN…]»:
  completar la referencia antes de la defensa.
- Rendimiento: se dice que la meta de 3 s con 100 usuarios no se cumple en AWS (2.10.2) y que la 2.12.0 solo se midió
  en local.
- No presentar la IA como validada; el piloto y el acuerdo con una institución no se concretaron.

## 5. Pendiente / ideas para seguir

- Revisión del equipo: CANVAS (bloques derivados), roles, guion de la demo y tiempos.
- Si la demo en vivo cuenta dentro de los 10 minutos, recortar el bloque principal (p. ej. fusionar 13 y 14).
- Tras desplegar la 2.12.0 y repetir PC-01 en AWS: actualizar la diapositiva de rendimiento, la cifra de versión y las
  conclusiones (y el informe, con `../trabajo/pendientes_equipo.json`).
- Opcional: video corto de respaldo de la demostración.
- La presentación de la U2 se revisará después (pedido del usuario).

## 6. Historia

- 1.ª versión (26-11): 13 diapositivas temáticas; reemplazada.
- 2.ª versión (26-11): según la pauta, 12 + 13 de respaldo.
- 3.ª versión (26-11): más de una diapositiva por tema donde corresponde: 16 + 12.
- 4.ª versión (30-11, vigente): formal, solo el marco de la plantilla, contenido en tablas y figuras del informe. Sin
  diapositivas de demostración (se hace en vivo, pedido del equipo). Revisión diapositiva por diapositiva contra el
  informe (30-11): actores de casos de uso según la Tabla 29, beneficios en la factibilidad, levantamiento y plan de
  implementación completos, riesgos y Gantt en el respaldo; evaluación tecnológica en dos diapositivas con el método AHP y la
  matriz completa (01-12): 15 + 16.
