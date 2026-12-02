---
title: "Guía de estudio para la defensa"
subtitle: "Francisca Neira · Identificación del problema, modelo de negocio CANVAS, factibilidad económica y diapositivas de respaldo"
author: "Proyecto Aurora · Informe Final 1.8-rc"
date: "Diciembre de 2026"
lang: es-CL
---

# Tu parte en la presentación

| Diapositiva | Tema | Tiempo aproximado | Dónde estudiarlo en el informe |
|---|---|---|---|
| 2 | Identificación del problema | 45 s | Cap. II: 2.1.1 a 2.2.2 (pp. 4–8) |
| 3 | Soluciones existentes y diferenciación | 40 s | 4.8 (p. 23); Tabla 6 |
| 4 | Modelo de negocio CANVAS | 60 s | 4.8 (p. 23) y cap. XIV (pp. 120–126); Tablas 40, 57, 58 y 62 |
| 12 | Factibilidad económica | 45 s | 14.2 y 14.3 (pp. 121–126); Tablas 58, 61, 62 y 63 |
| 13 | Demanda y sensibilidad | 40 s | 14.1 (p. 120) y 14.3; Tablas 57 y 63 |
| 16 a 31 | Diapositivas de respaldo (todo el equipo) | Solo si preguntan | Ver la Parte 4 de esta guía |

Las notas del orador de cada diapositiva tienen el guion. Esta guía explica el contenido para que puedas responder
preguntas sin depender del guion.

> **Regla de oro.** Decir solo lo que está en el informe. La IA es un prototipo sin validación clínica; no hay piloto ni
> acuerdo firmado con una institución; la proyección de demanda es un supuesto no validado. Si no sabes algo, di que no
> está en el alcance del proyecto o que no se midió.

# Parte 1. Identificación del problema (diapositivas 2 y 3)

## 1.1 Qué hay que transmitir

El problema **no es solo que falte un software**: es la ausencia de una solución integrada que centralice la información
de pacientes y casos con sospecha de cáncer de mama, organice su priorización con criterios explícitos y permita seguir
el caso, con indicadores para gestionar el proceso (2.1.2).

## 1.2 Contexto de la organización (2.1.1)

- **Proyecto Aurora** es un emprendimiento de salud digital con modelo **SaaS B2B**, dirigido a clínicas privadas y
  centros médicos.
- **Equipo:** Francisca Neira, jefa de proyecto y gestión documental; Felipe Campos, backend, base de datos e
  integración de IA; Juan Francisco Meneses, frontend, infraestructura y despliegue.
- **Institución de referencia:** Nueva Clínica Cordillera (holding Red Interclínica). Manifestó interés, pero **no existe
  compromiso contractual ni comercial**: no es cliente ni hubo piloto. Por eso no se describe su organización interna ni
  sus procesos, y el diagnóstico no es una auditoría de sus procedimientos.

## 1.3 Diagnóstico: tres ámbitos (2.1.1.2)

Se hizo con revisión documental, investigación del proceso de atención del cáncer de mama y análisis de requerimientos
del equipo. Actores: personal administrativo, médicos y responsables de gestión.

1. **Administración de información clínica:** antecedentes, exámenes e imágenes distribuidos entre distintos sistemas o
   medios; cuesta consolidarlos y seguir el caso.
2. **Priorización y seguimiento:** sin herramientas integradas no hay criterios estandarizados para distinguir los casos
   que requieren revisión preferente.
3. **Información para la gestión:** sin indicadores consolidados no se pueden ver estados, prioridades ni tiempos por
   etapa, ni detectar desviaciones.

## 1.4 Impacto y relevancia (2.2.1)

- **GLOBOCAN 2024:** en Chile, cerca de **5.141 casos nuevos** de cáncer de mama al año (el más frecuente en mujeres,
  18,5% de sus cánceres), **1.829 muertes** y 20.209 casos prevalentes a cinco años. La referencia completa está en el
  capítulo XIV (International Agency for Research on Cancer, 2026); en el capítulo II todavía falta completarla.
- **GES:** el cáncer de mama tiene Garantías Explícitas en Salud con plazos máximos: **45 días** para confirmar el
  diagnóstico desde la sospecha, **45 días** para la etapificación y **30 días** para iniciar el tratamiento. La
  referencia normativa está marcada como pendiente en el informe.
- **Cuidado al decirlo:** cumplir los plazos GES depende de muchos factores clínicos y organizacionales; no se puede
  atribuir solo a una plataforma (el informe lo dice explícitamente).

