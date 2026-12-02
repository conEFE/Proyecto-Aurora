---
title: "Guía de estudio para la defensa"
subtitle: "Felipe Campos · Evaluación de tecnologías, arquitectura e infraestructura, y diapositivas de respaldo"
author: "Proyecto Aurora · Informe Final 1.8-rc"
date: "Diciembre de 2026"
lang: es-CL
---

# Tu parte en la presentación

| Diapositiva | Tema | Tiempo aproximado | Dónde estudiarlo en el informe |
|---|---|---|---|
| 6 | Evaluación tecnológica: pesos de los criterios (AHP) | 40 s | 9.1.1 (p. 60); Tablas 20, 21 y 22 |
| 7 | Evaluación tecnológica: matriz de decisión ponderada | 45 s | 9.1.2 a 9.1.5 (pp. 61–63); Tablas 23, 24 y 25 |
| 10 | Arquitectura de la solución | 40 s | 7.1 (p. 48) y 10.7 (p. 87); Figura 13; Tablas 16 y 17 |
| 11 | Infraestructura desplegada en AWS | 40 s | 10.5 y 10.6 (pp. 82–86); Figuras 11 y 12; Tablas 32 y 33 |
| 16 a 31 | Diapositivas de respaldo (todo el equipo) | Solo si preguntan | Ver la última parte de esta guía |

Las notas del orador de cada diapositiva tienen el guion. Esta guía explica el contenido para que puedas responder
preguntas sin depender del guion.

> **Regla de oro.** Decir solo lo que está en el informe. La IA es un prototipo sin validación clínica; la versión 2.12.1
> (desplegada el 02-12-2026) aún no se mide con carga en AWS; la prueba de carga con 100 usuarios no cumple la meta en AWS; no hay piloto ni acuerdo firmado con
> una institución. Si no sabes algo, di que no está en el alcance del proyecto o que no se midió.

# Parte 1. Evaluación de tecnologías (diapositivas 6 y 7)

## 1.1 Qué hay que transmitir

Las tecnologías no se eligieron por gusto: se usó un **método cuantitativo** (matriz de decisión ponderada con pesos
calculados por AHP) y un **criterio cualitativo** solo para resolver el único empate.

## 1.2 Los conceptos que debes dominar

**Matriz de decisión ponderada.** Técnica multicriterio: cada alternativa recibe un puntaje en cada criterio y el total es
la suma de los puntajes multiplicados por el peso del criterio (Saaty, 1980).

**AHP (proceso analítico jerárquico).** Método para obtener los pesos de los criterios de forma justificada:

1. Se comparan los criterios **de a pares** («¿cuánto más importante es C1 que C2?»). En la matriz, 2 significa
   «levemente más importante», 1 «igual de importante» y 1/2 lo inverso.
2. El peso de cada criterio es la **media geométrica normalizada** de su fila: se multiplican los valores de la fila, se
   saca la raíz quinta (son 5 criterios) y se divide por la suma de todas esas raíces.
3. Se verifica la **consistencia** de los juicios (que no se contradigan, por ejemplo A > B, B > C y C > A):
   - λmáx (valor propio máximo de la matriz) = **5,058**. Si los juicios fueran perfectamente consistentes, sería 5.
   - Índice de consistencia: **IC = (λmáx − n) ÷ (n − 1) = (5,058 − 5) ÷ 4 = 0,015**.
   - Razón de consistencia: **RC = IC ÷ IA = 0,015 ÷ 1,12 = 0,013**. IA es el índice aleatorio de Saaty para n = 5.
   - **RC < 0,10**, así que los juicios son consistentes.

## 1.3 Criterios, pesos y por qué (Tabla 20)

| Código | Criterio | Peso | Por qué ese peso |
|---|---|---|---|
| C1 | Adecuación técnica | 30% | Una herramienta que no cumple los requisitos invalida la solución, sin importar su costo |
| C2 | Dominio del equipo | 25% | El plazo de ocho sprints no admite aprender un framework nuevo |
| C3 | Costo | 15% | Casi todas las alternativas son de código abierto, así que discrimina poco |
| C4 | Seguridad y ecosistema | 15% | Los controles críticos se implementan por diseño en Aurora, no dependen solo de la herramienta |
| C5 | Integración y escalabilidad | 15% | La arquitectura desacopla la inferencia y el almacenamiento mediante interfaces |

