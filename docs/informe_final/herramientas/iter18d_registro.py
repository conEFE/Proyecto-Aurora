# -*- coding: utf-8 -*-
"""Iteración 18d: registro de revisiones (sección 4.27). Uso: python3 iter18d_registro.py <dir_registro>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from registro_lib import *
p = os.path.join(sys.argv[1], "word", "document.xml")
x = open(p, encoding="utf-8").read()
x = add_version_rows(x, [["1.8-rc (18d)", "30-11-2026", "Informe maestro",
     "Tabla 29: actor de CU07 «Sistema», coherente con el diagrama de casos de uso. Tabla 26: estado del escaneo OWASP ZAP y de las pruebas de carga al día.",
     "Respaldo previo: Proyecto_Aurora_Informe_Final_Maestro_pre-it18d.docx."]])
x = append_section(x, "".join([H("4.27. Iteración 18d – Coherencia detectada al revisar la presentación"),
    P("Fecha: 30-11-2026. Al cotejar la presentación de defensa con el informe se detectaron dos inconsistencias internas. En la Tabla 29, CU07 tenía como actor el servicio de inferencia, mientras el diagrama y su texto indican que lo ejecuta la plataforma; se cambió a «Sistema». En la Tabla 26, las filas de pruebas de seguridad y de carga decían «resultados no revisados» y «ejecutado solo en entorno local», aunque el capítulo XII documenta el escaneo del 24-11-2026 y las pruebas en el entorno de demostración; se actualizaron.")]))
open(p, "w", encoding="utf-8").write(x)
print("ok")
