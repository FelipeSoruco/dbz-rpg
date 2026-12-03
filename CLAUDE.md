# dbz-rpg · RPG Dragon Ball de Agustín y Marcel

Juego privado para la familia: un RPG por turnos que sigue la historia de Goku. El jugador siempre es Goku; los aliados se suman según avanza la historia (hasta 4 en batalla). Un solo jugador, un perfil por hijo (Agustín, Marcel) con su progreso por separado.
Referencia completa (roadmap, sagas, capítulos, sistema de juego, ideas de batalla): `docs/roadmap.md`.
**Plataforma:** teléfono Android **en horizontal** primero (PWA instalable, táctil, juega sin conexión). Debe verse bien también en PC.
**Vista:** batallas de lado, como en la serie (D-003) · entre capítulos, mapa ilustrado con puntos (D-003) · dentro de cada lugar, vista desde arriba en ángulo con joystick y el equipo en fila (D-004) · maquetas en `docs/maquetas/`
**Rama de memoria:** main
**Llaves de Claude:** Netlify y Neon ya están conectados en las sesiones de Claude Code web (el proxy pone las credenciales; Claude nunca ve el valor). Sin llaves en el repositorio.

## Quiénes y cómo trabajamos
- Felipe diseña y decide la arquitectura; no programa. Claude escribe, ejecuta, prueba y despliega. A Felipe solo se le pide lo que Claude no puede hacer: claves, cuentas o decisiones.
- Se programa con los niños al lado (8 y 10 años). Toda decisión creativa (colores, nombres, sonidos, cómo se ve un ataque) se presenta como 2 o 3 opciones simples para que elijan ellos.
- Etapas pequeñas: cada sesión termina con algo jugable en el teléfono.
- Método Faro: al empezar una conversación, `/faro`. Para una tarea: `/faro tarea T-NNN`. Para pausar: `/faro cerrar`.
- Ninguna tarea se programa sin decisiones respondidas y el "go" de Felipe. La memoria vive en `proyecto/` y se sube a `main` después de cada paso.
- Si hay una tarea "en ejecución" en el estado, ofrece retomarla antes que nada.

## Arquitectura (resumen)
- Vite + JavaScript sin framework. Pantallas con HTML/CSS/SVG (sin canvas). PWA con service worker.
- Contenido separado del motor: capítulos, enemigos, técnicas y diálogos en JSON (`content/`). Sumar una saga = sumar JSON, no tocar el motor.
- Progreso en Neon (Postgres) a través de Netlify Functions (`netlify/functions/`). Credenciales solo en variables de entorno de Netlify.
- Imágenes y sonidos: propios (dibujos de los niños, formas, emojis) y oficiales de la serie (R-009). Mientras no estén, placeholders.

## Dónde buscar
- Tareas abiertas: proyecto/TAREAS.md · Preguntas: proyecto/PREGUNTAS.md
- Decisiones: proyecto/DECISIONES.md (buscar, no leer entero)
- Detalle de una tarea: proyecto/tareas/ · Cerradas: proyecto/archivo/
- Código: `src/` (app), `netlify/functions/` (servidor: `salud`), `db/` (esquema), `content/` (JSON, pronto)
- Comandos: `npm install` · `npm run dev` · `npm run build` · `npm run deploy` (publica en producción) · `DATABASE_URL=… npm run db:schema`
- Servicios: sitio Netlify `dbz-rpg` (https://dbz-rpg.netlify.app) · Neon `dbz-rpg` (calm-rice-63012394, us-east-2). Conexión a la base: API de Neon `connection_uri`, nunca impresa.

## Estado actual
@proyecto/ESTADO.md

## Reglas
@proyecto/REGLAS.md
