# T-002 · Etapa 1: base técnica (PWA, Netlify, Neon, login con perfil y PIN)

**Tipo:** desarrollo · **Estado:** en ejecución (paso 2/4)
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

## Pasos
- [x] 1 · Neon: proyecto `dbz-rpg` (calm-rice-63012394, aws-us-east-2), tablas `perfiles` y `progreso`, perfiles agustin y marcel — verificar: consulta de los perfiles
- [x] 2 · Netlify: sitio, variables secretas `DATABASE_URL` y `SESSION_SECRET`, función `salud` que lee la base — verificar: la función publicada responde con los 2 perfiles
- [ ] 3 · (con los niños) pantalla de inicio: elegir perfil, crear PIN, entrar — verificar: test de las funciones + prueba en móvil
- [ ] 4 · (con los niños) PWA instalable y sin conexión; instalar en Android — verificar: Lighthouse/Playwright + teléfono

## Avance
- 2026-12-03 · paso 1: proyecto Neon creado por API y esquema aplicado con `npm run db:schema` · verificado: la consulta devuelve agustin y marcel, nivel 1, sin PIN

- 2026-12-03 · paso 2: sitio `dbz-rpg-3d3659` (renombrado `dbz-rpg`), variables cargadas por API, página provisional + función `salud` publicadas; login de Netlify limitado a pruebas (D-002) · verificado: `/api/salud` → `{"ok":true,"perfiles":2}` y página en vista Pixel 7 muestra "Conexión lista ✅"

## Tiempo
- inicio 2026-12-03 14:58 UTC
- fin 2026-12-03 15:05 UTC (pausa: pasos 3–4 con los niños)
