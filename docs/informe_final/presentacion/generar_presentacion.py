# -*- coding: utf-8 -*-
"""Presentación de defensa del Informe Final (versión formal, 30-11-2026).

Usa solo el marco de la plantilla de la Unidad 2 (portada, diseño «2_Contenido» con barras, logo y pie, y diapositiva
de cierre). El contenido es texto, tablas y figuras tomados del informe, citando su numeración; sin tarjetas con
íconos, cifras destacadas ni frases de remate.

Uso (desde esta carpeta):  python3 generar_presentacion.py
Entrada: plantilla_u2.pptx y ../figuras/. Salida: Presentacion_Aurora_Informe_Final.pptx
"""
import copy
from pptx import Presentation
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt
from PIL import Image

FIG = "../figuras/"
RED, TXT, GRIS, BLANCO = RGBColor(0xC0, 0, 0), RGBColor(0x53, 0x53, 0x53), RGBColor(0xF2, 0xF2, 0xF2), RGBColor(0xFF, 0xFF, 0xFF)
X0, W0 = 1.5, 23.66          # margen izquierdo y ancho útil (in)
Y0 = 2.75                     # inicio del contenido bajo el título

prs = Presentation("plantilla_u2.pptx")
SLIDES = list(prs.slides)
PORTADA = SLIDES[0]
CIERRE = next(s for s in SLIDES if any(sh.has_text_frame and "Gracias por su atención" in sh.text_frame.text for sh in s.shapes))
LAYOUT = next(l for m in prs.slide_masters for l in m.slide_layouts if l.name == "2_Contenido")

# Se eliminan todas las diapositivas de la plantilla salvo la portada y el cierre
lst = prs.slides._sldIdLst
for sld, s in zip(list(lst), SLIDES):
    if s not in (PORTADA, CIERRE):
        prs.part.drop_rel(sld.get(qn("r:id")))
        lst.remove(sld)


# ------------------------------------------------------------------ utilidades
def _run(p, text, size, color=TXT, bold=False, italic=False):
    r = p.add_run(); r.text = text
    f = r.font; f.size = Pt(size); f.color.rgb = color; f.bold = bold; f.italic = italic
    return r


def _bullet(p, on):
    pPr = p._p.get_or_add_pPr()
    for tag in ("a:buNone", "a:buChar", "a:buAutoNum"):
        for e in pPr.findall(qn(tag)):
            pPr.remove(e)
    if on:
        pPr.set("marL", str(int(Inches(0.38)))); pPr.set("indent", str(int(-Inches(0.38))))
        bu = pPr.makeelement(qn("a:buChar"), {"char": "•"}); pPr.append(bu)
    else:
        pPr.set("marL", "0"); pPr.set("indent", "0")
        pPr.append(pPr.makeelement(qn("a:buNone"), {}))


def nueva(seccion, titulo):
    """Diapositiva de contenido con el marco de la plantilla: sección arriba a la izquierda y título a la derecha."""
    s = prs.slides.add_slide(LAYOUT)
    for ph in list(s.placeholders):
        if ph.placeholder_format.idx == 13:
            ph.text_frame.text = seccion
            _bullet(ph.text_frame.paragraphs[0], False)
        else:
            ph._element.getparent().remove(ph._element)
    tb = s.shapes.add_textbox(Inches(10.9), Inches(1.39), Inches(14.8), Inches(0.71))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.RIGHT
    _run(p, titulo, 30, RED)
    return s


def texto(s, x, y, w, h, bloques, size=24, after=10):
    """bloques: lista de str (párrafo), ("•", str) viñeta o ("h", str) subtítulo en negrita."""
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.TOP
    for side in ("left", "right", "top", "bottom"):
        setattr(tf, "margin_" + side, 0)
    first = True
    for b in bloques:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.space_after = Pt(after); p.line_spacing = 1.1
        if isinstance(b, tuple) and b[0] == "•":
            _bullet(p, True); _run(p, b[1], size)
        elif isinstance(b, tuple) and b[0] == "h":
            _bullet(p, False); p.space_before = Pt(6); _run(p, b[1], size, bold=True)
        else:
            _bullet(p, False); _run(p, b, size)
    return tb


def tabla(s, x, y, anchos, filas, size=20, alto=0.62, negrita_col0=False, alinear=None, alto_enc=None, arriba=False, negrita_ultima=False):
    """Tabla con encabezado rojo y filas alternas blanco/gris. alinear: {col: PP_ALIGN}."""
    n, m = len(filas), len(anchos)
    gf = s.shapes.add_table(n, m, Inches(x), Inches(y), Inches(sum(anchos)), Inches(alto * n))
    t = gf.table
    tblPr = gf._element.find(".//" + qn("a:tblPr"))
    sid = tblPr.find(qn("a:tableStyleId"))
    if sid is None:
        sid = tblPr.makeelement(qn("a:tableStyleId"), {}); tblPr.append(sid)
    sid.text = "{2D5ABB26-0587-4C30-8999-92F81FD0307C}"  # sin estilo: los colores se fijan abajo
    for j, w in enumerate(anchos):
        t.columns[j].width = Inches(w)
    for i, fila in enumerate(filas):
        t.rows[i].height = Inches(alto_enc if (i == 0 and alto_enc) else alto)
        for j in range(m):
            c = t.cell(i, j)
            c.fill.solid(); c.fill.fore_color.rgb = RED if i == 0 else (BLANCO if i % 2 else GRIS)
            c.margin_left = c.margin_right = Inches(0.14); c.margin_top = c.margin_bottom = Inches(0.06)
            c.vertical_anchor = MSO_ANCHOR.TOP if (arriba and i > 0) else MSO_ANCHOR.MIDDLE
            tf = c.text_frame; tf.word_wrap = True
            p = tf.paragraphs[0]
            if alinear and j in alinear:
                p.alignment = alinear[j]
            val = fila[j] if j < len(fila) else ""
            _run(p, val, size, BLANCO if i == 0 else TXT,
                 bold=(i == 0 or (negrita_col0 and j == 0) or (negrita_ultima and i == n - 1)))
    return gf


def figura(s, ruta, x, y, w, h, leyenda=None, fuente=None):
    """Imagen ajustada al recuadro, con la leyenda del informe arriba y la fuente abajo."""
    top = y
    if leyenda:
        texto(s, x, y, w, 0.5, [leyenda], size=20, after=0)
        top = y + 0.62
    hh = h - (0.62 if leyenda else 0) - (0.5 if fuente else 0)
    iw, ih = Image.open(ruta).size
    k = min(w / iw, hh / ih)
    nw, nh = iw * k, ih * k
    s.shapes.add_picture(ruta, Inches(x + (w - nw) / 2), Inches(top), Inches(nw), Inches(nh))
    if fuente:
        texto(s, x, top + nh + 0.08, w, 0.4, [fuente], size=16, after=0)


def nota(s, t):
    s.notes_slide.notes_text_frame.text = t


def pie(s, t):
    """Nota al pie, en la parte inferior del área de contenido."""
    texto(s, X0, 12.55, W0, 0.5, [t], size=16, after=0)


# ================================================================ PORTADA
for shp in PORTADA.shapes:
    if shp.has_text_frame and shp.text_frame.text.strip() == "Desarrollo e implementación":
        r = shp.text_frame.paragraphs[0].runs
        r[0].text = "Informe final"
        for extra in r[1:]:
            extra.text = ""
nota(PORTADA, "(15 s) Presentamos Proyecto Aurora, una plataforma web de apoyo a la detección temprana y la priorización de "
     "casos sospechosos de cáncer de mama. La plataforma apoya y no reemplaza el criterio médico.")

