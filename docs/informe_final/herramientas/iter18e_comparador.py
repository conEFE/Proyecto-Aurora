# -*- coding: utf-8 -*-
"""Iteración 18e: el comparador de médicos (CU19) pasa a jefatura y finanzas y personal administrativo (versión 2.12.1).
Figura de casos de uso regenerada con casos_uso_drawio.py; Tabla 29 y párrafo del diagrama actualizados.
Uso: python3 iter18e_comparador.py <dir_desempaquetado_maestro> <png_casos_uso>"""
import os, re, shutil, sys
from xml.sax.saxutils import escape
from PIL import Image

root, png = sys.argv[1], sys.argv[2]
p = os.path.join(root, "word", "document.xml")
x = open(p, encoding="utf-8").read()


def rep(old, new):
    global x
    o = escape(old); assert x.count(o) == 1, (old[:70], x.count(o)); x = x.replace(o, escape(new))


# Figura
name = "cap10_casos_uso.png"
shutil.copy(png, os.path.join(root, "word", "media", name))
w, h = Image.open(png).size
i = x.find('name="%s"' % name); s = x.rfind("<w:drawing>", 0, i); e = x.find("</w:drawing>", i)
d = x[s:e]
cx, cy = map(int, re.search(r'<wp:extent cx="(\d+)" cy="(\d+)"/>', d).groups())
ncy = int(cx * h / w)
for tag in ("wp:extent", "a:ext"):
    d = d.replace('<%s cx="%d" cy="%d"/>' % (tag, cx, cy), '<%s cx="%d" cy="%d"/>' % (tag, cx, ncy))
x = x[:s] + d + x[e:]

# Tabla 29: actores de CU19
TR = re.compile(r'<w:tr\b(?:(?!<w:tr\b).)*?</w:tr>', re.S)
tx = lambda t: "".join(re.findall(r"<w:t[^>]*>([^<]*)</w:t>", t))
rows = [m for m in TR.finditer(x) if tx(m.group(0)).startswith("CU19") and escape("Jefatura y finanzas, administrador") in m.group(0)]
assert len(rows) == 1, len(rows)
r = rows[0]
x = x[:r.start()] + r.group(0).replace(escape("Jefatura y finanzas, administrador"), escape("Jefatura y finanzas, personal administrativo")) + x[r.end():]

# Párrafo del diagrama
rep("el administrador gestiona usuarios y auditoría; y la jefatura consulta indicadores agregados, sin acceso a pacientes ni a casos.",
    "el administrador gestiona usuarios y auditoría; y la jefatura consulta indicadores agregados, sin acceso a pacientes ni a casos. "
    "Desde la versión 2.12.1, el comparador de médicos (CU19) lo usan la jefatura y el personal administrativo, y no el administrador del sistema.")
open(p, "w", encoding="utf-8").write(x)
print("ok")
