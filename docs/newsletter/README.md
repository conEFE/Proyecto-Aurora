# Boletín Aurora Care

`boletin-01.html` es el boletín n.º 1, listo para enviar por correo. Está en **modo claro solamente**: aunque el cliente de correo esté en modo oscuro, se ve blanco y rosado.

- Mide 600 px de ancho, está armado con tablas y estilos en línea y se apila en celulares.
- El botón tiene una versión para Outlook (VML).
- Usa la fuente Atkinson Hyperlegible Next donde se pueda cargar; si no, usa Arial.
- Las imágenes están en `img/` en formato PNG (Outlook no muestra WebP). Las capturas usan datos ficticios.

## Cómo enviarlo (Brevo o Mailchimp)

1. Crea una campaña, elige «Pegar código HTML» y pega el contenido de `boletin-01.html`.
2. Sube las tres imágenes de `img/` a la biblioteca de imágenes de la herramienta.
   Luego reemplaza `img/logo.png`, `img/cola.png` e `img/prioridad.png` por las URL que te entregue.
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
