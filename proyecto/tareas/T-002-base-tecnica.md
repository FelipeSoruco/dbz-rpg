# T-002 · Etapa 1: base técnica (PWA, Netlify, Neon, login con perfil y PIN)

**Tipo:** desarrollo · **Estado:** planificada
**Depende de:** — · **Dueño:** Claude
**Origen:** primera sesión, 2026-12-03 (roadmap, Etapa 1)

## Objetivo
Proyecto Vite + JS instalable como PWA, publicado en Netlify, con pantalla de inicio de dos perfiles (Agustín, Marcel) + PIN corto, y el progreso de cada uno guardado en Neon a través de Netlify Functions.

## Impacto
- Toca: todo el esqueleto (`index.html`, `src/`, `content/`, `netlify/functions/`, `db/schema.sql`, `netlify.toml`, `vite.config.js`).
- Servicios: sitio nuevo en Netlify y proyecto nuevo en Neon (cuenta de Felipe, plan gratis), creados por Claude por API.
- Variables de entorno: `DATABASE_URL`, `SESSION_SECRET` (las crea y carga Claude; nadie las ve).
- ⚠️ Choques: ninguno.

## Decisiones
- 1 · Publicación: A) desde la sesión con la CLI de Netlify B) enlazar GitHub para publicar con cada push ⭐ A → **elegida: A** (2026-12-03)
- 2 · PIN: A) cada niño crea su PIN la primera vez que entra B) Felipe da los PIN ⭐ A → **elegida: A** (2026-12-03)
- 3 · Sin conexión: A) se juega sin red y el progreso se sube al volver B) sin red solo abre, guardar exige red ⭐ A → **elegida: A** (2026-12-03)
- 4 · Teléfono(s) de prueba: iPhone / Android → **elegido: Android** (instalar desde Chrome)
