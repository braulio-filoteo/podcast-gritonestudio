# podcast.gritonestudio.com
Sitio estático de GRITones Podcast (146 episodios). Se genera con site_build.py; datos: título, fecha, duración y enlaces a Spotify, Apple Podcasts y YouTube. No incluye textos inventados.

## Episodios nuevos
- `episodes.json` es la fuente de datos; `site_build.py` genera todo el sitio a partir de él.
- `update_episodes.py` lee el feed de Libsyn y añade los episodios que no estén. Corre solo miércoles y jueves (GitHub Actions) y también a mano desde la pestaña Actions → «Actualizar episodios» → Run workflow.
- `hold.json` lista episodios que no se publican aunque estén en el feed (hoy: 142). Quita el número cuando esté aprobado.
- `PENDIENTES.md` se regenera en cada revisión y dice qué enlaces (Spotify, Apple, YouTube) faltan.
- Opcional: para que Spotify se complete solo, crear en GitHub los secretos SPOTIFY_CLIENT_ID y SPOTIFY_CLIENT_SECRET.

## Transcripciones
- Cada episodio puede tener `transcripciones/<número>.json`. Si existe, su página muestra la sección «Transcripción»; si no, la página no cambia.
- Fuente: la transcripción automática del video de YouTube del episodio (enlace `yt` en episodes.json), pedida con la herramienta de transcripción de vidIQ (5 créditos por video). No se resume ni se corrige: solo se quitan las marcas de sonido como [música].
- Para agregar una: guardar la respuesta de vidIQ en un archivo y correr `python agregar_transcripcion.py <número> <archivo>` (verifica que el video sea el del episodio), luego `python site_build.py`, revisar que solo cambie esa página, commit y push. Vercel publica solo.
- YouTube tarda en generar los subtítulos de un video nuevo: si aún no hay transcripción, se intenta en la siguiente revisión.