# ================================================================ 1. PROBLEMA
s = nueva("Problema", "Identificación del problema")
texto(s, X0, Y0, 11.4, 9.6, [
    ("h", "Necesidad"),
    "No existe una solución integrada que centralice la información de pacientes y casos con sospecha de cáncer de mama, "
    "organice su priorización y permita seguir las etapas del proceso de atención (cap. II).",
    ("•", "Antecedentes, exámenes e imágenes distribuidos entre distintos medios."),
    ("•", "Priorización sin criterios explícitos ni estandarizados."),
    ("•", "Sin indicadores consolidados de estados y tiempos."),
    ("•", "La gestión de imágenes y del análisis automatizado exige seguridad, disponibilidad y trazabilidad."),
])
texto(s, 13.5, Y0, 11.66, 9.6, [
    ("h", "Impacto"),
    ("•", "En Chile se registran cerca de 5.141 casos nuevos y 1.829 defunciones al año (GLOBOCAN 2024)."),
    ("•", "Las Garantías Explícitas en Salud fijan plazos máximos: 45 días para confirmar el diagnóstico, 45 para la "
          "etapificación y 30 para iniciar el tratamiento."),
    ("h", "Solución propuesta"),
    "Una plataforma web que gestiona pacientes, casos, exámenes e imágenes, prioriza con un módulo de triage "
    "configurable y entrega reportes e indicadores. La evaluación y la decisión diagnóstica siguen siendo del profesional de salud.",
])
nota(s, "(45 s) El problema es la ausencia de una solución integrada para la gestión inicial de estos casos: la información "
     "está dispersa, la priorización no tiene criterios explícitos y no hay indicadores. El impacto: más de cinco mil casos "
     "nuevos al año en Chile y plazos GES que exigen priorizar a tiempo. Nuestra propuesta es una plataforma web de apoyo a la "
     "gestión y a la revisión clínica, que no reemplaza la decisión del médico.")

s = nueva("Problema", "Soluciones existentes y diferenciación")
tabla(s, X0, Y0, [4.4, 8.3, 10.96], [
    ["Dimensión", "Productos CADe/CADx (Transpara, Lunit INSIGHT MMG, ProFound AI)", "Proyecto Aurora"],
    ["Objeto principal", "Análisis de la imagen: hallazgos y puntaje de sospecha por examen", "Gestión del caso: paciente, consentimiento, exámenes, triage, revisión, reporte e indicadores"],
    ["Priorización", "Puntaje de la imagen", "Reglas clínicas configurables (BI-RADS, síntomas, antecedentes, edad); el resultado del modelo es un insumo más"],
    ["Integración", "PACS y estaciones de lectura; formato DICOM", "Navegador web; no requiere HIS, RIS ni PACS (DICOM pendiente)"],
    ["Condición regulatoria", "Autorización FDA 510(k) y marcado CE", "Prototipo sin autorización sanitaria ni validación clínica"],
    ["Trazabilidad", "Según el producto y la integración", "Consentimiento versionado, solicitudes de titulares y bitácora de auditoría"],
    ["Costo", "Licencia comercial", "Código abierto; suscripción proyectada de $1.200.000 mensuales"],
], size=20, alto=1.18, negrita_col0=True)
pie(s, "Fuente: Informe Final, Tabla 6.")
nota(s, "(40 s) Existen productos de IA autorizados para mamografía. Analizan la imagen y requieren integración con PACS. Aurora "
     "se diferencia en que gestiona el caso completo y prioriza con reglas clínicas configurables, usando el modelo solo como un "
     "insumo. A diferencia de esos productos, es un prototipo sin autorización sanitaria.")

# ================================================================ 2. CANVAS
s = nueva("Modelo de negocio", "Modelo de negocio CANVAS")
canvas = [
    ["Socios clave", "Actividades clave", "Propuesta de valor", "Relación con clientes", "Segmentos de clientes"],
    ["Amazon Web Services (infraestructura).\nNueva Clínica Cordillera, institución de referencia (sin acuerdo formal).\nMédicos revisores del triage y del modelo.",
     "Desarrollo y mantención de la plataforma.\nImplementación y soporte.\nValidación del modelo.",
     "Gestión del caso completo con priorización configurable por los médicos.\nResultado automatizado como apoyo, validado por el médico.\nFunciona en el navegador, sin integrar HIS, RIS ni PACS.",
     "Soporte de lunes a viernes, 08:00 a 20:00, con niveles de servicio (Tabla 40).",
     "Clínicas privadas medianas con imagenología en las regiones Metropolitana, de Valparaíso y del Biobío.\nCentros de diagnóstico mamario y oncológicos.\nMercado disponible: 121 instituciones."],
    ["", "Recursos clave", "", "Canales", ""],
    ["", "Plataforma y modelo propios.\nDatos públicos CBIS-DDSM y CMMD.\nEquipo de tres integrantes.\nInfraestructura en AWS.", "", "Venta directa a instituciones.\nServicio web por suscripción.", ""],
]
g = tabla(s, X0, Y0, [4.73] * 5, canvas, size=18, alto=0.5, arriba=True)
t = g.table
for (r, c) in [(2, 0), (3, 0), (2, 2), (3, 2), (2, 4), (3, 4)]:
    t.cell(r, c).fill.solid(); t.cell(r, c).fill.fore_color.rgb = GRIS if r % 2 == 0 else BLANCO
t.cell(1, 0).merge(t.cell(3, 0)); t.cell(1, 2).merge(t.cell(3, 2)); t.cell(1, 4).merge(t.cell(3, 4))
for c in (1, 3):  # subtítulos de la fila 2 con el mismo formato del encabezado
    cell = t.cell(2, c); cell.fill.solid(); cell.fill.fore_color.rgb = RED
    for r_ in cell.text_frame.paragraphs[0].runs:
        r_.font.color.rgb = BLANCO; r_.font.bold = True
for r, h in enumerate([0.55, 2.7, 0.55, 1.7]):
    t.rows[r].height = Inches(h)
tabla(s, X0, 9.0, [11.83, 11.83], [
    ["Estructura de costos", "Fuentes de ingresos"],
    ["Inversión inicial de $70.000.000; costos operacionales de $108 a $174 millones al año (Tabla 62).\nPrototipo: $47.074.638 (Tabla 58).",
     "Suscripción mensual de $1.200.000 por establecimiento.\nDe 5 clientes ($72 millones) en el año 1 a 26 ($374,4 millones) en el año 5 (Tabla 57)."],
], size=18, alto=1.3, alto_enc=0.55, arriba=True)
pie(s, "Elaboración propia a partir de los capítulos IV y XIV del Informe Final.")
nota(s, "(60 s) Los segmentos son clínicas privadas medianas con imagenología y centros de diagnóstico mamario y oncológicos; el "
     "mercado disponible son 121 instituciones. La propuesta de valor es gestionar el caso completo con una priorización que "
     "configuran los médicos, sin integraciones previas. Los socios clave son AWS, una institución para el piloto, que aún no tiene "
     "acuerdo formal, y médicos revisores. Los ingresos vienen de una suscripción de 1,2 millones mensuales por establecimiento. "
     "Los costos parten con una inversión de 70 millones.")

# ================================================================ 3. TECNOLOGÍAS
s = nueva("Tecnologías", "Tecnologías seleccionadas")
tabla(s, X0, Y0, [4.6, 11.2, 7.86], [
    ["Capa", "Tecnología", "Uso en Aurora"],
    ["Frontend", "React 18, TypeScript, Vite, Tailwind CSS; jsPDF", "Interfaz web y reportes PDF"],
    ["Backend", "Python, FastAPI, Pydantic, SQLAlchemy 2, Alembic", "API REST y migraciones versionadas"],
    ["Seguridad", "PyJWT, bcrypt, cryptography (Fernet)", "Sesiones, contraseñas y cifrado de imágenes"],
    ["Datos", "PostgreSQL 16 (Amazon RDS); Amazon S3", "Base de datos e imágenes cifradas"],
    ["Análisis automatizado", "PyTorch (CNN ResNet18); Ultralytics YOLO11s", "Clasificación y localización (prototipo)"],
    ["Despliegue", "Docker, Docker Compose, Caddy, GitHub Actions", "Contenedores, HTTPS e integración continua"],
    ["Nube y red", "Amazon Web Services (EC2, RDS, S3, Route 53, CloudWatch); Tailscale", "Entorno de demostración y red privada con el equipo con GPU"],
    ["Calidad", "pytest, ruff, ESLint, OWASP ZAP", "Pruebas, análisis estático y escaneo de seguridad"],
], size=19, alto=0.8, negrita_col0=True)
texto(s, X0, 10.15, W0, 2.2, [
    "Hardware: tres notebooks de desarrollo con monitores, disco de respaldo, router y UPS, cotizados en $3.636.710 (Tabla 60), "
    "y un equipo con GPU NVIDIA RTX 3060 para el servicio de inferencia (Tabla 33).",
    "Servicios TI: GitHub, Figma y Microsoft 365 (Tabla 27).",
], size=19, after=4)
pie(s, "Fuente: Informe Final, Tablas 26, 27, 33 y 60. Todo el software base es de código abierto.")
nota(s, "(30 s) La interfaz está hecha en React con TypeScript, la API en FastAPI con SQLAlchemy y Alembic, y los datos en "
     "PostgreSQL sobre Amazon RDS, con las imágenes cifradas en S3. El análisis automatizado usa PyTorch y YOLO como prototipo. "
     "Se despliega con contenedores Docker, Caddy para HTTPS y GitHub Actions para la integración continua.")

