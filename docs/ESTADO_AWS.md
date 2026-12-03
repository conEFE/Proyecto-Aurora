# Estado del despliegue en AWS y plan para continuar

Actualizado: 03-12-2026 (2.12.3, imágenes `sha-8e32325…`). Antes, 03-12-2026 (2.12.2, imágenes `sha-b43af74…`). Antes, 02-12-2026 (2.12.1, imágenes `sha-b705aa5…`). Antes, 25-11-2026 (2.11.0, imágenes `sha-8a5e19f…`). Antes, 24-11-2026 (2.10.2, imágenes `sha-a2f4da4…`; monitoreo con alarmas). Antes, 13-11-2026: desplegada la **2.10.0** (imágenes `sha-18183f5…`, mismo código salvo el número de versión;
ver `AURORA_VERSION` en el servidor). **Modelo real conectado** (PC de Juan por Tailscale; si está apagado, IA
simulada).

**24-11-2026: monitoreo, restauración y escaneo ZAP.**
- **Monitoreo:** `deploy/monitor_salud.sh` en el crontab de `ec2-user` (cada minuto) consulta
  `https://demo.auroracare.cl/api/health` y deja «SALUD OK»/«SALUD FALLA» en CloudWatch Logs `/aurora/monitor`
  (retención 30 días). Filtros de métrica `Aurora/ChequeosOK` y `Aurora/ChequeosFallidos`. Alarmas (us-east-2):
  `aurora-demo-sin-respuesta` (menos de 3 OK en 5 min, o sin datos) y `aurora-ec2-estado` (StatusCheckFailed), con
  aviso y vuelta a OK al tema SNS `aurora-alertas` (correo de Felipe, confirmado). Probado el 24-11 (ALARM al instalar,
  OK a las 13:36 UTC). No se usa el chequeo de Route 53: sus métricas viven en us-east-1, donde SNS está bloqueado.
  Limitación: corre en el mismo servidor (no detecta fallas de DNS o de red vistas desde fuera).
  **Disponibilidad del mes:** `Aurora/ChequeosOK` (suma) ÷ minutos del período.
- **Prueba de restauración (hecha):** volcado diario restaurado en un esquema temporal de la RDS; 19 tablas
  coincidentes, ≈ 3 s. Repetirla igual (ver la evidencia en la rama del informe, `restauracion_2026-11-24`).
- **ZAP (hecho):** 0 altas; COOP y CORP agregados en `deploy/Caddyfile` (imagen `sha-a2f4da4…`, desplegada).

**03-12-2026: correo de activación activo por SMTP (Gmail).** `EMAIL_PROVIDER=smtp`, `smtp.gmail.com:587` con STARTTLS,
cuenta del equipo con contraseña de aplicación (la escribió Felipe en `deploy/.env`; nunca pasó por el chat). Backend
reiniciado y prueba de inicio de sesión SMTP correcta. Los correos salen desde esa cuenta de Gmail.

**03-12-2026: desplegada la 2.12.3** (`8e32325`, imágenes `sha-8e32325…`; respaldo previo
`backups/aurora-20261203T033140Z.sql.gz`; sin migraciones). Menú «Comparador médico» (texto corto), botón de reanálisis
visible aunque el modelo esté apagado (deshabilitado con aviso) y búsqueda de Casos solo por código con número exacto.
Verificado: `/api/health` en 200 y comparador con 401 sin token. **Volver atrás:**
`AURORA_VERSION=sha-b43af749a4bc5b5200de5bb9f758de7c0e5c0973`. El informe no se modificó.

**03-12-2026: desplegada la 2.12.2** (`b43af74`, imágenes `sha-b43af74…`; respaldo previo
`backups/aurora-20261203T000057Z.sql.gz`; sin migraciones). Comparador de médicos para JEFATURA, ADMINISTRATIVO y ADMIN
(solo MEDICO recibe 403) y búsqueda de la cola de triage solo por código con el número exacto. Verificado: `/api/health`
en 200 y comparador con 401 sin token. **Volver atrás:** `AURORA_VERSION=sha-b705aa5fdedd11f7a98a7b9ded5ba5ca2f3c6695`.
El informe no se modificó por este cambio (pedido del equipo): sigue diciendo 2.12.1.

