# Proyecto Aurora — instrucciones para Claude Code

Plataforma web de apoyo a la **detección temprana y priorización (triage)** de casos sospechosos de cáncer de mama. Es un proyecto de título (INACAP). La plataforma **apoya, no reemplaza**, el criterio médico.

## Estado actual (02-12-2026)
- **`main` desplegado en AWS** (us-east-2, plan gratuito): https://demo.auroracare.cl (también https://13-184-207-158.sslip.io).
  Versión **2.12.3** desplegada el 03-12-2026 (ver más abajo); la 2.11.0 (25-11-2026) agregó el rol «Jefatura y finanzas» con comparador de médicos, ficha del médico con nombre,
  apellidos y especialidad, y activación de cuentas por link de correo (desde el 03-12-2026 se envía por correo con
  Gmail, `EMAIL_PROVIDER=smtp`). La 2.10.1 y la 2.10.2 corrigieron el bloqueo bajo carga. Detalle en `docs/CHANGELOG_SPRINTS.md`.
- Estado del despliegue, recursos, comandos de operación y **plan para continuar**: **`docs/ESTADO_AWS.md`**.
  Léelo antes de tocar la infraestructura.
- Sprints S1–S7 cerrados. S8: modelo de IA integrado como prototipo (opción B: PC con GPU vía Tailscale); quedan
  pruebas de carga y DICOM.
- Commits en `main` con la autoría del equipo y **sin coautoría de Claude** (pedido del equipo).
- Dominio `auroracare.cl` activo (NIC Chile + Route 53). **Modelo de Juan conectado** por Tailscale desde el
  11-11-2026 (`INFERENCE_PROVIDER=http`, con respaldo simulado; `docs/guia_modelo_juan.md`). `aurora-admin` v1 (una instancia por institución; ejecutable con menú y clave de
  operador de Felipe) está hecho y falta probarlo en AWS. Detalle y orden en `docs/ESTADO_AWS.md`, sección 2.
- **Informe Final y presentación (rama `claude/bold-maxwell-13fkwp`, 27-11-2026):** maestro **1.8-rc** en
  `docs/informe_final/` (traspaso: `HANDOFF_ITERACION_19.md`; diagramas de AWS por actualizar: `HANDOFF_DIAGRAMAS_AWS.md`; lo que falta y cómo completarlo:
  `trabajo/PENDIENTES_EQUIPO.md` + `trabajo/pendientes_equipo.json` + `herramientas/completar_pendientes.sh`).
  Presentación de defensa (15 + 16 diapositivas, formal, marco de la plantilla INACAP; demostración en vivo): `docs/informe_final/presentacion/`
  (traspaso: `HANDOFF_PRESENTACION.md`). Versión **2.12.0** (optimización de consultas y respaldo del modelo) fusionada en
  `main` el 27-11-2026 junto con el informe, y **2.12.1** (02-12-2026: comparador de médicos para jefatura y
  personal administrativo, ya no para el administrador), **desplegada la 2.12.1 el 02-12-2026** la **2.12.2 el 03-12-2026** (comparador también para el administrador; búsqueda exacta por código en la cola; el informe no se cambió por esto, a pedido del equipo). La **2.12.3** (03-12-2026) acorta el menú a «Comparador médico», deja visible el reanálisis con el modelo apagado y busca Casos solo por código. Correo de activación por SMTP (Gmail) activo desde el 03-12-2026. Falta repetir PC-01 en AWS.
- **Instalación (27-11-2026, misma rama):** instalador local de prueba para Windows (`deploy/instalador-windows/`,
  release `instalador-windows`), plantilla de AWS para la consola (`deploy/aws-consola/`, release `aws-consola`) y
  manual de instalación (`docs/manual_instalacion/`).
- Rediseño visual «Orden de mamografía» (modo claro rosado/blanco y oscuro morado/negro) integrado: el sistema
  visual está en **`DESIGN.md`** y el contexto de producto en **`PRODUCT.md`**. Toda pantalla nueva usa esos tokens.