s = nueva("Tecnologías", "Evaluación tecnológica: pesos de los criterios (AHP)")
texto(s, X0, Y0, 12.4, 0.6, [("h", "Matriz de comparación por pares")], after=4)
tabla(s, X0, Y0 + 0.75, [3.6, 1.0, 1.0, 1.0, 1.0, 1.0, 1.7, 1.9], [
    ["Criterio", "C1", "C2", "C3", "C4", "C5", "Peso AHP", "Peso adoptado"],
    ["C1 Adecuación técnica", "1", "2", "2", "2", "2", "32,6%", "30%"],
    ["C2 Dominio del equipo", "1/2", "1", "2", "2", "2", "24,7%", "25%"],
    ["C3 Costo", "1/2", "1/2", "1", "1", "1", "14,2%", "15%"],
    ["C4 Seguridad y ecosistema", "1/2", "1/2", "1", "1", "1", "14,2%", "15%"],
    ["C5 Integración y escalabilidad", "1/2", "1/2", "1", "1", "1", "14,2%", "15%"],
], size=18, alto=0.75, negrita_col0=True, alinear={i: PP_ALIGN.CENTER for i in range(1, 8)})
texto(s, X0, Y0 + 5.65, 12.4, 3.4, [
    ("h", "Consistencia de los juicios"),
    "λmáx = 5,058;  IC = (λmáx − n) ÷ (n − 1) = 0,015;  RC = IC ÷ IA = 0,015 ÷ 1,12 = 0,013.",
    "RC es muy inferior al límite de 0,10 (Saaty, 1980): los juicios son consistentes. Los pesos se redondearon a múltiplos "
    "de cinco para facilitar su lectura.",
], size=19, after=6)
texto(s, 14.6, Y0, 10.56, 9.6, [
    ("h", "Procedimiento"),
    "1. Se definieron cinco criterios a partir de los requerimientos no funcionales y de las restricciones del proyecto "
    "(tres integrantes, ocho sprints).",
    "2. Se compararon los criterios por pares: C1 levemente más importante que los demás; C2 levemente más importante que "
    "C3, C4 y C5; estos tres, iguales entre sí.",
    "3. El peso de cada criterio es la media geométrica normalizada de su fila.",
    "4. Cada alternativa se puntuó de 1 a 5 con una escala anclada (por ejemplo, en C2: 1 = ningún integrante la ha usado; "
    "5 = los tres la usaron en proyectos previos).",
    "5. El puntaje total es la suma ponderada:",
    ("h", "Total = 0,30·C1 + 0,25·C2 + 0,15·C3 + 0,15·C4 + 0,15·C5"),
], size=19, after=7)
pie(s, "Fuente: Informe Final, capítulo IX (9.1) y Tablas 20 a 22.")
nota(s, "(40 s) La selección no fue a criterio: usamos una matriz de decisión ponderada con pesos calculados por el proceso analítico "
     "jerárquico. Comparamos los criterios de a pares; el peso es la media geométrica normalizada de cada fila. La razón de "
     "consistencia es 0,013, muy bajo el límite de 0,10, así que los juicios son consistentes. Cada alternativa se puntuó de 1 a 5 "
     "con una escala anclada y el total es la suma ponderada.")

s = nueva("Tecnologías", "Evaluación tecnológica: matriz de decisión ponderada")
tabla(s, X0, Y0, [3.0, 4.4, 0.95, 0.95, 0.95, 0.95, 0.95, 1.35], [
    ["Componente", "Alternativa", "C1", "C2", "C3", "C4", "C5", "Total"],
    ["Frontend", "React + TypeScript", "5", "5", "5", "4", "4", "4,70"],
    ["", "Angular", "5", "2", "5", "5", "4", "4,10"],
    ["", "Vue.js", "4", "3", "5", "4", "4", "3,90"],
    ["Backend", "FastAPI", "5", "4", "5", "4", "5", "4,60"],
    ["", "Django REST Framework", "5", "3", "5", "5", "5", "4,50"],
    ["", "Node.js + Express", "4", "3", "5", "3", "2", "3,45"],
    ["Base de datos", "PostgreSQL", "5", "4", "5", "5", "5", "4,75"],
    ["", "MySQL", "4", "4", "5", "4", "4", "4,15"],
    ["", "MongoDB", "3", "3", "4", "4", "4", "3,45"],
    ["Nube", "Amazon Web Services", "5", "4", "3", "5", "5", "4,45"],
    ["", "Microsoft Azure", "5", "3", "3", "5", "4", "4,05"],
    ["", "Google Cloud Platform", "5", "2", "3", "5", "5", "3,95"],
    ["Detección (IA)", "YOLO", "4", "5", "4", "4", "5", "4,40"],
    ["", "Faster R-CNN", "4", "3", "5", "4", "4", "3,90"],
    ["", "RetinaNet", "4", "3", "5", "4", "4", "3,90"],
], size=16, alto=0.58, negrita_col0=True, alinear={i: PP_ALIGN.CENTER for i in range(2, 8)})
texto(s, 15.4, Y0, 9.76, 9.6, [
    ("h", "Ejemplo de cálculo"),
    "React + TypeScript: 0,30·5 + 0,25·5 + 0,15·5 + 0,15·4 + 0,15·4 = 4,70.",
    ("h", "Robustez de la elección"),
    "Con los pesos AHP sin redondear, la elegida sigue primera en los cinco componentes. Con pesos iguales, sigue primera en "
    "cuatro, con al menos 0,40 puntos de ventaja, y en el backend empata (Tabla 25).",
    ("h", "Criterio cualitativo: el backend"),
    "Con pesos iguales, FastAPI empata con Django REST Framework (4,60). Se eligió FastAPI porque su modelo asíncrono permite "
    "invocar el servicio de inferencia sin bloquear la API, Pydantic valida los datos clínicos de entrada y la documentación "
    "OpenAPI automática facilita las pruebas de integración.",
], size=19, after=7)
pie(s, "Fuente: Informe Final, Tablas 23 a 25. Puntajes de 1 a 5 con la escala anclada de la Tabla 22.")
nota(s, "(45 s) Esta es la matriz completa: cada alternativa con su puntaje por criterio y el total ponderado. Por ejemplo, React suma "
     "4,70. La elección es robusta: con otros esquemas de pesos la elegida sigue primera. El único empate es el backend con pesos "
     "iguales, y ahí decidimos con un criterio cualitativo: el modelo asíncrono de FastAPI, la validación con Pydantic y la "
     "documentación automática. Si preguntan por la CNN: la matriz evaluó el detector; el clasificador ResNet18 se incorporó "
     "durante el desarrollo del modelo (sección 10.7.1.1).")

# ================================================================ 4. CASOS DE USO
s = nueva("Casos de uso", "Casos de uso principales")
figura(s, FIG + "cap10_casos_uso.png", X0, Y0, 10.6, 10.2,
       "Figura 8. Diagrama de casos de uso de la plataforma", "Fuente: Informe Final. En amarillo, CU17 a CU20.")
