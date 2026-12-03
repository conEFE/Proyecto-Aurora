---
title: "Guía de estudio para la defensa"
subtitle: "Juan Francisco Meneses · Tecnologías seleccionadas, casos de uso principales y diapositivas de respaldo"
author: "Proyecto Aurora · Informe Final 1.8-rc"
date: "Diciembre de 2026"
lang: es-CL
---

# Tu parte en la presentación

| Diapositiva | Tema | Tiempo aproximado | Dónde estudiarlo en el informe |
|---|---|---|---|
| 5 | Tecnologías seleccionadas | 30 s | 9.2 y 9.2.1 (pp. 64–66); 6.4.2 (p. 45); Tablas 26, 27, 28, 33 y 60 |
| 8 | Casos de uso principales | 35 s | 10.2 (p. 75); Figura 8 |
| 9 | Casos de uso y requerimientos | 40 s | 10.2 (p. 75), 3.1.7 (p. 16) y cap. XII; Tablas 4, 29 y 50; especificación en los anexos |
| 16 a 31 | Diapositivas de respaldo (todo el equipo) | Solo si preguntan | Ver la Parte 3 de esta guía |

Las notas del orador de cada diapositiva tienen el guion. Esta guía explica el contenido para que puedas responder
preguntas sin depender del guion.

> **Regla de oro.** Decir solo lo que está en el informe. La IA es un prototipo sin validación clínica; la versión 2.12.1
> (desplegada el 02-12-2026) aún no se mide con carga en AWS; la prueba de carga con 100 usuarios no cumple la meta en AWS; no hay piloto. Si no sabes algo, di
> que no está en el alcance del proyecto o que no se midió.

# Parte 1. Tecnologías seleccionadas (diapositiva 5)

## 1.1 Qué hay que transmitir

Un stack de **código abierto**, maduro y documentado, elegido con la matriz de decisión ponderada que presenta Felipe
(diapositivas 6 y 7). El licenciamiento del software base es **nulo**.

## 1.2 El stack por capa (Tabla 26)

| Capa | Tecnología y versión | Para qué se usa |
|---|---|---|
| Lenguajes | Python 3.12; TypeScript 5.5 | Backend e IA; frontend tipado |
| Frontend | React 18.3, React Router 7, Vite 5.4, Tailwind CSS 3.4, Radix UI | Interfaz de página única, rutas, construcción y estilos |
| Reportes | jsPDF 4.2 y jspdf-autotable 5.0 | Reportes PDF generados en el navegador |
| Backend | FastAPI 0.135, Starlette, Uvicorn | API REST, documentación OpenAPI y servidor ASGI |
| Acceso a datos | SQLAlchemy 2.0, Alembic 1.13, psycopg2 | ORM, migraciones versionadas y reversibles, conexión a PostgreSQL |
| Validación | Pydantic 2.9 y pydantic-settings | Validación de datos de entrada y configuración por entorno |
| Seguridad | PyJWT, bcrypt, cryptography (Fernet) | Tokens de sesión, hash de contraseñas, cifrado de imágenes |
| Imágenes | Pillow; boto3 | Validación de imágenes; acceso a Amazon S3 |
| Base de datos | PostgreSQL 16 (Amazon RDS) | Datos relacionales; JSONB para el desglose y la configuración del triage |
| Servicio de IA | PyTorch 2.6 y torchvision (ResNet18); Ultralytics (YOLO); OpenCV; pydicom; FastAPI | Clasificación y localización en mamografías (prototipo) |
| Calidad | pytest, pytest-cov, moto, ruff, ESLint | Pruebas, cobertura, simulación de AWS y análisis estático |
| Despliegue | Docker, Docker Compose, Caddy, GitHub Actions | Contenedores, HTTPS automático, integración continua |
| Seguridad (pruebas) | OWASP ZAP | Escaneo pasivo del sitio y la API (24-11-2026: 0 riesgos altos) |
| Carga | Script propio (load_test.py); Locust no se adoptó | Pruebas de carga |
| Observabilidad | Amazon CloudWatch Logs | Registros de los contenedores. Prometheus y Grafana: planificados, **no implementados** |

## 1.3 Servicios TI (Tabla 27)

| Servicio | Para qué | Estado |
|---|---|---|
| GitHub | Versiones, revisión de código, tablero e integración continua | En uso |
| Figma | Diseño de interfaces | En uso |
| Microsoft 365 | Documentación y comunicación | En uso |
| AWS (EC2, RDS, S3, Secrets Manager, CloudWatch, Route 53) | Entorno de demostración | Desplegado |
| Let's Encrypt (con Caddy) | Certificados TLS | Desplegado |
| Tailscale | Red privada entre el servidor y el equipo con GPU | Desplegado (prototipo) |
| Cloudflare | DNS, CDN y DDoS | Planificado en la Unidad 2; **no adoptado** |

