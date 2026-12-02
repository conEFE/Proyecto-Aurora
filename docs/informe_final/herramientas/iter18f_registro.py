# -*- coding: utf-8 -*-
"""Iteración 18f: registro de revisiones (sección 4.29). Uso: python3 iter18f_registro.py <dir_registro>"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from registro_lib import *
p = os.path.join(sys.argv[1], "word", "document.xml")
x = open(p, encoding="utf-8").read()
x = add_version_rows(x, [["1.8-rc (18f)", "02-12-2026", "Informe maestro",
     "Versión 2.12.1 desplegada en el entorno de demostración el 02-12-2026: XIII (versión publicada), XIV (factibilidad técnica), 12.1.5 y recomendación de repetir PC-01.",
     "Respaldos previos: …_pre-pendientes_20261202-233824.docx y …_pre-it18f.docx. Scripts: completar_pendientes.sh e iter18f_despliegue.py."]])
x = append_section(x, "".join([H("4.29. Iteración 18f – Despliegue de la versión 2.12.1"),
    P("Fecha: 02-12-2026. Se desplegó la versión 2.12.1 (imágenes sha-b705aa5…), que incluye la optimización de consultas y el servicio de inferencia de respaldo de la 2.12.0 y el cambio de permisos del comparador de médicos, con respaldo previo de la base (backups/aurora-20261202T233703Z.sql.gz). Sin migraciones. Verificado: sitio y /api/health en 200 y el comparador exige autenticación. Se registró la fecha con completar_pendientes.sh y se actualizaron las frases que daban la versión por no desplegada. PC-01 con esta versión en el entorno de demostración sigue pendiente.")]))
open(p, "w", encoding="utf-8").write(x)
print("ok")