texto(s, 12.9, Y0, 12.26, 9.6, [
    ("h", "Actores y mínimo privilegio"),
    ("•", "Personal administrativo: pacientes, casos, imágenes y comparador de médicos."),
    ("•", "Médico: cola priorizada, revisión, validación del resultado automatizado, firma y parámetros del triage."),
    ("•", "Administrador del sistema: usuarios, roles, bitácora de auditoría y comparador de médicos."),
    ("•", "Jefatura y finanzas: indicadores agregados y comparador de médicos, sin acceso a datos clínicos."),
    ("•", "Todos los roles: inicio de sesión, cambio de contraseña y dashboard."),
    ("h", "Relación con el problema"),
    "La carga de un examen (CU06) incluye el análisis de la imagen (CU07) y el cálculo del triage (CU08), de modo que el caso "
    "llega priorizado a la cola (CU09). CU10 y CU13 aseguran que el criterio clínico prevalezca sobre el cálculo automático.",
])
nota(s, "(35 s) El diagrama tiene veinte casos de uso y cuatro actores con mínimo privilegio. La cadena principal responde al "
     "problema: cargar un examen desencadena el análisis y el triage, y el caso aparece ordenado en la cola del médico. El médico "
     "puede sobrescribir el nivel con un motivo y configurar los parámetros.")

s = nueva("Casos de uso", "Casos de uso y requerimientos")
tabla(s, X0, Y0, [8.3, 7.6, 5.2, 2.56], [
    ["Caso de uso", "Descripción", "Actor", "Requerimiento"],
    ["CU01 Iniciar sesión · CU17 Cambiar contraseña · CU20 Activar cuenta", "Acceso por rol y gestión de credenciales", "Todos", "RF01"],
    ["CU02 Gestionar usuarios y roles", "Alta, cambio de rol y desactivación", "Administrador", "RF01"],
    ["CU03 Consultar bitácora de auditoría", "Trazabilidad de las operaciones", "Administrador", "RNF05"],
    ["CU04 Registrar paciente y consentimiento", "Datos, antecedentes y consentimiento versionado", "Administrativo, médico", "RF02"],
    ["CU05 Caso clínico · CU06 Exámenes e imágenes", "Creación del caso y carga cifrada de imágenes", "Administrativo, médico", "RF03, RF04"],
    ["CU07 Analizar imagen", "Resultado del modelo, identificado como prototipo o simulado", "Sistema", "RF08"],
    ["CU08 Calcular triage · CU09 Consultar cola priorizada", "Nivel de prioridad y cola ordenada", "Sistema · administrativo, médico", "RF05"],
    ["CU10 Sobrescribir nivel · CU13 Configurar parámetros", "Ajuste con motivo y parámetros versionados", "Médico", "RF05"],
    ["CU11 Revisar caso · CU15 Validar informe de IA", "Revisión, resultado y validación por imagen", "Médico", "RF03, RF08"],
    ["CU12 Reporte PDF · CU16 Firmar reporte", "Reporte clínico con firma del médico", "Médico", "RF06"],
    ["CU14 Dashboard · CU19 Comparar médicos", "Indicadores de gestión y desempeño", "Todos · jefatura, administrativo, administrador", "RF07"],
    ["CU18 Solicitudes de titulares de datos", "Derechos de acceso, rectificación, supresión, oposición, portabilidad y bloqueo", "Administrativo, médico", "RF09"],
], size=17, alto=0.72, negrita_col0=True, alinear={3: PP_ALIGN.CENTER})
pie(s, "Fuente: Informe Final, Tablas 4 y 29. La trazabilidad hasta los casos de prueba está en la Tabla 50.")
nota(s, "(40 s) Cada caso de uso se vincula con un requerimiento funcional: el registro de pacientes con RF02, el triage con RF05, el "
     "reporte firmado con RF06, el análisis automatizado con RF08 y los derechos de los titulares con RF09. La matriz de "
     "trazabilidad del informe los vincula además con las historias de usuario y los casos de prueba.")

# ================================================================ 5. ARQUITECTURA E INFRAESTRUCTURA
s = nueva("Arquitectura", "Arquitectura de la solución")
figura(s, FIG + "cap10_arquitectura.png", X0, Y0, 16.3, 10.0,
       "Figura 13. Arquitectura de la solución (software y hardware)", "Fuente: Informe Final.")
texto(s, 18.4, Y0 + 0.6, 6.76, 9.4, [
    ("•", "Arquitectura por capas implementada como monolito modular."),
    ("•", "Solo la capa de lógica de negocio accede a los datos."),
    ("•", "El análisis automatizado es un servicio independiente detrás de una interfaz de proveedor; si no responde, se usa "
          "el proveedor simulado, identificado como tal."),
], size=22)
nota(s, "(40 s) La arquitectura es por capas y se implementó como un monolito modular. Solo la lógica de negocio accede a los "
     "datos. El análisis automatizado está detrás de una interfaz de proveedor, lo que permitió desarrollar con un proveedor "
     "simulado y conectar el modelo real sin cambiar la plataforma.")

s = nueva("Arquitectura", "Infraestructura desplegada en AWS")
figura(s, FIG + "cap10_infraestructura.png", X0, Y0, 16.3, 10.0,
       "Figura 12. Infraestructura cloud desplegada del entorno de demostración", "Fuente: Informe Final.")
texto(s, 18.4, Y0 + 0.6, 6.76, 9.4, [
    ("•", "Proyecto de AWS en la región us-east-2; sitio en demo.auroracare.cl (Route 53)."),
    ("•", "Servidor EC2 con los contenedores web y backend; base de datos en Amazon RDS, privada y cifrada; imágenes cifradas en Amazon S3."),
    ("•", "Respaldo diario de la base en S3, con restauración probada."),
    ("•", "Chequeo de disponibilidad cada minuto con alarma por correo."),
    ("•", "Modelo en un equipo con GPU, conectado por Tailscale."),
    ("•", "Costo de la demostración: cerca de USD 26 al mes, cubierto con créditos (Tabla 59)."),
], size=22)
nota(s, "(40 s) El entorno de demostración está en AWS, en la región us-east-2. Un servidor EC2 ejecuta los contenedores; Caddy "
     "termina el HTTPS. La base está en RDS, privada y cifrada, y las imágenes en S3, cifradas. Hay respaldo diario con "
     "restauración probada y un chequeo de disponibilidad cada minuto. El modelo corre en un equipo con GPU conectado por Tailscale.")

# ================================================================ 6. FACTIBILIDAD ECONÓMICA
s = nueva("Factibilidad", "Factibilidad económica")
texto(s, X0, Y0, 10.5, 0.6, [("h", "Costo del prototipo (8 meses)")], after=4)
tabla(s, X0, Y0 + 0.75, [7.1, 3.4], [
    ["Partida", "Monto (CLP)"],
    ["Recursos humanos, licencias y operación", "30.353.000"],
    ["Equipamiento", "4.866.710"],
    ["Infraestructura cloud", "2.440.000"],
    ["Contingencia (25%)", "9.414.928"],
    ["Total", "47.074.638"],
], size=19, alto=0.62, alinear={1: PP_ALIGN.RIGHT}, negrita_ultima=True)
texto(s, X0, Y0 + 5.2, 10.5, 0.6, [("h", "Indicadores de la fase comercial")], after=4)
tabla(s, X0, Y0 + 5.95, [7.1, 3.4], [
    ["Indicador", "Resultado"],
    ["VAN (tasa de descuento de 14%)", "$134.801.449"],
    ["TIR", "45,0%"],
    ["Período de recuperación", "2,84 años"],
], size=19, alto=0.62, alinear={1: PP_ALIGN.RIGHT})
cd = CategoryChartData()
cd.categories = ["Año 0", "Año 1", "Año 2", "Año 3", "Año 4", "Año 5"]
cd.add_series("Flujo neto (millones de pesos)", (-70.0, -36.0, 24.0, 97.8, 119.4, 156.3))
texto(s, 13.0, Y0, 12.16, 0.6, [("h", "Flujo neto de la fase comercial (millones de pesos)")], after=4)
ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(13.0), Inches(Y0 + 0.7), Inches(12.16), Inches(5.2), cd).chart
ch.has_legend = False; ch.has_title = False
from pptx.enum.chart import XL_TICK_LABEL_POSITION
ch.category_axis.tick_label_position = XL_TICK_LABEL_POSITION.LOW
pl = ch.plots[0]; pl.gap_width = 70; pl.has_data_labels = True
dl = pl.data_labels; dl.number_format = '0.0'; dl.number_format_is_linked = False; dl.position = XL_LABEL_POSITION.OUTSIDE_END
dl.font.size = Pt(16); dl.font.color.rgb = TXT
ser = pl.series[0]; ser.invert_if_negative = False
ser.format.fill.solid(); ser.format.fill.fore_color.rgb = RED
for idx in (0, 1):
    pt = ser.points[idx]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor(0x8C, 0x8C, 0x8C)