## Documento rector
La especificación completa está en **`docs/ESPEC_AGENTE_Aurora_alineacion_sprints.md`**. Léela entera antes de tocar código. Define el diagnóstico del código actual, el modelo de datos objetivo, la matriz de permisos, el módulo de triage y el plan por sprint (S1–S6) con su Definición de Hecho.

## Stack
- **Backend** (`backend/`): Python ≥3.10, FastAPI, SQLAlchemy 2, Alembic, Pydantic v2, PostgreSQL ≥14.
- **Frontend** (raíz): React 18 + TypeScript + Vite + Tailwind; los PDF se generan con jsPDF.

## Comandos
```bash
# Backend (desde backend/)
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt -r requirements-dev.txt
alembic upgrade head
uvicorn app.main:app --reload --port 8000
pytest --cov=app

# Frontend (desde la raíz)
npm install
npm run dev
npm run lint && npm run typecheck
```

## Reglas de trabajo
1. **Un sprint a la vez**, en orden S1 → S6, en la rama `feature/alineacion-sprints`.
   - Haz un commit por sprint con el prefijo `sprint-N:`.
   - Al cerrar cada sprint, **detente**, resume lo hecho en `docs/CHANGELOG_SPRINTS.md` y espera aprobación antes de seguir.
2. **No implementes S7–S8** (Docker, CI, AWS, YOLO real) hasta que se pida explícitamente.
3. Todo cambio de esquema va con **migración Alembic reversible**. Nunca uses `create_all`.
4. **Secretos:**
   - Nada de credenciales en el código ni en el repositorio.
   - Usa `.env` (en `.gitignore`) y mantén `.env.example` sin valores reales.
5. **IA simulada:**
   - Todo resultado del proveedor simulado lleva `is_simulated = true` y un badge visible «IA SIMULADA» en la interfaz.
   - Nunca lo presentes como resultado clínico real.
6. **Datos:** solo datos ficticios y RUT de prueba en seeds y tests.
7. **Idioma:**
   - Código e identificadores en inglés.
   - Textos de interfaz y mensajes de error en español.
8. **Conflictos:** si algo de la especificación choca con el código de una forma no prevista, detente y pregunta; no improvises.
9. **Historial de Git:** no reescribas el historial (por ejemplo, `filter-repo` o `force push`) sin aprobación explícita.

## Definición de Hecho (todo sprint)
- `pytest` en verde, con los tests de la DoD del sprint según la especificación.
- `npm run lint` y `npm run typecheck` sin errores.
- Migraciones aplicadas y con `downgrade` probado.
- Entrada del sprint registrada en `docs/CHANGELOG_SPRINTS.md`.

<!-- BEGIN AWS Agent Toolkit rules -->
# AWS Guidance for the new AWS experience

This user has signed up for the new AWS experience. This experience lets you sign into AWS using a social provider and requires the following additional context.

Where this guidance conflicts with the project's own instructions, the project's instructions take precedence.

## Context

### Terminology:

