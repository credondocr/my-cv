# redondolab.dev

Sitio personal estático (inglés en `/`, español en `/es/`). Sin dependencias.

- Contenido: `build.py`. Estilos: `public/style.css`.
- Generar y validar: `python3 build.py`
- Ver en local: `python3 -m http.server -d public 3302`
- Desplegar: copiar `public/` y `docker-compose.yml` al servidor y `docker compose up -d` (nginx detrás de Traefik, red `proxy`).

La versión anterior en React está en el historial de `master`.
