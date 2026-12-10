# Boletín Aurora Care

Hay diez versiones del boletín n.º 1, con el mismo contenido:

- `boletin-01.html` (**A**): sobria e institucional, todo blanco.
- `boletin-01b.html` (**B**): más moderna, con franjas rosado pálido de la marca, la captura montada sobre la franja, pasos numerados y un cierre destacado con botón magenta. En celular muestra un recorte legible de los casos ALTA. Usa además `img/hero-cola.png` e `img/hero-cola-movil.png`.
- `boletin-01c.html` (**C**): editorial clínica, como el resumen de una revista médica: índice, un caso ALTA paso a paso, cita y sección de IA. Usa `img/lamina.png` e `img/ia.png`.
- `boletin-01d.html` (**D**): tarjetas redondeadas sobre fondo rosado, al estilo de las apps de salud digital.
- `boletin-01e.html` (**E**): carta breve firmada por el equipo, con las novedades de las versiones 2.11 y 2.12 y lo que viene.
- `boletin-01f.html` (**F**): lectura larga, un solo artículo con letra grande y una cita destacada. Usa `img/prioridad-recorte.png`.
- `boletin-01g.html` (**G**): «El Resumen Aurora», por secciones fijas (La idea, Cómo funciona, La cifra, Lo que viene). Usa `img/ia-recorte.png`.
- `boletin-01h.html` (**H**): cinco preguntas y respuestas para una dirección de salud. Usa `img/prioridad-recorte.png`.
- `boletin-01i.html` (**I**): basada en los ejemplos elegidos de reallygoodemails.com (Action Rocket, Stella MH y Function): tiempo de lectura, tarjeta de evento, línea de tiempo y tarjetas con botón. Usa `img/onda-inv.png`, `img/linea.png`, `img/linea-inicio.png`, `img/punto.png` y `img/punto-fin.png`.
- `boletin-01j.html` (**J**): igual que I, pero con un solo enlace «Verlo en la demo» bajo las dos tarjetas, en vez de un botón en cada una.

Todas están en **modo claro solamente**: aunque el cliente de correo esté en modo oscuro, se ve blanco y rosado.

- Mide 600 px de ancho, está armado con tablas y estilos en línea y se apila en celulares.
- El botón tiene una versión para Outlook (VML).
- Usa la fuente Atkinson Hyperlegible Next donde se pueda cargar; si no, usa Arial.
- Las imágenes están en `img/` en formato PNG (Outlook no muestra WebP). Las capturas usan datos ficticios.

## Cómo enviarlo (Brevo o Mailchimp)

1. Crea una campaña, elige «Pegar código HTML» y pega el contenido de la versión elegida (`boletin-01.html` a `boletin-01j.html`).
2. Sube las imágenes de `img/` que use la versión elegida a la biblioteca de imágenes de la herramienta.
   Luego reemplaza cada ruta `img/...` del HTML por las URL que te entregue.
   Un correo no puede cargar rutas relativas.
3. Revisa el enlace de baja. `*|UNSUB|*` es la etiqueta de Mailchimp; en Brevo se usa `{{ unsubscribe }}`.
4. Datos de la campaña:
   - **Asunto:** Aurora Care: que los casos sospechosos de mayor riesgo se revisen primero
   - **Remitente:** una dirección del dominio `auroracare.cl` (verifica el dominio con SPF y DKIM en Route 53 para no caer en spam).
5. Antes del envío real, mándate una prueba a Gmail y a Outlook.

## Antes de cambiar el texto

- Las cifras (versión 2.12, 206 pruebas, 96 % de cobertura, AUC 0,843) salen de `docs/resultados_tests.md` y del informe. Actualízalas si cambian.
- Mantén la advertencia de que el modelo es un prototipo y la frase «La plataforma apoya, no reemplaza, el criterio médico».
- No agregues testimonios ni resultados clínicos que no existan.