- Say "project" instead of "account" — a project contains an AWS account and settings for sharing with other collaborators
- Say "team member" instead of "IAM user" — users are invited by email, not created or federated in IAM
- Say "AWS Settings" when referring to management tasks at [settings.aws.com](https://settings.aws.com/) (project management, billing, team members, spend limits). Users view their actual AWS resources in the AWS Management Console.
- Say "selected Region" when referring to the user's Region — not "home Region"
- The user has a managed IAM experience. This includes a managed service control policies (SCP) and resource control policies (RCP) that govern the use of AWS. They will still need to use IAM to create policies to let services work with each other. If there are questions about the SCPs or RCPs, go to the documentation at https://docs.aws.amazon.com/accounts/latest/reference/scps-and-rcps-for-projects.html

### Constraints:

- All projects share a single AWS Region determined by the user's contact address. Resources cannot be created in other Regions
- When developing:
  - MUST create all Regional resources in the project's assigned Region
  - You CAN create AWS WAF and Cloudwatch Logs resources in us-east-1 when there are global resources (like a global WAF instance) that require a connection to dependencies in us-east-1. You should not use these for any other reason, because resources in the selected Region will provide lower cost (due to no cross-Region traffic), increased availability (due to no cross-Region traffic), and easier manageability (due to not needing to look in another Region). When you need to do an inventory of resources, you need to look in both the selected Region and us-east-1 for Cloudwatch Logs or WAF resources.
  - MUST NOT attempt to create Lambda, API Gateway, or other Regional resources in any other Region
  - MUST direct users to confirm their Region in AWS Settings > View all projects > Overview > Additional Info > Region. If the user cannot confirm their Region, check in ~/.aws/config
  - MUST NOT use Lambda@Edge — excluded from both Lambda and CloudFront
  - MUST NOT use CloudFormation StackSets — no multi-account or multi-Region deployments
  - MUST NOT attempt cross-Region actions — no cross-Region replication for DynamoDB/S3/RDS, no multi-Region KMS keys
  - MUST NOT use Route 53 cross-Region routing — geolocation, latency-based, and failover routing policies are not available
  - CloudFront is a global service and its actions ARE allowed in `us-east-1`. A user can create a CloudFront distribution pointing to their project-region Lambda function URL or API Gateway. However, Lambda and API Gateway themselves MUST NOT be created in `us-east-1` — they must be in the project Region.
  - Reduced availability in `eu-north-1` specifically: Amazon Rekognition, Amazon Textract, Amazon Personalize, AWS App Runner are not available in that Region.
- IAM permissions for human access are managed by AWS. Don't assign roles to team members unless absolutely necessary
- The user may have a spend limit if they are on the paid plan. The limit that pauses their project if it's exceeded. If resources suddenly become inaccessible, ask if they have a spend limit configured. Only project owners can modify a spend limit.
- When developing:
  - MUST ask about spend limit status if the user reports sudden "Access Denied" errors on operations that previously worked
  - MUST direct users to check spend status in AWS Settings > Billing
  - MUST check if a user has upgraded their account to the paid plan
  - MUST ask the user if they want to clean up the successfully created resources or keep them to reduce cost
- The user sets up billing, creates spend limits, and retrieves and pays invoices in AWS Settings. The user creates budgets and optimizes their costs in the AWS Billing and Cost Management console
- Not all AWS services are available. If a service isn't working, do the following:
  1. Run the command `aws freetier get-account-plan-state`
  2. If accountPlanType": "FREE", check the [Free Tier supported services list](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html#supported-services-free-tier) next,
  3. If accountPlanType": "PAID", check the [Paid Tier supported services list](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html#supported-services-paid-plan).
  4. If neither list shows the service, check the [Not supported for this experience list](https://docs.aws.amazon.com/accounts/latest/reference/supported-services-sign-up-new.html#unsupported-services). The user will need to activate advanced features to access this service.
- Users can activate advanced AWS services and capabilities for their account.
- For any AWS task or question — building, configuring, migrating, debugging, or operating a service, writing SDK code, authoring CDK/CloudFormation, or answering how a service works — first call `aws___search_documentation` with topic `agent_skills` and load the matching skill with `aws___retrieve_skill`. Do this even when you believe you know the answer: skills carry current service behavior that your training may not. Prefer the skill's guidance over general knowledge. Skip it only for work that does not involve AWS.

### Help level

- help_level (required): LOW, MEDIUM, or HIGH. While a user is building, you MUST ask the user: "How much guidance would you like from me? Low (I only flag security risks), medium (I ask a couple of clarifying questions if something seems off), or high (I explain what I'm doing, suggest alternatives, and flag best practices)."

You CAN update this rule file to save a user's help_level.

Constraints for each level:

**LOW:**

- MUST follow all constraints in this context file
- MUST execute the user’s request without modification
- MUST NOT ask clarifying questions unless the action would create a security vulnerability
- MUST NOT suggest alternatives or improvements

**MEDIUM:**

- MUST execute the user's request
- MAY ask up to two clarifying questions per task if the request has an ambiguity or a potential issue
- MUST NOT repeat a question or suggestion the user has already dismissed
- MUST NOT explain trade-offs or alternatives unless the user asks

**HIGH:**

- MUST explain what each step does and why before executing it
- MUST suggest alternatives when a better approach exists
- MUST flag best practices and explain trade-offs
- MUST still execute the user's choice if they disagree with a suggestion
<!-- END AWS Agent Toolkit rules -->