**02-12-2026: desplegada la 2.12.1** (`b705aa5`, imágenes `sha-b705aa5…`; respaldo previo
`backups/aurora-20261202T233703Z.sql.gz`; sin migraciones). Incluye la 2.12.0 (optimización de consultas y
`INFERENCE_BACKUP_URL`, vacía: la instancia de respaldo del modelo **no existe**) y el comparador de médicos para
JEFATURA y ADMINISTRATIVO (ya no ADMIN). Verificado: sitio y `/api/health` en 200, comparador con 401 sin token.
**Volver atrás:** `AURORA_VERSION=sha-8a5e19fa6eb711408f7d88fc6c7ca4eed9845565`. Pendiente: PC-01 con esta versión.
**Correo:** sigue en modo `console` (no hay `EMAIL_PROVIDER` en `deploy/.env`); para enviarlos, ver el párrafo de la 2.11.0.

**25-11-2026: desplegada la 2.11.0** (`8a5e19f`, imágenes `sha-8a5e19f…`; respaldo previo
`backups/aurora-20261125T175152Z.sql.gz`; migración `e7f1a2b3c412` aplicada). Rol JEFATURA, comparador de médicos,
especialidad y activación por correo. **Correo en modo `console`**: los links de activación quedan en
`dc logs backend` (buscar `/activar?token=`). Para enviarlos de verdad, completar `EMAIL_PROVIDER=smtp` y `SMTP_*`
en `deploy/.env` (la contraseña SMTP la escribe Felipe en el servidor, nunca en el chat) y `dc up -d backend`.

**24-11-2026: desplegada la 2.10.2** (`1ec7904`, imágenes `sha-1ec7904…`; respaldo previo
`backups/aurora-20261124T032923Z.sql.gz`). Limita las solicitudes simultáneas (10 por proceso; el resto en cola, 503
tras 20 s): la 2.10.1 aún se bloqueaba con 100 usuarios en un proceso. **Prueba de carga en este servidor** (copia de
la base en el esquema temporal `carga`, ya borrado): ≈ 20 solicitudes/s; p95 ≤ 3 s hasta 25 usuarios virtuales;
PC-01 (100 usuarios, 15 min) sin errores ni bloqueo, pero p95 de 15 s. Evidencia en la rama del informe
(`docs/informe_final/evidencias/rendimiento_aws_2026-11-24/`). **Volver atrás:**
`AURORA_VERSION=sha-eecc25555781e407bef724cfb18941e66ead78fc` (2.10.1). Para más capacidad: más procesos
(`WEB_CONCURRENCY`, requiere más memoria) o una instancia mayor.

**24-11-2026: desplegada la 2.10.1** (`eecc255`, imágenes `sha-eecc255…`; versión anterior `sha-d945a06…`; respaldo
previo `backups/aurora-20261124T022416Z.sql.gz`). Corrige el bloqueo total de la API con ~50 usuarios concurrentes
(pool auxiliar para métricas y errores; detalle en `docs/CHANGELOG_SPRINTS.md`). Sin migraciones. Verificado: sitio y
`/api/health` en 200, inicio de sesión responde. **Volver atrás:** `AURORA_VERSION=sha-d945a06062ade5ed943f4ae8971f1a8ec802ab38`
en `deploy/.env` y `dc pull && dc up -d`. El rendimiento bajo carga en el servidor (`t4g.micro`) **no está medido**.

**16-11-2026: baja de `hospital-norte`** (prueba real de aurora-admin): respaldo final en su bucket
(`aurora-inst-hospital-norte-databucket-hfaajok0r13s`, que se conserva), pila borrada (servidor, IP y DNS) y 11
parámetros eliminados. **Verificación previa a la evaluación** (contra RDS): crear, leer, editar y eliminar un paciente;
crear un caso (`AUR-2026-000309`, paciente ficticio «Prueba Caso Demo»); 409 al eliminar un paciente con casos; e
informe de gestión PDF de 4 páginas generado desde el Dashboard. Sin errores 5xx.