for idx, v in enumerate((-70.0, -36.0, 24.0, 97.8, 119.4, 156.3)):
    tf_ = ser.points[idx].data_label.text_frame
    tf_.text = ("−" if v < 0 else "") + ("%.1f" % abs(v)).replace(".", ",")
    for r_ in tf_.paragraphs[0].runs:
        r_.font.size = Pt(16); r_.font.color.rgb = TXT
    ser.points[idx].data_label.position = XL_LABEL_POSITION.OUTSIDE_END
ch.category_axis.tick_labels.font.size = Pt(16); ch.category_axis.tick_labels.font.color.rgb = TXT
ch.value_axis.tick_labels.font.size = Pt(14); ch.value_axis.tick_labels.font.color.rgb = TXT
ch.value_axis.has_major_gridlines = True
ch.value_axis.major_gridlines.format.line.color.rgb = RGBColor(0xD9, 0xD9, 0xD9)
texto(s, 13.0, Y0 + 6.05, 12.16, 3.6, [
    ("h", "Beneficio esperado"),
    "El precio se fundamenta en el valor de ordenar la carga de lectura: en el ensayo MASAI, la lectura apoyada por IA detectó "
    "6,1 cánceres por cada 1.000 mujeres, frente a 5,1 con la doble lectura habitual, y redujo en 44% las lecturas de los "
    "radiólogos (Lång et al., 2023). Aurora prioriza la cola y no reemplaza la lectura: su beneficio efectivo debe medirse en un piloto (K4).",
], size=18, after=4)
texto(s, X0, Y0 + 8.55, 10.5, 1.2, ["Supuestos (Tabla 61): horizonte de 5 años, inversión de $70.000.000, tasa de descuento de 14%, "
                                     "impuesto de 27% y valor de desecho de $8.000.000. El flujo acumulado es positivo desde el año 3."], size=17)
pie(s, "Fuente: Informe Final, capítulo XIV y Tablas 58, 61, 62 y 63.")
nota(s, "(45 s) El prototipo costó 47 millones en ocho meses, la mayor parte en recursos humanos. Para la fase comercial, con una "
     "inversión de 70 millones y una suscripción de 1,2 millones mensuales, el VAN es de 134,8 millones a una tasa de 14 por ciento, "
     "la TIR de 45 por ciento y la inversión se recupera en 2,84 años. El beneficio se apoya en la evidencia del ensayo MASAI, pero en "
     "Aurora debe medirse en un piloto.")

s = nueva("Factibilidad", "Demanda y sensibilidad")
tabla(s, X0, Y0, [1.6, 2.2, 4.4, 3.4], [
    ["Año", "Clientes", "Penetración del mercado disponible", "Ingresos (CLP)"],
    ["1", "5", "4,1%", "72.000.000"], ["2", "10", "8,3%", "144.000.000"], ["3", "18", "14,9%", "259.200.000"],
    ["4", "22", "18,2%", "316.800.000"], ["5", "26", "21,5%", "374.400.000"],
], size=19, alto=0.7, alinear={0: PP_ALIGN.CENTER, 1: PP_ALIGN.CENTER, 2: PP_ALIGN.CENTER, 3: PP_ALIGN.RIGHT})
texto(s, X0, Y0 + 4.6, 11.6, 4.0, [
    "Mercado disponible: 121 instituciones privadas de atención cerrada (Clínicas de Chile A.G., 2025).",
    "Segmentos: clínicas privadas medianas con imagenología propia, centros de diagnóstico mamario y centros oncológicos.",
], size=20)
tabla(s, 13.7, Y0, [6.0, 3.0, 2.46], [
    ["Escenario", "VAN (CLP)", "TIR"],
    ["Base", "134.801.449", "45,0%"],
    ["Precio +20%", "242.627.165", "66,7%"],
    ["Precio −20%", "26.375.349", "20,6%"],
    ["Costos operacionales +20%", "65.418.521", "28,6%"],
    ["Clientes −30%", "−24.256.743", "7,4%"],
], size=19, alto=0.7, alinear={1: PP_ALIGN.RIGHT, 2: PP_ALIGN.CENTER})
texto(s, 13.7, Y0 + 4.6, 11.46, 4.0, [
    "La variable crítica es la demanda: con 30% menos clientes el VAN es negativo. El VAN se mantiene positivo mientras se capte "
    "al menos el 75,2% de los clientes proyectados, condición que requiere validarse con un piloto.",
], size=20)
pie(s, "Fuente: Informe Final, Tablas 57 y 63.")
nota(s, "(40 s) La proyección parte con 5 clientes y llega a 26 en el año cinco, un 21,5 por ciento del mercado disponible. La "
     "sensibilidad muestra que la variable crítica es la demanda: con 30 por ciento menos clientes el VAN se vuelve negativo. Por eso "
     "el piloto es la condición principal de viabilidad.")

# ================================================================ CONCLUSIONES
s = nueva("Cierre", "Conclusiones")
texto(s, X0, Y0, W0, 9.6, [
    "El objetivo general se cumplió en cuanto a desarrollo y evaluación técnica: el prototipo está implementado, desplegado en un "
    "entorno de demostración y verificado con 340 pruebas automatizadas aprobadas. La evaluación clínica no forma parte de lo acreditado.",
    ("•", "El triage aplica reglas y un puntaje ponderado con parámetros versionados; el médico puede sobrescribirlo con motivo."),
    ("•", "El modelo alcanza un AUC de 0,838 en conjuntos públicos y no cuenta con validación clínica formal."),
    ("•", "La factibilidad económica es positiva en el escenario base, pero depende de una demanda aún no validada."),
    ("•", "El acuerdo de servicio y el piloto no se concretaron por la falta de un compromiso formal de una institución."),
    ("h", "Recomendaciones"),
    ("•", "Validar clínicamente el componente de análisis automatizado antes de usarlo con pacientes."),
    ("•", "Formalizar un piloto con una institución de salud, con su acuerdo de tratamiento de datos."),
], size=23, after=10)
nota(s, "(40 s) El objetivo general se cumplió en desarrollo y evaluación técnica, sin acreditar evaluación clínica. Las limitaciones "
     "principales son la falta de validación clínica del modelo y de un piloto con una institución. Recomendamos validar el modelo, "
     "repetir la prueba de carga con la versión desplegada y formalizar un piloto.")

# ================================================================ RESPALDO
sep = nueva("Respaldo", "Diapositivas de respaldo")
texto(sep, X0, 6.0, W0, 2.0, [
    "Material de apoyo para las preguntas de la comisión: levantamiento y análisis de requerimientos, objetivos, justificación "
    "de la metodología, KPI y SLA, y plan de implementación y puesta en marcha. Complementarias: plan de pruebas, rendimiento, "
    "componente de análisis automatizado, matriz de riesgos, carta Gantt y síntesis de factibilidad.",
], size=24)
nota(sep, "Separador: lo siguiente se muestra solo si la comisión pregunta.")

s = nueva("Respaldo", "Levantamiento de requerimientos")
texto(s, X0, Y0, 13.2, 9.4, [
    ("h", "Instrumentos utilizados"),
    ("•", "Revisión bibliográfica y de proyectos similares: plataformas de apoyo clínico y sistemas de triage digital."),
    ("•", "Reuniones del equipo de trabajo: alcance, necesidades funcionales, restricciones técnicas y prioridades."),
    ("•", "Consultas informales con perfiles clínicos y administrativos de referencia."),
    "Las consultas no fueron entrevistas estructuradas: sus resultados orientan, pero no constituyen una validación formal de los "
    "requerimientos. Con estos antecedentes se elaboraron las historias de usuario y los requerimientos funcionales y no funcionales.",
], size=21)
tabla(s, 15.4, Y0, [3.6, 2.0, 4.16], [
    ["Prioridad (MoSCoW)", "N.º", "Historias"],
    ["Must Have", "7", "HU01–HU05, HU09, HU11"],
    ["Should Have", "4", "HU06, HU08, HU10, HU12"],
    ["Could Have", "1", "HU07"],
], size=18, alto=0.8, alinear={1: PP_ALIGN.CENTER})
pie(s, "Fuente: Informe Final, capítulo III y Tabla 1.")
nota(s, "Se usaron tres instrumentos: revisión bibliográfica y de soluciones existentes, reuniones del equipo y consultas informales "
     "con perfiles clínicos, que no son una validación formal. Resultaron doce historias de usuario priorizadas con MoSCoW.")