**Pesos AHP sin redondear** (Tabla 21): C1 32,6%, C2 24,7%, C3, C4 y C5 14,2% cada uno. Se redondearon a múltiplos de
cinco para facilitar su lectura, y la sensibilidad muestra que el redondeo no cambia el resultado.

**Juicios de la matriz por pares:** C1 levemente más importante que todos; C2 levemente más importante que C3, C4 y C5;
C3, C4 y C5 iguales entre sí.

## 1.4 Escala anclada de 1 a 5 (Tabla 22)

Cada puntaje tiene una descripción fija, para que no sea arbitrario:

| Criterio | 1 | 3 | 5 |
|---|---|---|---|
| C1 Adecuación técnica | No cubre un requisito importante | Cubre con extensiones de terceros | Cubre de forma nativa y es maduro |
| C2 Dominio del equipo | Nadie lo ha usado | Un integrante lo usó | Los tres lo usaron |
| C3 Costo | Licencia pagada obligatoria | Gratis con restricciones (copyleft o pago por uso) | Licencia permisiva y sin costo |
| C4 Seguridad y ecosistema | Sin protecciones ni parches | Protecciones básicas | Protecciones incorporadas y parches activos |
| C5 Integración y escalabilidad | Requiere puente con otro lenguaje | Se integra con adaptadores | Integración directa con Python y la IA |

## 1.5 Matriz de decisión (Tabla 24) y cómo se calcula

Fórmula: **Total = 0,30·C1 + 0,25·C2 + 0,15·C3 + 0,15·C4 + 0,15·C5**

| Componente | Elegida (total) | Segunda (total) |
|---|---|---|
| Frontend | React + TypeScript (4,70) | Angular (4,10) |
| Backend | FastAPI (4,60) | Django REST Framework (4,50) |
| Base de datos | PostgreSQL (4,75) | MySQL (4,15) |
| Nube | Amazon Web Services (4,45) | Microsoft Azure (4,05) |
| Detección (IA) | YOLO (4,40) | Faster R-CNN y RetinaNet (3,90) |

Practica estos cálculos (te pueden pedir uno):

- React (5, 5, 5, 4, 4): 1,50 + 1,25 + 0,75 + 0,60 + 0,60 = **4,70**
- FastAPI (5, 4, 5, 4, 5): 1,50 + 1,00 + 0,75 + 0,60 + 0,75 = **4,60**
- Django REST (5, 3, 5, 5, 5): 1,50 + 0,75 + 0,75 + 0,75 + 0,75 = **4,50**
- PostgreSQL (5, 4, 5, 5, 5): 1,50 + 1,00 + 0,75 + 0,75 + 0,75 = **4,75**
- AWS (5, 4, 3, 5, 5): 1,50 + 1,00 + 0,45 + 0,75 + 0,75 = **4,45**

Por qué los puntajes (9.1.3): React gana en dominio del equipo porque los tres lo usaron; Angular puntúa más en seguridad
(saneamiento de plantillas) pero nadie lo ha usado. FastAPI y Django comparten Python con la IA; la diferencia está en el
dominio del equipo. PostgreSQL calza con un dominio relacional (paciente, caso, examen, resultados, auditoría) y guarda el
desglose del triage en JSONB.

## 1.6 Robustez: ¿cambia el resultado con otros pesos? (Tabla 25)

| Componente | Pesos adoptados | Pesos AHP | Pesos iguales |
|---|---|---|---|
| Frontend (React / Angular) | 4,70 / 4,10 | 4,72 / 4,12 | 4,60 / 4,20 |
| Backend (FastAPI / Django REST) | 4,60 / 4,50 | 4,61 / 4,51 | **4,60 / 4,60** |
| Base de datos (PostgreSQL / MySQL) | 4,75 / 4,15 | 4,75 / 4,14 | 4,80 / 4,20 |
| Nube (AWS / Azure) | 4,45 / 4,05 | 4,47 / 4,08 | 4,40 / 4,00 |
| IA (YOLO / Faster R-CNN) | 4,40 / 3,90 | 4,39 / 3,89 | 4,40 / 4,00 |