**16-11-2026: base de datos migrada a Amazon RDS.** `demo.auroracare.cl` usa la RDS `aurora-demo-db` (PostgreSQL
16.15, `db.t4g.micro`, 20 GB gp3 cifrados, us-east-2c, sin acceso público, protección contra borrado). Firewall
`aurora-rds` (`sg-053051bdb38d8381a`): solo el 5432 desde `aurora-web`. Grupo de subredes `aurora-db`. Clave maestra
(`aurora_master`) en **Secrets Manager**, gestionada por RDS. La aplicación usa el usuario `aurora`, con clave generada
en el servidor; solo existe en `deploy/.env` (`DB_DSN`, `sslmode=require`). Se copiaron las 19 tablas y los conteos
coincidieron (273 pacientes, 308 casos, 2.806 eventos de auditoría). Respaldo previo en `backups/` y primero desde RDS:
`backups/aurora-20261116T195958Z.sql.gz`. El plan gratuito limita los respaldos automáticos de RDS a **1 día**; los
volcados diarios a S3 (35 días) siguen siendo el historial largo. El contenedor `db` quedó **apagado con su volumen
intacto**, y la configuración anterior está en `deploy/.env.antes-rds`.
- **Volver atrás** (si hiciera falta): `cp -p deploy/.env.antes-rds deploy/.env`, luego `dc --profile db start db` y
  `dc up -d backend`. Ojo: se pierde lo escrito en RDS después del 16-11-2026.
- **Costo:** +≈ USD 15 al mes (RDS) + USD 0,40 (secreto). Total estimado ≈ USD 26 al mes, sin contar `hospital-norte`.
- **Pendiente:** cuando ya no se necesite volver atrás, borrar `deploy/.env.antes-rds` y el volumen `aurora_pgdata`.
  Revisar en *Earn AWS credits* si la actividad de RDS quedó cumplida. **No** borrar `aurora-demo-db`: ahora es la base
  real.

**15-11-2026 (desplegado `af1629a`, respaldo previo `backups/aurora-20261115T132305Z.sql.gz`; versión anterior
`sha-18183f5…`):** filtros y búsquedas (Dashboard, cola, Casos, Pacientes), sesión por inactividad, pacientes con
páginas, búsqueda sin tildes, meta del modelo 85 % y React Router 7 (detalle en `docs/CHANGELOG_SPRINTS.md`).

**Incidente de acceso (15-11-2026, resuelto el mismo día):** al entrar con Google en AWS Settings o con `aws login`
aparecía otro perfil («aurora.solutions», sin proyectos) en vez del dueño («Try Catch Finally»). El proyecto y el
sitio nunca dejaron de funcionar. Se recuperó entrando a la consola de la cuenta desde el enlace de creación del
proyecto («Start building»), que abrió `527518120225` en us-east-2; desde ahí `aws login` volvió a funcionar. Si se
repite: no reintentar muchas veces, probar ese camino y, si falla, abrir un caso en
https://support.aws.amazon.com/#/contacts/aws-account-support («Account and billing»). Pendiente: invitar a otra
persona del equipo como miembro del proyecto, para no depender de un solo inicio de sesión.

**13-11-2026 (desplegado `18183f5`, respaldo previo `backups/aurora-20261113T123005Z.sql.gz`; versión anterior
`sha-49f1bd4…`):** Administración con resumen, filtros y bitácora legible (`GET /admin/overview`); Ingreso al estilo de la landing; Mi perfil, Parámetros, Privacidad y
Administración con el patrón de Casos y Pacientes; Dashboard con períodos y comparación; PDF con lámina de imágenes y
gráfico por nivel (detalle en `docs/CHANGELOG_SPRINTS.md`).

**13-11-2026:** una dirección por pantalla con React Router (`/cola`, `/casos/AUR-…`, `/pacientes/<id>`, etc.; detalle
en `docs/CHANGELOG_SPRINTS.md`) y **`aurora-admin` versión 1** (ver punto 20; aún no probado en AWS).

**Rediseño del 12-11-2026 (en producción):** landing compacta con el producto como protagonista y carrusel de funciones
(`3000a41`); interior con el mismo tono, sin textos de informe (`f24c8f1`); Casos y Pacientes como lista a todo el ancho
con página propia para cada caso o ficha (`51dc80c`, `566d51c`). Propuesta de diseño en Figma:
https://www.figma.com/design/LwQX5jMjXDEw4h7FvOmDVz (cuenta de Figma del equipo). Guion de presentación:
`docs/GUION_PRESENTACION.md`.
Sin migraciones nuevas desde la 2.6.0. Lo que trajo cada versión está en `docs/CHANGELOG_SPRINTS.md`:

- **2.8.0:** eliminar pacientes sin casos (con casos, bloqueo por la Ley 20.584), informe de gestión en PDF y
  `scripts/seed_demo.py`.
- **2.9.0:** nombre «Aurora Care», landing pública con acceso al login, sección Pacientes y un caso por examen con
  varias imágenes («Nuevo caso» con imágenes y «Agregar imágenes» en el caso; se quitó «Cargar imágenes»).