s = nueva("Respaldo", "Requerimientos funcionales y no funcionales")
tabla(s, X0, Y0, [1.6, 12.4], [
    ["ID", "Requerimiento funcional"],
    ["RF01", "Autenticación con roles diferenciados y control de acceso según el rol"],
    ["RF02", "Registro y gestión de pacientes, antecedentes básicos y consentimiento"],
    ["RF03", "Creación y gestión de casos clínicos y registro de su resultado"],
    ["RF04", "Carga y consulta de exámenes e imágenes de un caso"],
    ["RF05", "Triage que prioriza según criterios clínicos predefinidos y configurables"],
    ["RF06", "Reportes clínicos en PDF con la conformidad del médico revisor"],
    ["RF07", "Dashboard con métricas de atención para los perfiles autorizados"],
    ["RF08", "Resultados del análisis automatizado, identificando los simulados, y evaluación médica"],
    ["RF09", "Gestión de las solicitudes de los titulares de datos, con estado y plazo"],
], size=16, alto=0.82, negrita_col0=True)
tabla(s, 16.2, Y0, [2.0, 2.6, 4.36], [
    ["ID", "Categoría", "Criterio"],
    ["RNF01", "Seguridad", "Confidencialidad de datos clínicos sensibles"],
    ["RNF02", "Escalabilidad", "Modular; nuevas funciones sin afectar lo existente"],
    ["RNF03", "Rendimiento", "p95 ≤ 3 s en registro y consulta"],
    ["RNF04", "Disponibilidad", "Infraestructura cloud con redundancia básica"],
    ["RNF05", "Trazabilidad", "Bitácora de acciones sobre casos y pacientes"],
], size=16, alto=1.0, negrita_col0=True)
pie(s, "Fuente: Informe Final, Tablas 4 y 5. La trazabilidad hasta los casos de prueba está en la Tabla 50.")
nota(s, "Nueve requerimientos funcionales y cinco no funcionales, con criterios de aceptación y trazabilidad hasta las pruebas.")

s = nueva("Respaldo", "Objetivo general y objetivos específicos")
texto(s, X0, Y0, W0, 2.2, [
    ("h", "Objetivo general"),
    "Desarrollar y evaluar un prototipo funcional de una plataforma web que centralice la gestión inicial de pacientes y casos "
    "asociados a sospecha de cáncer de mama, incorpore mecanismos de triage para apoyar la priorización y entregue reportes e "
    "indicadores de gestión, considerando controles de acceso y protección de la información, sin sustituir la evaluación del personal médico.",
], size=20, after=6)
tabla(s, X0, Y0 + 3.3, [1.1, 14.0, 8.56], [
    ["N.º", "Objetivo específico", "Resultado (cap. XVI)"],
    ["1", "Arquitectura de software por capas", "Implementada como monolito modular"],
    ["2", "Autenticación y autorización según roles", "Implementada y cubierta por pruebas"],
    ["3", "Pacientes, casos clínicos, exámenes e imágenes", "Implementado y verificado"],
    ["4", "Módulo de triage con revisión profesional", "Implementado; parámetros sin validación clínica"],
    ["5", "Reportes e indicadores", "Implementado; sin medición en operación real"],
    ["6", "Documentar y evaluar el análisis automatizado", "Documentado; sin validación clínica formal"],
    ["7", "Seguridad, trazabilidad y respaldo", "Implementado; falta copia fuera de AWS"],
], size=18, alto=0.68, alinear={0: PP_ALIGN.CENTER})
nota(s, "El objetivo general se cumplió en desarrollo y evaluación técnica. De los siete específicos, el del análisis automatizado se "
     "cumplió en su alcance: documentar y evaluar técnicamente, sin atribuir validación clínica.")

s = nueva("Respaldo", "Justificación de la metodología")
tabla(s, X0, Y0, [9.0, 2.2, 2.2, 2.2], [
    ["Criterio (peso)", "Scrumban", "Scrum", "Kanban"],
    ["Ajuste a hitos académicos fijos (30%)", "5", "4", "2"],
    ["Flexibilidad ante cambios (25%)", "5", "4", "5"],
    ["Documentación formal por entrega (20%)", "4", "3", "2"],
    ["Manejo de la incertidumbre de la IA y la infraestructura (25%)", "4", "4", "5"],
    ["Total ponderado", "4,55", "3,80", "3,50"],
], size=19, alto=0.8, alinear={1: PP_ALIGN.CENTER, 2: PP_ALIGN.CENTER, 3: PP_ALIGN.CENTER}, negrita_ultima=True)
texto(s, 17.6, Y0, 7.56, 9.0, [
    "Se adoptó Scrumban: planificación por hitos a nivel de proyecto, con línea base y control de cambios, y ejecución en sprints "
    "con un tablero Kanban y límites de trabajo en curso.",
    "El desarrollo se cerró dentro del plazo académico, con un desfase de 11 días en el Sprint 7.",
], size=20)
pie(s, "Fuente: Informe Final, Tablas 7 a 10 y capítulo XVI.")
nota(s, "Comparamos Scrumban, Scrum y Kanban con cuatro criterios ponderados; Scrumban obtuvo 4,55. Permite cumplir hitos fijos y "
     "absorber la incertidumbre del componente de IA.")

s = nueva("Respaldo", "Indicadores clave (KPI)")
tabla(s, X0, Y0, [1.3, 6.4, 5.6, 10.36], [
    ["ID", "Indicador", "Meta", "Estado de medición"],
    ["K1", "Tiempo de triage", "≤ 5 min", "Sin medición real (solo datos de demostración)"],
    ["K2", "Tiempo de respuesta (p95)", "≤ 3 s", "En AWS: 2.308 ms con 25 usuarios y 14.979 ms con 100"],
    ["K3", "Disponibilidad", "≥ 99% mensual", "Medición iniciada el 24-11-2026"],
    ["K4", "Reducción del tiempo de priorización", "≥ 50% a 6 meses", "Sin medición (requiere piloto)"],
    ["K5", "Desempeño del modelo de IA", "≥ 0,85 con ≥ 30 imágenes", "Calculado por versión con la validación médica"],
    ["K6", "Tasa de sobrescritura médica", "≤ 20% mensual", "Sin medición real"],
    ["K7", "Satisfacción usuaria", "≥ 85", "Sin medición (prueba beta no ejecutada)"],
    ["K8", "Cumplimiento normativo", "100% antes de un piloto", "Autoevaluación documentada"],
    ["K9", "Restablecimiento de incidentes críticos", "≤ 4 h", "Sin medición"],
    ["K10", "Cumplimiento del cronograma", "100%", "Ver capítulo XV"],
    ["K11", "Reportes con firma médica", "100%", "Cumplido por diseño; verificado en pruebas"],
], size=17, alto=0.72, negrita_col0=True)
pie(s, "Fuente: Informe Final, Tabla 38.")
nota(s, "Once indicadores SMART. Sin operación con una institución, ninguno tiene medición en condiciones reales; los valores del "
     "dashboard de la demostración se calculan sobre datos ficticios.")

s = nueva("Respaldo", "Niveles de servicio (SLA) propuestos")
tabla(s, X0, Y0, [6.2, 2.4, 4.5, 7.4, 3.16], [
    ["Servicio", "Criticidad", "Disponibilidad", "Desempeño", "RTO / RPO"],
    ["SLA-01 Gestión de casos clínicos", "Alta", "≥ 99% mensual", "p95 ≤ 3 s; 50 usuarios concurrentes", "4 h / 24 h"],
    ["SLA-02 Triage y cola priorizada", "Alta", "≥ 99% mensual", "Triage ≤ 5 min; notificación ≤ 1 min; cola ≤ 3 s", "4 h / 24 h"],
    ["SLA-03 Reportes y métricas", "Media", "≥ 99% mensual", "Reporte ≤ 10 s; dashboard ≤ 3 s", "24 h / 24 h"],
], size=19, alto=1.05, negrita_col0=True, alinear={1: PP_ALIGN.CENTER, 4: PP_ALIGN.CENTER})
texto(s, X0, Y0 + 4.8, W0, 3.0, [
    ("•", "Servicio 24 horas, 7 días; soporte de lunes a viernes, de 08:00 a 20:00 horas."),
    ("•", "Mantenimiento programado los domingos de 02:00 a 05:00 horas, con aviso de 72 horas."),
    ("•", "Propuesta para un eventual piloto: la institución usuaria se definirá mediante un acuerdo formal."),
], size=20)
pie(s, "Fuente: Informe Final, Tablas 40 y 41.")
nota(s, "Son metas de diseño para un piloto. No existe un acuerdo firmado con una institución.")

