# Amigo secreto · Navidad en familia

Página para que cada participante del amigo secreto elija tres regalos que le gustaría recibir.

- **Página:** `index.html`, un solo archivo, publicado con GitHub Pages.
- **Datos:** tabla `deseos` en un proyecto de Supabase (`amigo-secreto`). La página lee y guarda con la clave pública del proyecto; la tabla solo acepta los nombres de la lista, hasta tres regalos por persona, y no permite borrar.
- **Imágenes:** carpeta `img/`. Ilustraciones generadas con IA (árbol, pueblo nevado, personajes, trineo y la portada que aparece al compartir el enlace).
- **Reacciones:** tabla `reacciones` (una por pregunta, emoji y dispositivo). Los emojis animados de `img/emoji/` son [Noto Emoji](https://googlefonts.github.io/noto-emoji-animation/) de Google, con licencia [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), reducidos a 80 px.
- **Para cambiar los participantes:** edita la lista `P` en `index.html` y la restricción `deseos_id_ok` de la tabla.