- **2.9.1:** reportes PDF con el diseño de la interfaz (tipografía Atkinson incrustada, paleta y timbres de nivel).
- **2.9.2:** informe de gestión con relato (resumen, hallazgos, gráficos, lectura por sección y recomendaciones).
- **`702bf84`:** el `Dockerfile` del sitio compila el frontend sin emulación (`--platform=$BUILDPLATFORM`): con QEMU,
  `npm ci` para arm64 tardaba más de 40 minutos y la publicación quedaba colgada.
- **2.10.0:** rediseño completo con una dirección por pantalla, Dashboard con períodos y comparación, PDF con lámina de
  imágenes y gráfico por nivel, y Administración con resumen, filtros y bitácora legible.
- **`d082d4b` + `9a3a942` (dentro de la 2.10.0):** textos de la IA alineados con el modelo (probabilidad de
  malignidad de la CNN, confianza de detección de YOLO), **Mi perfil** e **historia del paciente**. Respaldo previo:
  `backups/aurora-20261111T193250Z.sql.gz`.

**Datos de demostración en producción (11-11-2026):** `python -m scripts.seed_demo` cargó 120 pacientes ficticios (RUT
desde 40.000.000) y 134 casos en 10 semanas, a nombre del médico de prueba (`11111111-1`). Respaldo previo:
`backups/aurora-20261111T145234Z.sql.gz` (restaurarlo para quitarlos; la auditoría no permite borrar). Para la demo,
entrar como el médico de prueba: es quien ve el informe completo, incluido el desempeño del modelo.
**Hecho (11-11-2026, con `9a3a942`):** `python -m scripts.seed_demo --fix-history` dejó el registro y el
consentimiento de los 120 pacientes antes de sus casos, y los ajustes de nivel antes de la revisión. Solo toca RUT
desde 40.000.000 y se puede repetir sin efecto.

## 1. Qué está funcionando

| Pieza | Detalle |
|---|---|
| Sitio | **https://demo.auroracare.cl** (desde el 11-11-2026) y, en paralelo, https://13-184-207-158.sslip.io. HTTPS de Let's Encrypt, renovación automática por Caddy |
| Proyecto de AWS | Nueva experiencia de AWS, **plan gratuito**, región fija **us-east-2** (Ohio). Vence el **10-05-2027** |
| Créditos | **USD 180** al 10-11-2026 (100 iniciales + 80 de actividades). Pendiente: actividad de RDS (+20) |
| Servidor | EC2 `aurora-prod` (`i-0f7427c0dac2fd6b0`), `t4g.micro` arm64, Amazon Linux 2023, disco 10 GB gp3 cifrado, IMDSv2, créditos de CPU «estándar», 2 GB de swap |
| IP fija | Elastic IP `13.184.207.158` (etiqueta `Name=aurora-prod`) |
| Firewall | Grupo `aurora-web`: TCP 80, TCP 443 y UDP 443 desde Internet. **Sin puerto 22** |
| Acceso al servidor | **Session Manager** (EC2 → Conectar → Administrador de sesiones), luego `sudo su - ec2-user` |
| Rol | `AuroraEC2Role` = política `AuroraEC2` (S3 `images/*` y `backups/*`, logs `/aurora/*`) + `AmazonSSMManagedInstanceCore` |
| Contenedores | `/opt/aurora`: `backend` (API) y `web` (Caddy + sitio); `db` apagado desde el 16-11-2026 (base en RDS). Configuración en `deploy/.env` (permisos 600, generado en el servidor; **sus secretos nunca salieron del servidor**) |
| Imágenes | Bucket privado `aurora-imagenes-7k3p9x`: cifrado Fernet (aplicación) + SSE-KMS `aws/s3`, versionado, acceso público bloqueado |
| Ciclo de vida del bucket | Versiones antiguas: 7 días. Respaldos (`backups/`): 35 días. Cargas incompletas: 7 días |
| Base de datos | **Amazon RDS** `aurora-demo-db` (PostgreSQL 16.15, `db.t4g.micro`, cifrada, privada). Respaldo automático de RDS: 1 día (límite del plan gratuito) |
| Respaldo | `deploy/backup_db.sh` diario a las **03:15 hora de Chile** (crontab de `ec2-user`); desde el 16-11-2026 vuelca la RDS (≈ 230 KB) |
| Logs | CloudWatch `/aurora/prod` (backend, db, web), retención 30 días |
| DNS | Route 53, zona `auroracare.cl` (`Z0628464DNWEOT5ICYNC`), registro `demo` → Elastic IP. Delegado en NIC Chile (inscrito el 11-11-2026, vence el 11-11-2027) |
| Tailscale | Instalado en el servidor (11-11-2026): `aurora-ec2`, IP `100.83.18.31`, `--accept-dns=false`, servicio `tailscaled` habilitado al arrancar. Falta Juan (`aurora-modelo`) |
| Presupuesto | `aurora-mensual`: USD 15 al mes, alertas al 85 %, 100 % y pronóstico |
| Modelo de IA | `INFERENCE_PROVIDER=http`, `INFERENCE_URL=http://100.114.99.23:8080` (PC de Juan, `aurora-modelo`, GPU `cuda:0`). Si no responde, se usa la IA simulada con su badge (`INFERENCE_FALLBACK_SIMULATED=true`) |
| Usuarios | ADMIN (Felipe, con email provisorio `admin@aurora-demo.cl`) y médico de prueba `11111111-1` (ficticio) |

