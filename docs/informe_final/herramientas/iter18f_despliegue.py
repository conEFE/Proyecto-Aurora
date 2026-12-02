# -*- coding: utf-8 -*-
"""Iteración 18f: versión 2.12.1 desplegada el 02-12-2026; se actualizan las frases que la daban por no desplegada.
Uso: python3 iter18f_despliegue.py <dir_desempaquetado_maestro>"""
import os, sys
from xml.sax.saxutils import escape
p = os.path.join(sys.argv[1], "word", "document.xml")
x = open(p, encoding="utf-8").read()


def rep(old, new):
    global x
    o = escape(old); assert x.count(o) == 1, (old[:70], x.count(o)); x = x.replace(o, escape(new))


rep("y la versión 2.12.0 aún no se despliega ni se mide allí.",
    "y allí la optimización (desplegada el 02-12-2026 con la versión 2.12.1) aún no se mide.")
rep("Desplegar la versión 2.12.0, cuya optimización de consultas cuadruplicó la capacidad de un proceso en una medición local, y repetir PC-01 en el entorno de demostración;",
    "Repetir PC-01 en el entorno de demostración con la versión desplegada (2.12.1), cuya optimización de consultas cuadruplicó la capacidad de un proceso en una medición local;")
open(p, "w", encoding="utf-8").write(x)
print("ok")