Conclusión: en cuatro de cinco componentes la elegida gana por al menos 0,40 puntos con cualquier esquema de pesos. El
backend es la excepción: **con pesos iguales empata**.

## 1.7 El criterio cualitativo: el empate del backend

Con pesos iguales FastAPI empata con Django REST Framework. Se eligió FastAPI por tres razones:

1. **Modelo asíncrono**: puede llamar al servicio de inferencia sin bloquear la API.
2. **Pydantic**: valida los datos clínicos de entrada.
3. **Documentación OpenAPI automática**: facilita las pruebas de integración.

Ventajas y desventajas de las alternativas (Tabla 23), por si preguntan:

- FastAPI: menos funciones incorporadas; la autenticación y la administración se implementaron aparte.
- Django REST: ORM, autenticación y panel de administración incorporados, pero modelo síncrono por defecto.
- Node.js + Express: la seguridad depende de middleware externo y exige un puente con la IA en Python.
- AWS: mayor catálogo y adopción, pero sin región operativa en Chile al momento de evaluar. Google Cloud tiene región en
  Santiago, pero el equipo no tenía experiencia.
- YOLO: API de alto nivel e inferencia en una etapa, pero **licencia AGPL-3.0**: un servicio comercial cerrado requiere
  licencia comercial. Faster R-CNN tiene licencia BSD, pero es más lento y complejo.

## 1.8 Lo que pasó después de la evaluación (9.1.5)

- **Región:** la evaluación suponía São Paulo, pero el proyecto de AWS tiene asignada **us-east-2 (Ohio)** y no admite
  recursos en otras regiones. Para un piloto con datos reales habrá que decidir la región y el contrato de tratamiento
  de datos.
- **IA en dos etapas:** la matriz evaluó el detector (YOLO). Durante el desarrollo se agregó un **clasificador CNN
  ResNet18** (licencia BSD) que estima la probabilidad de malignidad de la mamografía completa (sección 10.7.1.1).
- **Licencia de YOLO:** debe resolverse antes de una fase comercial; como el modelo está detrás de una interfaz de
  proveedor, se puede reemplazar sin tocar la plataforma.

## 1.9 Preguntas probables

| Pregunta | Respuesta |
|---|---|
| ¿Por qué esos pesos? | Por las restricciones del proyecto: lo técnico primero (30%), luego el dominio del equipo por el plazo de ocho sprints (25%); costo, seguridad e integración discriminan poco o se resuelven por diseño (15% cada uno) |
| ¿Cómo saben que los pesos no son arbitrarios? | Salen de una comparación por pares AHP con razón de consistencia 0,013 (< 0,10), y la sensibilidad muestra que el resultado no cambia con otros pesos |
| ¿Qué es la razón de consistencia? | Mide si los juicios por pares se contradicen. RC = IC ÷ IA; bajo 0,10 se aceptan |
| ¿Por qué no Django si empata? | Con los pesos adoptados FastAPI gana (4,60 vs 4,50); con pesos iguales empata y se decidió por el modelo asíncrono, Pydantic y OpenAPI |
| ¿Por qué AWS y no Google Cloud, que tiene región en Chile? | Dominio del equipo y catálogo de servicios integrados (4,45 vs 3,95). La residencia de datos queda como decisión para un piloto |
| ¿Por qué YOLO si tiene licencia AGPL? | Ganó en dominio del equipo e integración (4,40). La licencia se declara como riesgo a resolver antes de comercializar; el desacoplamiento permite cambiarlo |
| ¿La CNN no estaba en la matriz? | La matriz evaluó el detector. La CNN se incorporó al desarrollar el modelo, tras siete intentos documentados (10.7.1.1) |

# Parte 2. Arquitectura e infraestructura (diapositivas 10 y 11)

## 2.1 Arquitectura de la solución (Figura 13, Tablas 16 y 17)

**Tipo:** arquitectura **por capas (N-tier)** implementada como **monolito modular**: una sola API FastAPI con módulos
separados (rutas y servicios).

**Capas (Tabla 16):**