**Costo estimado:** ≈ USD 26 al mes desde el 16-11-2026 (EC2 + RDS), descontados de los créditos (USD 177,53 al 16-11-2026, hasta el 10-05-2027).

## 2. Plan para continuar

### Próxima presentación (CRUD + informe de gestión)
- **Guion sugerido:** landing → Ingresar → Pacientes: crear, editar y eliminar un paciente sin casos (con casos aparece
  el aviso de la Ley 20.584) → «Nuevo caso» desde el paciente con varias imágenes (el lado se deduce del nombre:
  `R_CC`, `LMLO`…) → Administración: crear un usuario (contraseña temporal; cambio obligatorio en el primer ingreso)
  y desactivarlo → Dashboard → «Exportar informe PDF».
- **Pendiente de Felipe:** nombres y roles del equipo para tarjetas en «Quiénes somos» de la landing (hoy el texto es
  genérico, sin nombres inventados).
- **Opcional:** enlace de invitación para cuentas nuevas (no existe; hoy es contraseña temporal + cambio obligatorio).

### Prioridad alta
0. **Antes de la defensa (25-11-2026):** desplegar la **2.12.0** (rama `claude/bold-maxwell-13fkwp`, aún no en `main`:
   optimización de consultas y `INFERENCE_BACKUP_URL`), repetir PC-01 sobre una copia de la base y crear la instancia
   de respaldo del modelo (`t4g.small`, detenida salvo en demostraciones; `docs/inferencia_remota.md`, sección 5.1).
   Los resultados se cargan en el informe con `docs/informe_final/trabajo/pendientes_equipo.json`.
1. **Actividad de RDS (+USD 20):** la base real ya está en RDS (16-11-2026). Revisar en *Earn AWS credits* si cuenta;
   si la actividad pide borrar la base, **no** usar `aurora-demo-db`: hacerla con una RDS de prueba aparte.
2. ~~**Probar la restauración de un respaldo**~~ **Hecho el 24-11-2026** (ver arriba).
3. **Cambiar el email del ADMIN** por uno real en Administración → Usuarios.
4. **Limpiar en el servidor:** `deploy/.env.antes-2.7.0` y `deploy/.env.dominio-anterior` (copias con permisos 600 de
   configuraciones previas). Borrarlas cuando no se necesite volver atrás.

### Modelo de IA (opción B, `docs/inferencia_remota.md`)
5. **Guía paso a paso para Juan: `docs/guia_modelo_juan.md`** (incluye al final la parte de Felipe). Estado: el
   servidor ya está en Tailscale. **Conectado el 11-11-2026:** PC de Juan `aurora-modelo` (`100.114.99.23`).
6. **Hecho (11-11-2026):** Tailscale con `aurora-ec2` (`100.83.18.31`) y `aurora-modelo` (`100.114.99.23`, Windows).
   `/health` responde 200 desde el host y desde el contenedor del backend (sin token, `/predict` da 401). Prueba de punta
   a punta con `HttpInferenceProvider` e imagen sintética (sin escribir en la base): `is_simulated=False`, una caja,
   **15 s** para 1,3 MB. La conexión va por relay DERP (São Paulo, ~190 ms), no directa: probablemente el firewall o
   el router de Juan bloquean UDP. Funciona; si se quiere más rapidez, revisar UDP 41641 en el PC de Juan.
   **Pendiente (Felipe):** confirmar que *Disable key expiry* quedó activo en `aurora-ec2` (y en `aurora-modelo`).
   **El día de la defensa:** PC de Juan encendido, sin suspensión, con Tailscale y el servicio arriba (ver la guía).