## 1.5 Complejidad del problema (2.2.2)

Es **multidimensional**:

| Dimensión | Qué exige |
|---|---|
| Clínica | Criterios de priorización separados de la evaluación profesional; que lo automático no se lea como diagnóstico |
| Tecnológica | Gestionar información estructurada e imágenes; incorporar IA sin comprometer los registros |
| Seguridad | Confidencialidad, integridad, disponibilidad y trazabilidad; autenticación y roles |
| Organizacional | Cambia cómo se registran y supervisan los casos; adaptación de los usuarios |
| Normativa | Derechos de los pacientes y protección de datos sensibles de salud |

## 1.6 La solución propuesta

Una plataforma web que gestiona pacientes, casos, exámenes e imágenes; prioriza con un **módulo de triage configurable
por los médicos**; entrega reportes con firma e indicadores, y usa el análisis automatizado solo como un insumo. **La
evaluación y la decisión diagnóstica siguen siendo del profesional de salud.**

## 1.7 Soluciones existentes y diferenciación (4.8, Tabla 6)

**Productos comerciales de IA para mamografía (CADe/CADx):**

- **Transpara** (ScreenPoint Medical): autorización 510(k) de la FDA en 2018 y marcado CE.
- **Lunit INSIGHT MMG:** 510(k) de la FDA en 2021, con marcado CE y aprobación en más de 35 países.
- **ProFound AI** (iCAD): analiza tomosíntesis y asigna una puntuación de malignidad para ordenar la lista de lectura.

Analizan la imagen, marcan hallazgos y dan un puntaje por examen; requieren integración con PACS y DICOM y se venden con
licencia comercial.

**Evidencia sobre priorizar con IA:** favorable pero acotada. MASAI (ensayo aleatorizado): detección similar o superior
a la doble lectura con **44% menos lecturas**. Dembrower et al. (2020): en 7.364 mujeres, derivar los exámenes de muy
bajo puntaje fuera de la lectura habría reducido la carga de lectura en más de la mitad. Freeman et al. (2021, revisión para el Reino
Unido): calidad metodológica baja; la evidencia aún no permite juzgar la exactitud de la IA en tamizaje.

| Dimensión | Productos CADe/CADx | Proyecto Aurora |
|---|---|---|
| Objeto | Analizar la imagen | Gestionar el caso completo |
| Priorización | Puntaje de la imagen | Reglas clínicas configurables (BI-RADS, síntomas, antecedentes, edad) + el modelo como insumo |
| Integración | PACS, estaciones de lectura, DICOM | Navegador web; sin HIS, RIS ni PACS (DICOM pendiente) |
| Regulación | FDA 510(k) y marcado CE | Prototipo sin autorización ni validación clínica |
| Trazabilidad | Según el producto | Consentimiento versionado, derechos de titulares, bitácora |
| Costo | Licencia comercial | Código abierto; suscripción de $1.200.000 mensuales |

**La frase clave del informe:** la innovación **no está en el algoritmo** (que reutiliza modelos conocidos), sino en la
**integración**: un flujo completo que une el registro clínico, la privacidad y una priorización explicable y
configurable, que acepta la IA como complemento sin depender de ella. Apunta a **establecimientos medianos sin PACS
avanzado**, para los que un producto CADe es una barrera de costo e integración. Su valor debe demostrarse en un piloto.

## 1.8 Preguntas probables

| Pregunta | Respuesta |
|---|---|
| ¿Hicieron un levantamiento en la clínica? | No. No hay documentación interna de Nueva Clínica Cordillera; el diagnóstico se basa en revisión documental, investigación y consultas informales. Sus procesos deben verificarse en un levantamiento posterior |
| ¿La clínica es cliente? | No. Es institución de referencia: manifestó interés, sin compromiso formal. El hito de confirmación del 31-10 no se cumplió |
| ¿Por qué alguien compraría Aurora si existe Transpara? | No compite en el algoritmo: gestiona el caso completo, prioriza con reglas que configuran los médicos y no exige PACS. Apunta a clínicas medianas para las que un CADe es caro y difícil de integrar |
| ¿Aurora reduce los plazos GES? | Puede ayudar a organizar y seguir los casos, pero cumplir los plazos depende de muchos factores; no se mide sin un piloto (K4) |
| ¿La IA diagnostica? | No. Es un insumo más del triage; el médico revisa, valida cada resultado y decide |

# Parte 2. Modelo de negocio CANVAS (diapositiva 4)