| Capa | Componentes | Responsabilidad |
|---|---|---|
| Presentación | Aplicación web de página única en React y TypeScript | Interacción según el rol; sin lógica de negocio ni acceso a datos |
| Lógica de negocio | API REST en FastAPI, módulos de rutas y servicios | Autenticación y roles, pacientes, casos, imágenes, triage, reportes, indicadores, privacidad y auditoría |
| Análisis automatizado | Interfaz de proveedor (simulado o HTTP) y servicio de inferencia independiente (CNN + YOLO) | Resultados complementarios por imagen, identificados como simulados cuando corresponde |
| Datos | PostgreSQL y almacenamiento de archivos (local o Amazon S3) | Datos estructurados; imágenes cifradas fuera de la base |
| Infraestructura | Contenedores Docker, Caddy con TLS, servicios de AWS | Ejecución, exposición segura y respaldo |

**Decisiones de arquitectura (Tabla 17):**

1. **Monolito modular** para la lógica de negocio: equipo de tres y alcance académico; menos complejidad de despliegue.
   Los módulos escalan juntos, pero la separación permite extraerlos después.
2. **API REST con JSON**: desacopla la interfaz del negocio; el frontend nunca accede a la base de datos.
3. **El backend es el único punto de acceso a los datos**, con autorización por rol: centraliza la seguridad y la bitácora.
4. **Análisis desacoplado tras una interfaz de proveedor**: se puede operar sin el modelo, cambiarlo o ejecutarlo en GPU.
5. **Imágenes fuera de la base relacional**: la consistencia se verifica con la huella SHA-256.
6. **Contenedores**: el mismo entorno en local y en la nube.

**¿Por qué no microservicios? (7.1.1)** Implican más complejidad en despliegue, monitoreo, comunicación entre servicios y
configuración, lo que no se justifica con tres integrantes. El monolito modular conserva la separación lógica y permite
extraer componentes si crece (Richards y Ford, 2020). **La excepción es el análisis de imágenes**, que se separó porque
tiene otro ciclo de vida, depende de un modelo entrenado y puede necesitar GPU.

**Cadena de respaldo del análisis:** servicio principal (PC con GPU) → servicio de respaldo, si está configurado
(versión 2.12.0; la instancia en AWS **no está creada**) → proveedor simulado, marcado «IA SIMULADA».

## 2.2 Infraestructura desplegada (Figura 12, Tabla 33)

| Componente | Configuración | Función |
|---|---|---|
| Región | Proyecto de AWS en **us-east-2 (Ohio)**; no admite recursos ni copias en otras regiones | — |
| Amazon EC2 `aurora-prod` | t4g.micro (arm64), Amazon Linux 2023, disco gp3 de 10 GB cifrado, IMDSv2, IP fija (Elastic IP) | Ejecuta los contenedores web (Caddy) y backend (FastAPI) |
| Amazon RDS `aurora-demo-db` | PostgreSQL 16.15, db.t4g.micro, 20 GB cifrados, **sin acceso público**; respaldo automático de 1 día | Base de datos |
| Amazon S3 | Bucket privado y versionado; imágenes cifradas con **Fernet** (en la aplicación) y **SSE-KMS** (en reposo); respaldos 35 días | Imágenes y respaldos |
| Respaldo | Volcado diario de la base a S3 a las 03:15 (hora de Chile); restauración probada el 24-11-2026 (unos 3 s) | Recuperación |
| Route 53 | Zona auroracare.cl, delegada desde NIC Chile; registro demo → IP fija | DNS de demo.auroracare.cl |
| Seguridad | Rol IAM de mínimo privilegio, Secrets Manager, grupos de seguridad, Session Manager | Control de acceso y secretos |
| CloudWatch | Registros de los contenedores (30 días); chequeo de /health cada minuto con alarmas y aviso por correo (SNS) | Registro y monitoreo |
| Equipo con GPU | HP Victus 16, RTX 3060 de 6 GB, conectado por **Tailscale** | Servicio de inferencia (prototipo) |
| Respaldo del modelo | Instancia t4g.small en la misma VPC, **planificada, no creada** | — |

**Costo de la demostración:** cerca de **USD 26 al mes** (EC2 ≈ 10,5; RDS ≈ 15; S3, logs y secretos ≈ 1,4; DNS ≈ 0,5),
cubierto con créditos del plan gratuito (Tabla 59).

## 2.3 Flujos y protocolos (Tabla 32)