## 1.4 Hardware (Tablas 33 y 60)

- **Cotización para tres estaciones de trabajo: $3.636.710** (octubre de 2026, con IVA): 3 notebooks Lenovo LOQe
  (Ryzen 7, 16 GB, RTX 3050) a $948.490 c/u, 3 monitores ASUS de 24" a $103.090 c/u, disco SSD externo Kingston de
  2 TB ($309.290), router TP-Link ER605 ($48.990) y UPS APC de 1000 VA ($123.690).
- **Equipo con GPU para la IA** (de un integrante, sin costo para el proyecto): HP Victus 16, Intel Core i7-11800H,
  16 GB de RAM, **NVIDIA RTX 3060 Laptop de 6 GB**, SSD de 512 GB y 1 TB. Se usó para entrenar el modelo y hoy ejecuta
  el servicio de inferencia, conectado por Tailscale. El informe advierte que depender de un equipo personal no es
  adecuado para un piloto.

## 1.5 Cómo se integran las herramientas (9.2.1, Tabla 28)

| Origen → destino | Contrato |
|---|---|
| React → API FastAPI | HTTPS bajo /api; JSON validado con Pydantic; token JWT en cada solicitud |
| Caddy → API y sitio | Proxy inverso, TLS automático, compresión, límite de carga de 64 MB, política de seguridad de contenido |
| API → PostgreSQL | SQLAlchemy 2; esquema controlado por migraciones Alembic reversibles |
| API → Amazon S3 | Imagen cifrada con Fernet + SSE-KMS; acceso por rol, sin llaves en el código |
| API → servicio de inferencia | HTTP con token sobre Tailscale; tiempo máximo y respaldo simulado |
| Contenedores → CloudWatch | Controlador awslogs; retención de 30 días |
| GitHub Actions | Análisis estático, pruebas, auditoría de dependencias, construcción y publicación de imágenes |

**Por qué se complementan:** el mismo lenguaje (Python) en la API y en la IA; TypeScript y Pydantic validan los datos en
ambos extremos; Docker hace que el entorno local y el de AWS sean iguales; y la integración continua prueba cada cambio
antes de publicar.

## 1.6 Preguntas probables

| Pregunta | Respuesta |
|---|---|
| ¿Por qué estas tecnologías? | Las eligió una matriz de decisión ponderada (diapositivas de Felipe): React 4,70; FastAPI 4,60; PostgreSQL 4,75; AWS 4,45; YOLO 4,40 |
| ¿Cuánto cuestan las licencias? | Nada en el software base: todo es de código abierto. Sí se pagan GitHub Team, Figma y Microsoft 365 ($1.203.000 en el presupuesto). YOLO tiene licencia AGPL-3.0 y requeriría licencia comercial para un SaaS cerrado |
| ¿Por qué los PDF se generan en el navegador? | Con jsPDF, sin carga extra en el servidor; el reporte lleva la firma y su código de verificación |
| ¿Por qué Caddy y no Nginx? | Caddy obtiene y renueva los certificados HTTPS automáticamente y concentra el proxy y los encabezados de seguridad en un solo archivo |
| ¿Qué es Tailscale? | Una red privada cifrada entre el servidor de AWS y el equipo con GPU, sin abrir puertos a internet |
| ¿Usan Prometheus o Grafana? | No. Estaban planificados en la Unidad 2; se reemplazaron por CloudWatch |

# Parte 2. Casos de uso principales (diapositivas 8 y 9)

## 2.1 Qué hay que transmitir

Son **20 casos de uso** y **cuatro actores** con **mínimo privilegio**. La cadena principal responde al problema: cargar
un examen desencadena el análisis y el triage, y el caso llega priorizado a la cola del médico. Cada caso de uso se
traza a un requerimiento.

## 2.2 Actores y qué puede hacer cada uno (Tabla 29, Figura 8)

| Actor | Casos de uso |
|---|---|
| **Todos** | CU01 Iniciar sesión · CU14 Dashboard · CU17 Cambiar contraseña · CU20 Activar cuenta por correo |
| **Personal administrativo** | CU04 Paciente y consentimiento · CU05 Caso clínico · CU06 Exámenes e imágenes · CU09 Cola priorizada · CU18 Titulares de datos · CU19 Comparar médicos |
| **Médico** | CU04, CU05, CU06, CU09 y CU18, más CU10 Sobrescribir nivel · CU11 Revisar caso · CU12 Reporte PDF · CU13 Parámetros del triage · CU15 Validar informe de IA · CU16 Firmar reporte |
| **Administrador del sistema** | CU02 Usuarios y roles · CU03 Bitácora de auditoría · CU19 Comparar médicos |
| **Jefatura y finanzas** | CU19 Comparar médicos y dashboard agregado, **sin acceso a datos clínicos** |
| **Sistema** | CU07 Analizar imagen · CU08 Calcular triage |