> **Importante:** el informe **no tiene un CANVAS**. La diapositiva lo arma con datos del informe (4.8 y capítulo XIV) y
> lo dice al pie. Actividades, recursos, relación y canales son deducidos: revísalos y ajústalos si el equipo lo ve
> distinto.

| Bloque | Contenido | Fuente |
|---|---|---|
| **Segmentos de clientes** | Clínicas privadas medianas con imagenología propia (regiones Metropolitana, Valparaíso y Biobío), centros de diagnóstico mamario y centros oncológicos. Mercado disponible: **121 instituciones privadas** de atención cerrada (Clínicas de Chile A.G., 2025) | 14.1 |
| **Propuesta de valor** | Gestión del caso completo con priorización configurable por los médicos; IA como apoyo validado por el médico; funciona en el navegador sin HIS, RIS ni PACS | 4.8 |
| **Canales** | Venta directa a instituciones, partiendo por la red de la institución de referencia; servicio web por suscripción | 14.1 |
| **Relación con clientes** | Soporte de lunes a viernes, 08:00 a 20:00, con niveles de servicio | Tabla 40 |
| **Fuentes de ingresos** | Suscripción de **$1.200.000 mensuales** por establecimiento; de 5 clientes ($72 millones) en el año 1 a 26 ($374,4 millones) en el año 5 | Tabla 57 |
| **Recursos clave** | Plataforma y modelo propios; datos públicos CBIS-DDSM y CMMD; equipo de tres; infraestructura en AWS | Caps. IX y X |
| **Actividades clave** | Desarrollo y mantención; implementación y soporte; validación del modelo | Cap. XIII |
| **Socios clave** | AWS; Nueva Clínica Cordillera como institución de referencia (sin acuerdo); médicos revisores | Caps. II y X |
| **Estructura de costos** | Inversión inicial de $70.000.000; costos operacionales de $108 a $174 millones al año; prototipo de $47.074.638 | Tablas 58, 61 y 62 |

**Por qué ese precio (14.1):** se fundamenta en el valor de ordenar la carga de lectura (ensayo MASAI). Aurora prioriza,
no reemplaza la lectura, así que su beneficio efectivo se medirá en un piloto (K4).

**Preguntas probables:** «¿Cómo llegan a los primeros 5 clientes?» Por la institución de referencia y las clínicas de su
red (supuesto de la Unidad 2, sin compromiso formal). «¿Por qué suscripción?» Es un servicio web (SaaS B2B): el cliente
no compra servidores ni licencias y paga mensualmente por establecimiento.

# Parte 3. Factibilidad económica (diapositivas 12 y 13)

## 3.1 Costo del prototipo (14.2.1, Tabla 58): $47.074.638 en 8 meses

| Partida | Monto (CLP) | Cómo se calculó |
|---|---|---|
| Recursos humanos, licencias y operación | 30.353.000 | Remuneraciones por rol × meses ($21.900.000) + licencias GitHub Team, Figma y Microsoft 365 ($1.203.000) + oficina, internet, servicios, movilidad e insumos ($7.250.000) |
| Equipamiento | 4.866.710 | Tres estaciones de trabajo, monitores, disco, router y UPS ($3.636.710, Tabla 60) + mobiliario ($1.230.000) |
| Infraestructura cloud | 2.440.000 | Unos 10 meses de un piloto a $237.256 mensuales |
| Contingencia (25%) | 9.414.928 | 25% de la suma anterior |
| **Total** | **47.074.638** | |

**Ojo:** es una **valoración a precios de mercado**, no un registro de gastos reales. El software base no tiene costo de
licencia porque es de código abierto.

**Costo real de la nube hoy:** la demostración cuesta cerca de **USD 26 al mes** y se paga con **créditos de AWS**
(USD 180 en total, saldo de USD 177,53 al 16-11-2026, vigentes hasta el 10-05-2027): no ha habido desembolso. El piloto
estimado en la Unidad 2 costaría USD 241,09 al mes (Tabla 59).

**Costos no presupuestados para una fase comercial:** licencia comercial de YOLO (AGPL-3.0) o su reemplazo, e
infraestructura de inferencia en la nube.

## 3.2 Supuestos del flujo de caja (Tabla 61)

