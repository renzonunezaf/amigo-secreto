# Amigo secreto · Navidad en familia

Página para que cada participante del amigo secreto elija tres regalos que le gustaría recibir.

- **Página:** `index.html`, un solo archivo, publicado con GitHub Pages.
- **Datos:** tabla `deseos` en un proyecto de Supabase (`amigo-secreto`). La página lee y guarda con la clave pública del proyecto; la tabla solo acepta los nombres de la lista, hasta tres regalos por persona, y no permite borrar.
- **Imágenes:** carpeta `img/`. Ilustraciones generadas con IA (árbol, pueblo nevado, personajes, trineo y la portada que aparece al compartir el enlace).
- **Para cambiar los participantes:** edita la lista `P` en `index.html` y la restricción `deseos_id_ok` de la tabla.
