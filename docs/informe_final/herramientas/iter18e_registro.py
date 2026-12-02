# -*- coding: utf-8 -*-
"""Iteración 18e: registro de revisiones (sección 4.28). Uso: python3 iter18e_registro.py <dir_registro>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from registro_lib import *
p = os.path.join(sys.argv[1], "word", "document.xml")
x = open(p, encoding="utf-8").read()
x = add_version_rows(x, [["1.8-rc (18e)", "02-12-2026", "Informe maestro",
     "Comparador de médicos (CU19) para jefatura y finanzas y personal administrativo (versión 2.12.1): diagrama de casos de uso, Tabla 29 y párrafo del capítulo X.",
     "Respaldo previo: Proyecto_Aurora_Informe_Final_Maestro_pre-it18e.docx. Script: herramientas/iter18e_comparador.py."]])
x = append_section(x, "".join([H("4.28. Iteración 18e – Comparador de médicos"),
    P("Fecha: 02-12-2026. A pedido del equipo, el comparador de médicos dejó de estar disponible para el administrador del sistema y quedó para jefatura y finanzas y para el personal administrativo (versión 2.12.1, con prueba de permisos actualizada; 340 pruebas en verde). Se actualizaron el diagrama de casos de uso, el actor de CU19 en la Tabla 29 y el párrafo que describe los roles.")]))
open(p, "w", encoding="utf-8").write(x)
print("ok")