| Supuesto | Valor |
|---|---|
| Horizonte | 5 años |
| Inversión inicial | $70.000.000 |
| Activos depreciables | $33.300.000; depreciación lineal de $7.525.000 al año |
| Valor de desecho | $8.000.000 en el año 5 |
| Tasa de descuento | **14%** (costo de capital: 70% capital propio y 30% crédito bancario) |
| Impuesto | 27% (régimen general de primera categoría; las pérdidas se imputan a años siguientes) |
| Costos operacionales | De $108 a $174 millones al año |
| Ingresos | Clientes × $1.200.000 × 12 meses (año 1: 5 × $14,4 millones = $72 millones) |

## 3.3 Flujo de caja (Tabla 62), en millones de pesos

| Concepto | Año 0 | Año 1 | Año 2 | Año 3 | Año 4 | Año 5 |
|---|---|---|---|---|---|---|
| Ingresos | — | 72,0 | 144,0 | 259,2 | 316,8 | 374,4 |
| Costos operacionales | — | −108,0 | −120,0 | −138,0 | −156,0 | −174,0 |
| Flujo neto | −70,0 | −36,0 | 24,0 | 97,8 | 119,4 | 156,3 |
| Flujo acumulado | −70,0 | −106,0 | −82,0 | 15,8 | 135,2 | 291,6 |

En el año 2 no se paga impuesto porque la pérdida del año 1 se imputa contra la utilidad.

## 3.4 Indicadores y cómo se calculan

- **VAN = −I₀ + Σ FNₜ ÷ (1 + r)ᵗ** con r = 14%:
  −70,0 − 36,0/1,14 + 24,0/1,14² + 97,8/1,14³ + 119,4/1,14⁴ + 156,3/1,14⁵
  = −70,0 − 31,6 + 18,5 + 66,0 + 70,7 + 81,2 ≈ **$134,8 millones** (exacto: $134.801.449).
- **TIR = 45,0%**: la tasa que hace VAN = 0. Como es mayor que 14%, el proyecto es conveniente.
- **Período de recuperación = 2,84 años**: al final del año 2 faltan $82 millones y el año 3 aporta $97,8 millones:
  2 + 82,0 ÷ 97,8 = **2,84** (sin descontar).

## 3.5 Demanda y sensibilidad (14.1, Tablas 57 y 63)

| Año | Clientes | Penetración del mercado disponible (121) | Ingresos (CLP) |
|---|---|---|---|
| 1 | 5 | 4,1% | 72.000.000 |
| 2 | 10 | 8,3% | 144.000.000 |
| 3 | 18 | 14,9% | 259.200.000 |
| 4 | 22 | 18,2% | 316.800.000 |
| 5 | 26 | 21,5% | 374.400.000 |

| Escenario | VAN (CLP) | TIR | Recuperación |
|---|---|---|---|
| Base | 134.801.449 | 45,0% | 2,84 años |
| Precio +20% ($1.440.000) | 242.627.165 | 66,7% | 2,34 años |
| Precio −20% ($960.000) | 26.375.349 | 20,6% | 3,74 años |
| Costos operacionales +20% | 65.418.521 | 28,6% | 3,39 años |
| **Clientes −30%** (4, 7, 13, 15 y 18) | **−24.256.743** | 7,4% | 4,46 años |
| Tasa de descuento 12% | 151.203.074 | 45,0% | 2,84 años |
| Tasa de descuento 18% | 106.182.765 | 45,0% | 2,84 años |

**La conclusión que hay que decir:** la variable crítica es la **demanda**. El VAN sigue positivo mientras se capte al
menos el **75,2%** de los clientes proyectados; con 30% menos clientes deja de ser conveniente. Como la demanda del año 1
descansa en instituciones sin compromiso formal, la IA no tiene validación clínica y la licencia de YOLO no está
costeada, los indicadores son **un escenario de planificación condicionado a un piloto**, no una proyección comprometida.

## 3.6 Beneficio esperado (14.1)

En el ensayo aleatorizado **MASAI**, la lectura apoyada por IA detectó **6,1 cánceres por cada 1.000 mujeres**, frente a
**5,1** con la doble lectura habitual, y redujo en **44%** las lecturas de los radiólogos (Lång et al., 2023). Aurora
prioriza la cola y no reemplaza la lectura, así que su beneficio real se medirá en un piloto con el indicador **K4**
(reducción del tiempo de priorización ≥ 50% a 6 meses).

## 3.7 Preguntas probables