En amarillo, en el diagrama, van **CU17 a CU20**: los casos agregados después de la Unidad 2 (CU17 se implementó en
la versión 2.3.0, CU18 en la 2.4.0, y CU19 y CU20 en la 2.11.0). Desde la 2.12.2, el comparador de médicos (CU19) lo
usan la jefatura, el personal administrativo y el administrador del sistema; el médico no.

## 2.3 Relaciones del diagrama

| Relación | Significado |
|---|---|
| CU06 «include» CU07 | Cargar una imagen siempre incluye analizarla |
| CU07 «include» CU08 | Analizar siempre incluye calcular el triage |
| CU11 «include» CU15 | Revisar el caso incluye validar el informe de IA de cada imagen |
| CU10 «extend» CU11 | Sobrescribir el nivel es opcional dentro de la revisión |
| CU12 «extend» CU11 | Generar el reporte es opcional al revisar |
| CU12 «include» CU16 | Generar el reporte exige que esté firmado |

**«include»** = siempre ocurre; **«extend»** = ocurre solo si se cumple una condición.

## 2.4 La cadena principal: CU06 → CU07 → CU08 → CU09

1. **CU06 Cargar exámenes e imágenes:** se elige el archivo, el tipo de examen y la lateralidad; se valida formato y
   tamaño (hasta 60 MB); se cifra, se almacena y se calcula su huella SHA-256.
2. **CU07 Analizar imagen:** se envía al proveedor de inferencia; se guardan detección, confianza, versión del modelo y si
   el resultado es simulado. Si el servicio no responde, el triage se calcula igual y queda registrado.
3. **CU08 Calcular triage:** primero las **reglas de escalamiento** (BI-RADS 4 o 5, o un síntoma de alarma → prioridad
   **Alta** directa); si ninguna aplica, un **puntaje ponderado de 0 a 100** con el resultado automatizado, la edad, los
   antecedentes y el tiempo de espera. Umbrales: **60 o más = Alta; 30 o más = Media**; si no, Baja. Si es Alta, se
   notifica a los médicos.
4. **CU09 Consultar cola priorizada:** casos ordenados por nivel, puntaje y antigüedad. El administrativo ve solo
   código, nivel, estado y antigüedad, sin el detalle clínico.

**El criterio clínico prevalece:** CU10 (sobrescribir con motivo obligatorio, queda en la auditoría) y CU13 (el médico
configura pesos, umbrales y reglas; los pesos deben sumar 100; cada cambio crea una versión nueva y recalcula los casos
abiertos). **El juicio profesional queda registrado:** CU15 (veredicto por imagen: concordante, falso positivo, falso
negativo o no evaluable) y CU16 (firma con contraseña, huella SHA-256 y HMAC; sin firma no se emite el PDF).

## 2.5 Casos de uso y requerimientos (Tablas 4 y 29)

| Caso de uso | Requerimiento |
|---|---|
| CU01 Iniciar sesión · CU17 Contraseña · CU20 Activar cuenta · CU02 Usuarios | RF01 Acceso por rol |
| CU03 Bitácora de auditoría | RNF05 Trazabilidad |
| CU04 Paciente y consentimiento | RF02 Pacientes y consentimiento |
| CU05 Caso clínico · CU06 Exámenes e imágenes | RF03 Casos · RF04 Imágenes |
| CU07 Analizar imagen | RF08 Resultados de IA, identificando los simulados |
| CU08 Triage · CU09 Cola · CU10 Sobrescribir · CU13 Parámetros | RF05 Triage configurable |
| CU11 Revisar · CU15 Validar IA | RF03 Resultado del caso · RF08 Evaluación médica |
| CU12 Reporte PDF · CU16 Firma | RF06 Reporte con conformidad del médico |
| CU14 Dashboard · CU19 Comparador | RF07 Indicadores |
| CU18 Solicitudes de titulares | RF09 Derechos de los titulares (Ley 21.719) |

La **matriz de trazabilidad (Tabla 50)** vincula cada requisito con su historia de usuario, su caso de uso y sus casos
de prueba. La especificación completa de cada caso (precondición, flujo principal, flujos alternativos y
postcondición) está en los **anexos** del informe.

## 2.6 Preguntas probables