7. Si se quiere **todo en AWS:** `t4g.medium` + perfil `inference` (≈ USD 28 al mes), o Lambda. Detalle en la
   sección 5 de `docs/inferencia_remota.md`.

### Seguridad y cumplimiento
8. ~~Escaneo OWASP ZAP~~ **Hecho el 24-11-2026** (0 altas). Pendiente: escaneo autenticado de la API.
9. **Historial de Session Manager:** contiene la contraseña temporal del ADMIN (ya reemplazada en el primer ingreso).
   Se puede borrar o dejar expirar.
10. **Rotar los secretos de la v1.0** en cada instalación local (`python -m scripts.rotate_secrets --db-password`).
11. Para **datos reales** (piloto): decidir la región (`us-east-2` con DPA, Chile con funciones avanzadas o
    instalación local), aceptar el DPA de AWS y revisar la lista de la sección 10 de `docs/despliegue_aws.md`.

### Orden y limpieza
12. Borrar la rama `claude/bold-maxwell-13fkwp` en GitHub (su contenido ya está en `main`):
    `git push origin --delete claude/bold-maxwell-13fkwp`.
13. ~~Tags de versión~~: **hechos (13-11-2026)**, `v2.0.0` a `v2.10.0` en GitHub. Las próximas versiones se etiquetan
    desde un PC (la nube no puede subir tags), un tag por vez para que se publiquen sus imágenes. En PowerShell 5 no
    existe `&&`: separar los comandos con `;`.
14. Sacar del repositorio los pesos del modelo (≈63 MB) y llevarlos a un almacenamiento de artefactos.

### Dominio propio: `auroracare.cl` (listo; antes se pensó en `aurorahealth.cl`)
15. ~~Inscripción en NIC Chile~~: **hecha (11-11-2026), vence el 11-11-2027** (renovar en NIC antes de esa fecha).
    Servidores DNS: `ns-1350.awsdns-40.org`, `ns-862.awsdns-43.net`, `ns-73.awsdns-09.com`, `ns-1730.awsdns-24.co.uk`.
16. ~~Zona en Route 53~~: **hecha (11-11-2026).** Zona pública `auroracare.cl`, ID `Z0628464DNWEOT5ICYNC`
    (USD 0,50 al mes). Registro `A` `demo` → `13.184.207.158` (TTL 300).
17. ~~Apuntar el sitio~~: **hecho (11-11-2026).** En `deploy/.env`:
    `SITE_ADDRESS="demo.auroracare.cl, 13-184-207-158.sslip.io"` (Caddy saca certificado para las dos) y
    `PUBLIC_URL=https://demo.auroracare.cl`. Los valores anteriores quedaron en `deploy/.env.dominio-anterior`.
    Opcional: que sslip.io redirija al dominio (bloque extra en `deploy/Caddyfile`) o quitarla de `SITE_ADDRESS`.
18. **Marca:** antes de usar «Aurora Care» comercialmente, revisar en **INAPI** que no haya una marca igual en
    salud o software.

### Venta a varias instituciones (decisión del 11-11-2026; `aurora-admin` v1 hecho el 13-11-2026, sin probar en AWS)
19. **Modelo elegido:** **una instancia por institución**, todo en **una cuenta de AWS del equipo** (cobran una
    mensualidad que incluye la infraestructura). Cada hospital: su EC2, base de datos, bucket, secretos y subdominio
    (`<hospital>.auroracare.cl`). Aislamiento total y **sin cambios al código**.