s = nueva("Respaldo", "Plan de implementación: disponibilidad")
tabla(s, X0, Y0, [4.4, 9.0, 10.26], [
    ["Elemento", "Medida planificada (Unidad 2)", "Estado en el entorno de demostración"],
    ["Aplicación", "Reinicio automático de contenedores", "Reinicio automático configurado en Docker Compose"],
    ["Base de datos", "RDS con respaldos automáticos; Multi-AZ en fase productiva", "RDS de instancia única; respaldo de 1 día y volcado diario a S3 (35 días)"],
    ["Imágenes", "S3 con versionado", "Bucket privado con versionado y cifrado"],
    ["Monitoreo", "Alarmas de CloudWatch", "Chequeo de /health cada minuto con alarmas por correo"],
    ["Capacidad", "Prueba con 100 usuarios concurrentes", "p95 de 14,98 s y 0 errores; la meta se cumple hasta 25 usuarios"],
    ["Análisis automatizado", "Contenedor de inferencia en la nube", "Equipo con GPU; ante indisponibilidad, proveedor simulado identificado"],
], size=18, alto=0.95, negrita_col0=True)
texto(s, X0, Y0 + 7.0, W0, 2.4, [
    "Meta: 99% de disponibilidad mensual, es decir, como máximo cerca de 7,3 horas sin servicio no programado al mes.",
    "Responsables: Juan Francisco Meneses, la infraestructura; Felipe Campos, la aplicación y el motor de triage; Francisca Neira, "
    "la comunicación con la institución usuaria.",
], size=20)
pie(s, "Fuente: Informe Final, capítulo XIII y Tabla 52.")
nota(s, "La meta es 99% mensual. Hay reinicio automático, respaldos diarios y un chequeo de disponibilidad cada minuto. Para un "
     "piloto faltan Multi-AZ, una copia fuera de AWS y un monitor externo.")

s = nueva("Respaldo", "Plan de implementación: continuidad")
tabla(s, X0, Y0, [6.2, 6.0, 1.6, 1.6, 8.26], [
    ["Servicio", "Impacto de la interrupción", "RTO", "RPO", "Contingencia manual"],
    ["Gestión de casos e imágenes", "Alto: no se registran casos nuevos", "4 h", "24 h", "Registro habitual y carga posterior"],
    ["Triage y cola priorizada", "Alto: sin priorización automática", "4 h", "24 h", "Cola por orden de llegada con priorización del médico"],
    ["Reportes y métricas", "Medio: se postergan informes", "24 h", "24 h", "Postergar la emisión; reporte manual si es urgente"],
    ["Bitácora de auditoría", "Alto: cumplimiento legal", "4 h", "24 h", "Suspender el acceso a datos clínicos"],
], size=17, alto=0.75, negrita_col0=True, alinear={2: PP_ALIGN.CENTER, 3: PP_ALIGN.CENTER})
tabla(s, X0, Y0 + 4.3, [6.2, 9.6, 7.86], [
    ["Escenario", "Respuesta", "Preparación actual"],
    ["Caída de la instancia", "Relanzar la instancia y los contenedores desde las imágenes publicadas", "Imágenes versionadas; procedimiento documentado"],
    ["Corrupción o borrado de datos", "Restaurar el último volcado o el respaldo de RDS", "Restauración probada el 24-11-2026 (unos 3 s)"],
    ["Compromiso de credenciales", "Rotar secretos, revisar la bitácora y notificar", "Script de rotación con pruebas"],
    ["Indisponibilidad de la región", "Levantar en otra región o proveedor desde una copia externa", "Sin copia fuera de la región"],
], size=17, alto=0.82, negrita_col0=True)
pie(s, "Fuente: Informe Final, Tablas 53 y 54.")
nota(s, "El análisis de impacto fija RTO de 4 horas y RPO de 24 horas para los servicios críticos. La restauración de un respaldo ya se "
     "probó. La principal brecha es que no hay una copia fuera de la región de AWS.")

s = nueva("Respaldo", "Plan de mantención")
tabla(s, X0, Y0, [4.8, 9.0, 5.6], [
    ["Elemento de configuración", "Control", "Responsable"],
    ["Código fuente", "GitHub; ramas de trabajo y etiquetas de versión", "F. Campos / J. F. Meneses"],
    ["Esquema de base de datos", "Migraciones Alembic versionadas y reversibles", "F. Campos"],
    ["Parámetros de triage", "Versión, autor y fecha de cada cambio", "Médico usuario / F. Campos"],
    ["Configuración y secretos", "Fuera del repositorio; Secrets Manager", "J. F. Meneses"],
    ["Imágenes de contenedor", "GitHub Container Registry, por commit o versión", "J. F. Meneses"],
    ["Modelo de IA", "Versión registrada en cada resultado", "J. F. Meneses"],
    ["Documentación", "Carpeta docs/ y entregas académicas", "F. Neira"],
], size=17, alto=0.72, negrita_col0=True)
tabla(s, X0, Y0 + 6.25, [3.8, 8.2, 3.6, 3.8], [
    ["Prioridad", "Definición", "Respuesta", "Restablecimiento"],
    ["P1 – Crítica", "Servicio caído o exposición de datos personales", "≤ 1 h", "≤ 4 h"],
    ["P2 – Alta", "Función clave degradada, con alternativa manual", "≤ 4 h hábiles", "≤ 1 día hábil"],
    ["P3 – Media", "Falla parcial con alternativa disponible", "≤ 1 día hábil", "≤ 5 días hábiles"],
    ["P4 – Baja", "Defecto menor o cosmético", "≤ 3 días hábiles", "Siguiente sprint"],
], size=17, alto=0.62, negrita_col0=True)
texto(s, 21.5, Y0, 3.66, 9.4, [
    ("h", "Cambios"),
    "Cada cambio se registra como solicitud, se evalúa su impacto, se aprueba y se implementa por pull request con revisión e "
    "integración continua.",
    ("h", "Versiones"),
    "Semantic Versioning 2.0.0.",
], size=17, after=6)
pie(s, "Fuente: Informe Final, capítulo XIII y Tablas 55 y 56.")
nota(s, "Siete elementos de configuración con su responsable, versiones semánticas, solicitudes de cambio con revisión y una matriz de "
     "incidentes de cuatro prioridades.")

s = nueva("Respaldo", "Plan de pruebas y resultados")
tabla(s, X0, Y0, [9.0, 9.2, 5.46], [
    ["Indicador", "Resultado al 25-11-2026", "Criterio de salida"],
    ["Pruebas automatizadas del backend", "340 de 340 aprobadas (100%)", "≥ 95% aprobadas"],
    ["Cobertura de código (app/)", "97%", "—"],
    ["Cobertura de la capa de servicios", "94,5%", "≥ 70%"],
    ["Análisis estático (ruff, ESLint, TypeScript)", "0 hallazgos", "0 errores"],
    ["Migraciones de base de datos", "Reversibles, probadas", "Todas reversibles"],
    ["Escaneo de seguridad OWASP ZAP (pasivo)", "0 altas; 1 media y 3 bajas", "Sin riesgo alto"],
    ["Carga PC-01 (100 usuarios)", "No cumple en AWS (p95 14.979 ms)", "p95 ≤ 3 s"],
    ["Pruebas alfa y beta", "Revisión con 2 médicos y 1 enfermera, sin encuesta", "Satisfacción ≥ 85"],
], size=19, alto=0.82, negrita_col0=True)
pie(s, "Fuente: Informe Final, Tablas 42 a 44. Solo datos ficticios en todos los ambientes.")
nota(s, "Las 340 pruebas automatizadas se aprobaron con 97% de cobertura. El escaneo pasivo no encontró riesgos altos. La prueba de "
     "carga con 100 usuarios no cumple la meta en el entorno de demostración.")