| Pregunta | Respuesta |
|---|---|
| ¿Por qué el análisis no tiene actor humano? | Lo ejecuta la plataforma al cargar la imagen (CU06 incluye CU07, y CU07 incluye CU08) |
| ¿Qué pasa si el médico no está de acuerdo con el triage? | Lo sobrescribe con un motivo obligatorio (CU10); queda en la auditoría y cuenta para el indicador K6 |
| ¿Quién define las reglas del triage? | Los médicos (CU13), con versiones; la configuración inicial es una propuesta técnica que requiere validación clínica |
| ¿Se puede cerrar un caso sin validar la IA? | No: el cierre exige validar cada imagen con resultado automatizado (CU11 incluye CU15) |
| ¿Cómo se firma un reporte? | El médico que revisó confirma con su contraseña; se calcula una huella SHA-256 del contenido y un HMAC. Si el contenido cambia, la firma se marca inválida |
| ¿Por qué la jefatura no ve pacientes? | Mínimo privilegio: solo necesita indicadores agregados y el comparador de médicos |
| ¿Qué es CU18? | Solicitudes de los titulares de datos (acceso, rectificación, supresión, oposición, portabilidad y bloqueo), con estado y plazo, por la Ley 21.719 |

# Parte 3. Diapositivas de respaldo (todo el equipo)

## 3.1 Levantamiento y análisis de requerimientos (cap. III, pp. 10–17)

- **Instrumentos (3.1.1):** revisión bibliográfica y de proyectos similares; reuniones del equipo; consultas informales con
  perfiles clínicos y administrativos. **No fueron entrevistas estructuradas ni son una validación formal.**
- **Historias de usuario (Tabla 1):** 12, priorizadas con MoSCoW: 7 Must (HU01–HU05, HU09, HU11), 4 Should (HU06, HU08,
  HU10, HU12) y 1 Could (HU07).
- **Requerimientos (Tablas 4 y 5):** 9 funcionales (RF01 acceso por rol, RF02 pacientes y consentimiento, RF03 casos,
  RF04 imágenes, RF05 triage, RF06 reporte firmado, RF07 dashboard, RF08 IA identificando lo simulado, RF09 derechos de
  titulares) y 5 no funcionales (seguridad, escalabilidad, **rendimiento p95 ≤ 3 s**, disponibilidad, trazabilidad).
- **Trazabilidad (Tabla 50):** cada requisito se vincula con historias, casos de uso y casos de prueba (ISO/IEC/IEEE 29148).

## 3.2 Objetivo general y específicos (5.3, p. 33; cumplimiento en cap. XVI)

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

## 3.3 Justificación de la metodología (6.1, pp. 36–39; Tablas 7 a 10)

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

## 3.4 KPI y SLA (cap. XI, pp. 94–98; Tablas 38 a 41)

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

## 3.5 Plan de implementación y puesta en marcha (cap. XIII, pp. 114–118)

- **Disponibilidad (13.1, Tabla 52):** meta 99% mensual (máximo unas 7,3 h sin servicio). Reinicio automático de
  contenedores, respaldo diario, chequeo cada minuto. Responsables: Juan (infraestructura), Felipe (aplicación y
  triage), Francisca (comunicación con la institución).
- **Continuidad (13.2, Tablas 53 y 54):** RTO 4 h y RPO 24 h para los servicios críticos; escenarios: caída de la
  instancia, corrupción de datos (restauración probada), compromiso de credenciales (script de rotación), caída de la
  región (sin copia externa: RTO de 24 a 48 h).
- **Mantención (13.3, Tablas 55 y 56):** 7 elementos de configuración con responsable; versiones con **Semantic
  Versioning**; cambios mediante solicitud, evaluación de impacto y pull request con revisión; incidentes P1 a P4 (P1:
  respuesta ≤ 1 h, restablecimiento ≤ 4 h).

## 3.6 Complementarias (por si preguntan)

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

- [ ] Nombrar el stack por capa en 30 segundos y decir que todo el software base es de código abierto.
- [ ] Explicar cómo se integran: JSON con JWT, SQLAlchemy y Alembic, S3 con Fernet, inferencia por Tailscale, CI en GitHub Actions.
- [ ] Explicar el hardware: cotización de $3.636.710 y el equipo con RTX 3060 para la IA.
- [ ] Nombrar los cuatro actores y qué puede hacer cada uno.
- [ ] Explicar «include» y «extend» con un ejemplo del diagrama.
- [ ] Recorrer la cadena CU06 → CU07 → CU08 → CU09, con las reglas de escalamiento y los umbrales 60 y 30.
- [ ] Explicar cómo prevalece el criterio médico (CU10, CU13, CU15 y CU16).
- [ ] Relacionar al menos cinco casos de uso con su requerimiento.
- [ ] Tener claros los límites: IA sin validación clínica, parámetros del triage sin validación clínica, sin piloto.