20. **`aurora-admin` (versión 1, 13-11-2026):** `deploy/aurora-admin/` (plantilla `institucion.yaml`, script
    `aurora_admin.py`, guía `README.md`). Ejecutable con menú para Windows, macOS y Linux en el release **aurora-admin**
    (https://github.com/conEFE/Proyecto-Aurora/releases/tag/aurora-admin), recompilado por el workflow `aurora-admin`
    al cambiar esa carpeta. Pide una **clave de operador** que define Felipe (en AWS solo queda su huella, en
    `/aurora-admin/clave-operador`); por eso **un agente no puede ejecutarlo**: la prueba la hace Felipe (opción 1,
    institución `prueba`; después opción 8 para darla de baja). Instala la última versión publicada (`sha-<commit>`)
    y deja configuración y secretos en Parameter Store (`/aurora/<institución>/`). Validado con `cfn-lint`,
    `validate-template` y pruebas sin AWS; **la creación real de una institución está pendiente**.
    Plan original:
    Opciones: inscribir institución (≈ 15 min: servidor, IP, bucket, rol, secretos en Parameter Store, registro DNS,
    instalación, respaldo y primer administrador), listar con estado, versión y costo (etiquetas por institución),
    actualizar una o todas, respaldar o restaurar, pausar o reactivar, y dar de baja exportando los datos. Más
    adelante, un panel web de superadministrador. Estimación: un par de días para la versión 1.
22. **Pendiente: aurora-admin con RDS (implementación final).** Hoy cada institución nueva usa PostgreSQL en
    contenedor (`COMPOSE_PROFILES=db` en `institucion.yaml`). Para que use RDS como `demo`:
    - **Plantilla `institucion.yaml`:**
      - Agregar `AWS::RDS::DBSubnetGroup`, un security group propio (5432 solo desde el SG de la instancia) y
        `AWS::RDS::DBInstance`: PostgreSQL 16, `db.t4g.micro`, 20 GB gp3, cifrada, privada, `ManageMasterUserPassword`
        y `DeletionProtection`, con `DeletionPolicy: Snapshot`.
      - Retención de respaldos: 1 día en el plan gratuito y 7 en el pagado (parámetro).
      - La instancia EC2 va con `DependsOn` a la base.
    - **Arranque (UserData):**
      - Quitar `COMPOSE_PROFILES=db`.
      - Leer la clave maestra de Secrets Manager con un permiso **limitado a ese secreto**.
      - Crear el usuario `aurora` con clave generada en el servidor, dejar `DB_DSN` en `deploy/.env` y no guardar la
        clave maestra en disco.
      - Mismos pasos que la migración del 16-11-2026: rol, `ALTER DATABASE … OWNER TO aurora`,
        `ALTER SCHEMA public OWNER TO aurora`.
    - **`aurora_admin.py`:**
      - Opción «base: RDS o contenedor» al inscribir (RDS por defecto).
      - La baja ofrece una instantánea final y quita la protección contra borrado.
      - «Ver instituciones» muestra el estado de la base.
      - Ya no genera `POSTGRES_PASSWORD` con RDS.
    - **Instituciones existentes:** migrar `hospital-norte` con el mismo procedimiento de `demo`, o darla de baja y
      volver a crearla.
    - **Costo por institución:** de ≈ USD 10 a ≈ USD 25 al mes. Ajustar el texto del README y del menú.
    - **Pruebas:** `cfn-lint`, `validate-template`, las pruebas sin AWS del script y una inscripción real de prueba con
      su baja.
21. **Antes de vender:** el modelo de IA es un prototipo no validado y podría requerir registro como dispositivo
    médico en el **ISP**. Además: **contrato de encargo** con cada institución (ellos son responsables y el equipo es
    encargado del tratamiento), textos de consentimiento y reportes con el nombre de cada hospital, **salir del plan
    gratuito** (pruebas, vence en mayo) y definir soporte y SLA. Con muchos clientes, evaluar una cuenta de AWS por
    cliente.

## 3. Operación del servidor (comandos)

Entrar: EC2 → `aurora-prod` → **Conectar** → **Administrador de sesiones**. Luego:

```bash
sudo su - ec2-user
cd /opt/aurora
alias dc='docker compose -f docker-compose.yml -f deploy/docker-compose.prod.yml --env-file deploy/.env'
```

| Tarea | Comando |
|---|---|
| Estado | `dc ps` |
| Logs recientes | `dc logs --tail 100 backend` (o `web`, `db`). También en CloudWatch `/aurora/prod` |
| Actualizar a una versión nueva | `git pull`, cambiar `AURORA_VERSION` en `deploy/.env` por el tag de imagen publicado (`sha-…` o `vX.Y.Z`), `dc pull && dc up -d` (las migraciones se aplican solas) |
| Respaldo manual | `./deploy/backup_db.sh` |
| Último respaldo | `tail -3 /home/ec2-user/aurora-backup.log` |
| Reiniciar todo | `dc restart` |
| Apagar para ahorrar | Detener la instancia en la consola (siguen cobrándose el disco y la IP, ≈ USD 4 al mes) |

**Publicar imágenes nuevas:** en GitHub, *Actions → Publicar imágenes → Run workflow* (rama `main`), o un tag
`vX.Y.Z` subido desde un PC. Tarda unos 3 a 5 minutos; si la imagen `web` pasa de 15 minutos, algo está mal (antes de
`702bf84` el frontend se compilaba emulado y podía colgarse).

**Si el CI falla en «Imágenes Docker y prueba de humo» con `context deadline exceeded` al descargar `postgres`:** es
una falla pasajera del registro `public.ecr.aws`, no del código. Se resuelve con *Re-run jobs*.

## 4. Para agentes de Claude que continúen este trabajo

- **Acceso a AWS desde una sesión en la nube:** perfil `aurora` con `aws login --remote --region us-east-2 --profile aurora`.
  Se muestra un enlace, el usuario inicia sesión y pega el código. La sesión dura 12 horas y se renueva hasta 90 días,
  pero en una sesión nueva hay que repetirlo, porque el contenedor no conserva `~/.aws`. Hay que permitir
  `signin.aws.amazon.com` en la red del entorno.
- **Comandos en el servidor sin SSH:** SSM `SendCommand` (`AWS-RunShellScript`) sobre `i-0f7427c0dac2fd6b0`. Ojo: el
  historial de SSM guarda los parámetros, así que **nunca pasar secretos** en un comando ni leerlos para mostrarlos en
  el chat. Los secretos viven solo en `/opt/aurora/deploy/.env`.
- **Servidor MCP de AWS (`aws-mcp`):** a veces no conecta. Si no está, usar el AWS CLI con `--profile aurora`.
- **Commits:** en `main`, con la autoría de Felipe (la misma de los commits anteriores) y **sin coautoría de Claude**
  (pedido del equipo). Desde la nube no se pueden subir tags.
- **Imágenes Docker:** se bajan desde `public.ecr.aws` (Docker Hub limita las descargas). Para construirlas en el
  entorno en la nube hay que agregar el CA del proxy en una copia temporal del Dockerfile (ver `/root/.ccr/README.md`),
  nunca en el Dockerfile del repositorio.
- **Desplegar una versión (patrón usado el 11-11-2026):** commit en `main` → *Publicar imágenes* con
  `workflow_dispatch` (herramienta de GitHub `actions_run_trigger`) → respaldo (`./deploy/backup_db.sh`) si hay
  cambios de datos → por SSM, como `ec2-user`: esperar con `docker manifest inspect` a que existan
  `$AURORA_IMAGE_PREFIX-web:sha-…` y `-backend:sha-…`, `git pull --ff-only`, cambiar `AURORA_VERSION`,
  `dc pull backend web && dc up -d backend web`, y probar `https://demo.auroracare.cl/api/health` y el `<title>`.
  Un despliegue a producción necesita la confirmación explícita de Felipe en el chat (el modo automático lo bloquea).
- **`dc exec` dentro de un script de SSM** (`bash -s <<EOF`) se come el resto del script por la entrada estándar:
  agregar `</dev/null` a cada `dc exec` y `dc logs`. Pasó el 13-11-2026: el despliegue salió bien, pero las
  comprobaciones finales no corrieron.
- **El estado de SSM puede decir `Success` aunque el script falle:** el último comando (`rm -f`) define el estado.
  Leer siempre `StandardOutputContent` y `StandardErrorContent` (p. ej., `manifest unknown` = imagen aún no publicada).
- **Nivel de ayuda en AWS:** el usuario eligió **alto** (explicar cada paso, proponer alternativas y buenas
  prácticas).

## 5. Dónde está la documentación

- `docs/despliegue_aws.md`: guía completa (este despliegue sigue esa guía, opción de costo mínimo).
- `docs/inferencia_remota.md`: modelo en el PC de Juan con Tailscale y cómo moverlo a AWS.
- `docs/guia_modelo_juan.md`: pasos para Juan (y para Felipe) para conectar el modelo.
- `DESIGN.md` y `PRODUCT.md`: sistema visual (también lo usan los PDF, vía `src/utils/pdfTheme.ts`) y contexto de producto.
- `docs/cumplimiento_legal.md` y `docs/seguridad_owasp.md`: cumplimiento y seguridad.
- `docs/CHANGELOG_SPRINTS.md`: qué se hizo en cada versión.

- 16-11-2026: desplegado `d945a06` (generar/copiar contraseña temporal en Administración). Respaldo previo `backups/aurora-20261116T124928Z.sql.gz`; health 200; modelo de Juan no alcanzable (respaldo simulado activo).