s = nueva("Respaldo", "Rendimiento bajo carga")
tabla(s, X0, Y0, [3.4, 2.6, 3.4, 3.0, 3.0], [
    ["Usuarios", "Errores", "Solicitudes/s", "p50 (ms)", "p95 (ms)"],
    ["10", "0", "20,7", "451", "923"], ["25", "0", "20,7", "1.123", "2.308"],
    ["50", "0", "19,4", "2.125", "6.132"], ["100", "0", "16,5", "4.455", "14.979"],
], size=19, alto=0.72, alinear={i: PP_ALIGN.CENTER for i in range(5)})
texto(s, X0, Y0 - 0.0 + 3.8, 15.4, 0.6, ["Entorno de demostración en AWS, versión 2.10.2 (Tabla 47)."], size=18)
tabla(s, X0, Y0 + 5.0, [2.6, 2.6, 3.4, 3.4, 3.4], [
    ["Versión", "Usuarios", "Solicitudes/s", "p50 (ms)", "p95 (ms)"],
    ["2.11.0", "50", "23,4", "1.075", "7.050"], ["2.12.0", "50", "94,6", "390", "1.142"], ["2.12.0", "100", "99,0", "695", "2.532"],
], size=19, alto=0.72, alinear={i: PP_ALIGN.CENTER for i in range(5)})
texto(s, X0, Y0 + 8.0, 15.4, 0.6, ["Entorno local, antes y después de la optimización de consultas (Tabla 48)."], size=18)
texto(s, 18.2, Y0, 6.96, 9.0, [
    "Con 100 usuarios, el entorno de demostración responde sin errores, pero con un percentil 95 de 15 s; la meta de 3 s se "
    "cumple hasta 25 usuarios.",
    "La versión 2.12.0 cuadruplicó la capacidad de un proceso en la medición local. Se desplegó el 02-12-2026 (2.12.1); falta repetir PC-01 en AWS.",
], size=20)
nota(s, "La prueba de carga detectó dos bloqueos, corregidos en las versiones 2.10.1 y 2.10.2. En AWS la meta se cumple hasta 25 "
     "usuarios. La 2.12.0 cuadruplicó la capacidad en local; falta medirla en AWS.")

s = nueva("Respaldo", "Componente de análisis automatizado")
figura(s, FIG + "it15_cnn.png", X0, Y0, 11.0, 10.0,
       "Figura 14. Componente de análisis automatizado de imágenes", "Fuente: Informe Final.")
tabla(s, 13.2, Y0, [6.4, 5.56], [
    ["Métrica (división por paciente)", "Valor"],
    ["AUC de la CNN", "0,838"],
    ["Sensibilidad (umbral 0,35)", "0,849"],
    ["Especificidad (umbral 0,35)", "0,641"],
    ["mAP50 de YOLO para masas", "0,538"],
], size=19, alto=0.72, alinear={1: PP_ALIGN.CENTER})
texto(s, 13.2, Y0 + 4.0, 11.96, 6.0, [
    ("h", "Limitaciones declaradas"),
    ("•", "Conjuntos públicos (CBIS-DDSM y CMMD) sin mamografías sanas."),
    ("•", "Sin validación externa ni clínica con población chilena."),
    ("•", "Umbral fijo en el código; su validación médica está pendiente."),
    ("•", "Las métricas corresponden a un prototipo y no son evidencia de desempeño clínico."),
], size=20)
nota(s, "El componente tiene dos etapas: una CNN ResNet18 que estima la probabilidad de malignidad y YOLO11s que localiza masas. "
     "Con división por paciente, el AUC es 0,838. No tiene validación clínica.")

s = nueva("Respaldo", "Matriz de riesgos")
tabla(s, X0, Y0, [1.4, 7.6, 2.2, 8.4, 4.06], [
    ["ID", "Riesgo", "Nivel", "Mitigación", "Estado al 23-11"],
    ["R4", "Desempeño del modelo inferior a lo requerido", "15 Alto", "Modelo reentrenado; validación médica por imagen; la IA solo prioriza", "En seguimiento"],
    ["R10", "Falsos negativos que retrasen un caso urgente", "15 Alto", "Umbral que privilegia sensibilidad; escalamiento por BI-RADS; revisión médica obligatoria", "En seguimiento"],
    ["R11", "Acceso no autorizado o filtración de datos", "15 Alto", "Control de acceso, cifrado, bitácora y rotación de credenciales", "En seguimiento"],
    ["R15", "Métricas optimistas por división de datos por imagen", "16 Alto", "Reentrenamiento con división por paciente", "Mitigado parcialmente"],
    ["R12", "Falta de compromiso formal de la institución", "12 Medio", "Hito de confirmación al 31-10 no cumplido", "Materializado"],
    ["R14", "Retraso en la firma del SLA", "9 Medio", "Piloto condicionado", "Materializado"],
    ["R18", "Dependencia de un equipo personal para la inferencia", "Por valorar", "Proveedor simulado identificado; respaldo en AWS por crear", "Abierto"],
], size=17, alto=0.95, negrita_col0=True, alinear={2: PP_ALIGN.CENTER})
pie(s, "Fuente: Informe Final, Tabla 69 (selección: riesgos de nivel alto, materializados y abiertos). Nivel = probabilidad × impacto.")
nota(s, "Los riesgos altos son los del modelo, los falsos negativos y la seguridad de los datos. Se materializaron la falta de compromiso "
     "formal de la institución y el retraso del SLA.")

s = nueva("Respaldo", "Carta Gantt: línea base y ejecución")
figura(s, FIG + "cap15_gantt_estado.png", X0, Y0, W0, 9.6,
       "Figura 15. Carta Gantt con línea base, ejecución, responsables e hitos (corte 23-11-2026)", "Fuente: Informe Final.")
nota(s, "El desarrollo se cerró dentro del plazo académico, con un desfase de 11 días en el Sprint 7. Los hitos que dependían de una "
     "institución de salud, el acuerdo de servicio y el piloto, no se concretaron.")

s = nueva("Respaldo", "Síntesis de factibilidad")
tabla(s, X0, Y0, [3.2, 11.0, 3.8, 5.66], [
    ["Dimensión", "Fundamento", "Resultado", "Condición"],
    ["Técnica", "Stack abierto y maduro; prototipo desplegado; 340 pruebas con 97% de cobertura", "Factible con condiciones", "Meta de rendimiento en AWS e inferencia fuera del equipo personal"],
    ["Operativa", "Flujo en navegador con los roles existentes; sin HIS, RIS ni PACS", "Factible con condiciones", "Doble registro; capacitación no ejecutada"],
    ["Económica", "VAN de $134.801.449, TIR de 45,0% y recuperación en 2,84 años", "Factible en el escenario base", "Captar al menos el 75,2% de los clientes proyectados"],
    ["Legal", "Consentimiento versionado, derechos de titulares, bitácora y cifrado", "Factible para la demostración", "Acuerdo de tratamiento de datos y calificación como dispositivo médico"],
    ["Ambiental", "Sin servidores propios; instancias de bajo tamaño", "Impacto bajo", "Huella no medida"],
], size=18, alto=1.35, negrita_col0=True)
pie(s, "Fuente: Informe Final, Tabla 64.")
nota(s, "Las cinco dimensiones son factibles para la demostración; para operar con pacientes faltan la validación de la demanda, el "
     "marco regulatorio y la validación clínica.")

# ================================================================ ORDEN: portada, principales, cierre, respaldo
ids = list(lst)
por = [e for e in ids if prs.part.related_part(e.get(qn("r:id"))) is PORTADA.part]
cie = [e for e in ids if prs.part.related_part(e.get(qn("r:id"))) is CIERRE.part]
resto = [e for e in ids if e not in por + cie]
idx_sep = next(i for i, e in enumerate(resto) if prs.part.related_part(e.get(qn("r:id"))) is sep.part)
for e in ids:
    lst.remove(e)
for e in por + resto[:idx_sep] + cie + resto[idx_sep:]:
    lst.append(e)
nota(CIERRE, "(5 s) Gracias. Quedamos atentos a sus preguntas.")

prs.save("Presentacion_Aurora_Informe_Final.pptx")
print("ok", len(prs.slides))