| Origen → destino | Protocolo / puerto | Protección |
|---|---|---|
| Navegador → Caddy | HTTPS 443 | TLS de Let's Encrypt; encabezados de seguridad |
| Caddy → backend | HTTP 8000 en la red interna de Docker | Sin exposición a internet |
| Backend → RDS | PostgreSQL 5432 | TLS requerido; grupo de seguridad que solo acepta al servidor |
| Backend → S3 | HTTPS 443 | Rol IAM; cifrado Fernet + SSE-KMS |
| Backend → servicio de inferencia | HTTP 8080 sobre Tailscale | Túnel cifrado; token Bearer; firewall local |
| Contenedores → CloudWatch | HTTPS 443 | Rol IAM |
| Operación → servidor | Session Manager (HTTPS) | IAM; **sin puerto 22 (SSH)** |

## 2.4 Diferencias con el diseño de la Unidad 2 (por qué cambió)

| En el diseño | En lo desplegado | Motivo |
|---|---|---|
| Región São Paulo (sa-east-1) | us-east-2 (Ohio) | Región asignada al proyecto de AWS; no se puede cambiar |
| Cloudflare (CDN, DNS, DDoS) | Caddy para HTTPS y Route 53 para DNS | No se adoptó; sin CDN ni WAF |
| Prometheus y Grafana | CloudWatch (registros, métricas y alarmas) | Servicio administrado, sin servidores adicionales |
| AWS Backup y copias en otra región | Volcado diario a S3 y respaldo de RDS | El proyecto no permite copias entre regiones |
| RDS Multi-AZ | RDS de instancia única | Plan gratuito; Multi-AZ queda para la fase productiva |
| Inferencia en la nube | PC con GPU por Tailscale | Costo de una GPU en la nube; respaldo en AWS planificado |

## 2.5 Preguntas probables

| Pregunta | Respuesta |
|---|---|
| ¿Por qué monolito y no microservicios? | Equipo de tres y alcance académico. El monolito modular es más simple de desplegar y operar y conserva la separación para extraer servicios después. La IA sí se separó, por su ciclo de vida y la GPU |
| ¿Qué pasa si se cae el PC con GPU? | La plataforma sigue funcionando: usa el respaldo (si existe) y luego el proveedor simulado, marcado «IA SIMULADA». Al volver, se puede reanalizar |
| ¿Cómo protegen los datos? | Cifrado en tránsito (TLS) y en reposo (Fernet + SSE-KMS, discos cifrados), base sin acceso público, rol de mínimo privilegio, sin SSH, secretos fuera del repositorio y bitácora de solo agregado |
| ¿Por qué Ohio si los datos son chilenos? | Es la región asignada al proyecto de AWS y la demo usa solo datos ficticios. Para un piloto habrá que decidir la región y el contrato de tratamiento de datos (transferencia internacional) |
| ¿Escala? | Hoy no cumple la meta con 100 usuarios en AWS (p95 de 15 s con la 2.10.2). La 2.12.0 cuadruplicó la capacidad en local; ya está desplegada (2.12.1, 02-12-2026) y falta repetir la prueba |
| ¿Cuánto cuesta? | Cerca de USD 26 al mes la demostración, con créditos. El piloto estimado es USD 241 al mes |
| ¿Qué pasa si se cae AWS? | RTO de 4 h para la instancia. Sin copia fuera de la región: si cae la región, el RTO es de 24 a 48 h. Es una brecha declarada |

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

- [ ] Explicar AHP en 30 segundos: comparación por pares, media geométrica, RC = 0,013 < 0,10.
- [ ] Calcular de memoria el total de React (4,70) y de FastAPI (4,60).
- [ ] Explicar el empate del backend y las tres razones de FastAPI.
- [ ] Nombrar las 5 capas y las 6 decisiones de arquitectura.
- [ ] Responder «¿por qué no microservicios?» y «¿qué pasa si se cae el PC con GPU?».
- [ ] Recorrer el diagrama de infraestructura: usuario → Route 53 → EC2 (Caddy → backend) → RDS y S3; backend →
      Tailscale → PC con GPU; monitoreo → CloudWatch → SNS.
- [ ] Explicar por qué no hay Cloudflare, São Paulo ni Grafana.
- [ ] Tener claros los límites: IA sin validación clínica, PC-01 no cumple en AWS (la 2.12.1 desplegada aún no se mide), sin piloto.