| Pregunta | Respuesta |
|---|---|
| ¿El costo del prototipo es lo que gastaron? | No. Es una valoración a precios de mercado; la nube se pagó con créditos de AWS |
| ¿De dónde sale la tasa de 14%? | Costo promedio ponderado de capital: 70% capital propio y 30% crédito bancario |
| ¿Por qué la TIR no cambia con la tasa de descuento? | La TIR no depende de la tasa: es la que hace el VAN igual a cero. Por eso solo cambia el VAN (151,2 con 12% y 106,2 con 18%) |
| ¿Qué pasa si venden menos? | Es el escenario crítico: con 30% menos clientes el VAN es negativo (−$24,3 millones). Se necesita al menos el 75,2% de la demanda proyectada |
| ¿Cómo validan la demanda? | Con un piloto en una institución de salud. Es la recomendación principal del informe |
| ¿Qué costos faltan? | La licencia comercial de YOLO (o su reemplazo) y la inferencia en la nube (cerca de USD 28 al mes en una t4g.medium con CPU) |
| ¿Cuál es el beneficio para la clínica? | Ordenar la carga de lectura: la evidencia (MASAI) muestra más detección con menos lecturas. En Aurora debe medirse en un piloto |

# Parte 4. Diapositivas de respaldo (todo el equipo)

## 4.1 Levantamiento y análisis de requerimientos (cap. III, pp. 10–17)

- **Instrumentos (3.1.1):** revisión bibliográfica y de proyectos similares; reuniones del equipo; consultas informales con
  perfiles clínicos y administrativos. **No fueron entrevistas estructuradas ni son una validación formal.**
- **Historias de usuario (Tabla 1):** 12, priorizadas con MoSCoW: 7 Must (HU01–HU05, HU09, HU11), 4 Should (HU06, HU08,
  HU10, HU12) y 1 Could (HU07).
- **Requerimientos (Tablas 4 y 5):** 9 funcionales (RF01 acceso por rol, RF02 pacientes y consentimiento, RF03 casos,
  RF04 imágenes, RF05 triage, RF06 reporte firmado, RF07 dashboard, RF08 IA identificando lo simulado, RF09 derechos de
  titulares) y 5 no funcionales (seguridad, escalabilidad, **rendimiento p95 ≤ 3 s**, disponibilidad, trazabilidad).
- **Trazabilidad (Tabla 50):** cada requisito se vincula con historias, casos de uso y casos de prueba (ISO/IEC/IEEE 29148).

## 4.2 Objetivo general y específicos (5.3, p. 33; cumplimiento en cap. XVI)

**General:** desarrollar y evaluar un prototipo funcional de una plataforma web que centralice la gestión inicial de
pacientes y casos con sospecha de cáncer de mama, con triage, reportes e indicadores, control de acceso y protección de
la información, sin sustituir la evaluación médica. **Cumplido en desarrollo y evaluación técnica; la evaluación
clínica no se acredita.**

| N.º | Objetivo específico | Resultado |
|---|---|---|
| 1 | Arquitectura por capas | Monolito modular con la IA desacoplada |
| 2 | Autenticación y autorización por rol | Implementada y con pruebas |
| 3 | Pacientes, casos e imágenes | Implementado y verificado |
| 4 | Triage con revisión profesional | Implementado; parámetros sin validación clínica |
| 5 | Reportes e indicadores | Implementado; sin medición en operación real |
| 6 | Documentar y evaluar la IA | Documentado; AUC 0,838; sin validación clínica |
| 7 | Seguridad, trazabilidad y respaldo | Implementado; falta copia fuera de AWS |

## 4.3 Justificación de la metodología (6.1, pp. 36–39; Tablas 7 a 10)

**Scrumban**: planificación por hitos a nivel de proyecto (línea base, control de cambios) y ejecución en sprints con
tablero Kanban y límites de trabajo en curso.

| Criterio (peso) | Scrumban | Scrum | Kanban |
|---|---|---|---|
| Ajuste a hitos académicos fijos (30%) | 5 | 4 | 2 |
| Flexibilidad ante cambios (25%) | 5 | 4 | 5 |
| Documentación formal por entrega (20%) | 4 | 3 | 2 |
| Manejo de la incertidumbre de la IA (25%) | 4 | 4 | 5 |
| **Total** | **4,55** | 3,80 | 3,50 |

Resultado: desarrollo cerrado en el plazo, con **11 días de desfase en el Sprint 7**.

## 4.4 KPI y SLA (cap. XI, pp. 94–98; Tablas 38 a 41)

**11 KPI SMART.** Los que más preguntan:

- **K1** tiempo de triage ≤ 5 min · **K2** respuesta p95 ≤ 3 s (en AWS: 2.308 ms con 25 usuarios, 14.979 ms con 100)
- **K3** disponibilidad ≥ 99% mensual (medición desde el 24-11-2026) · **K4** reducción del tiempo de priorización ≥ 50%
  (requiere piloto)
- **K5** desempeño del modelo: exactitud ≥ 0,85 con al menos 30 imágenes, frente a la validación médica (sin muestra real)
- **K6** sobrescritura médica ≤ 20% · **K11** reportes con firma 100% (cumplido por diseño)

Ningún KPI tiene medición en operación real: no hay piloto.

**3 SLA propuestos (no firmados):** SLA-01 gestión de casos (alta, p95 ≤ 3 s, RTO 4 h / RPO 24 h); SLA-02 triage y cola
(alta, triage ≤ 5 min); SLA-03 reportes y métricas (media, RTO 24 h). Todos con 99% de disponibilidad, servicio 24/7,
soporte de lunes a viernes de 08:00 a 20:00 y mantenimiento los domingos de 02:00 a 05:00.

## 4.5 Plan de implementación y puesta en marcha (cap. XIII, pp. 114–118)

- **Disponibilidad (13.1, Tabla 52):** meta 99% mensual (máximo unas 7,3 h sin servicio). Reinicio automático de
  contenedores, respaldo diario, chequeo cada minuto. Responsables: Juan (infraestructura), Felipe (aplicación y
  triage), Francisca (comunicación con la institución).
- **Continuidad (13.2, Tablas 53 y 54):** RTO 4 h y RPO 24 h para los servicios críticos; escenarios: caída de la
  instancia, corrupción de datos (restauración probada), compromiso de credenciales (script de rotación), caída de la
  región (sin copia externa: RTO de 24 a 48 h).
- **Mantención (13.3, Tablas 55 y 56):** 7 elementos de configuración con responsable; versiones con **Semantic
  Versioning**; cambios mediante solicitud, evaluación de impacto y pull request con revisión; incidentes P1 a P4 (P1:
  respuesta ≤ 1 h, restablecimiento ≤ 4 h).

## 4.6 Complementarias (por si preguntan)

- **Pruebas (cap. XII):** 340 de 340 aprobadas, 97% de cobertura (servicios 94,5%), 0 hallazgos de análisis estático,
  escaneo OWASP ZAP sin riesgos altos.
- **Rendimiento:** en AWS la meta de 3 s se cumple hasta 25 usuarios; con 100, p95 de 14.979 ms y 0 errores. La 2.12.0
  pasó de 23,4 a 94,6 solicitudes por segundo en local (p95 de 2.532 ms con 100); está desplegada desde el 02-12-2026 (2.12.1), pero **falta medirla en AWS**.
- **IA (10.7.1):** CNN ResNet18 (probabilidad) + YOLO11s (masas). Con división por paciente: AUC 0,838, sensibilidad 0,849
  y especificidad 0,641 con umbral 0,35. Sin validación clínica.
- **Riesgos (Tabla 69):** altos: R4 desempeño del modelo, R10 falsos negativos, R11 filtración de datos, R15 métricas
  optimistas. Materializados: R12 falta de compromiso de la institución, R14 retraso del SLA.
- **Factibilidad (Tabla 64):** VAN $134.801.449, TIR 45,0%, recuperación 2,84 años; condición: captar al menos el 75,2% de
  los clientes proyectados.

# Lista para repasar antes de la defensa

- [ ] Explicar el problema en 30 segundos: falta de una solución integrada para centralizar, priorizar y seguir los casos.
- [ ] Decir las cifras: 5.141 casos y 1.829 muertes al año (GLOBOCAN 2024); plazos GES de 45, 45 y 30 días.
- [ ] Explicar que Nueva Clínica Cordillera es institución de referencia, sin compromiso formal.
- [ ] Explicar la diferenciación: la innovación está en la integración, no en el algoritmo.
- [ ] Recorrer los 9 bloques del CANVAS y advertir que se armó con datos del informe.
- [ ] Desglosar el costo del prototipo ($47.074.638) y aclarar que es una valoración.
- [ ] Calcular el período de recuperación (2 + 82,0 ÷ 97,8 = 2,84) y explicar VAN y TIR.
- [ ] Decir la condición de viabilidad: al menos el 75,2% de los clientes proyectados.
- [ ] Explicar el beneficio con MASAI y que en Aurora se mide en un piloto (K4).
- [ ] Tener claros los límites: IA sin validación clínica, sin piloto, demanda no validada, licencia de YOLO sin costear.
