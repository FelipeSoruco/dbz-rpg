# Decisiones

(La más reciente arriba. Se agregan al cerrar cada tarea.)

## D-004 · 2026-12-03 · Movimiento dentro de los lugares del mapa
- **Decisión:** vista desde arriba en ángulo (tres cuartos: se ve el cuerpo entero y el frente de casas y árboles), movimiento libre con joystick en cualquier dirección (también diagonal), y el equipo camina en fila detrás de Goku.
- **Motivo:** elección de Felipe tras ver las maquetas; da sensación de explorar un mundo.
- **Descartado:** vista cenital pura (solo se ve la cabeza); de lado con profundidad (recomendada por Claude, menos exploración); tocar para caminar.
- **Implica:** cada personaje necesita imágenes caminando de frente, de espaldas y de lado (izquierda = derecha volteada); la batalla sigue de lado (D-003), con transición al tocar a un enemigo.
- **Origen:** Q-004 · maqueta `docs/maquetas/mapa-tres-cuartos.png`

## D-003 · 2026-12-03 · Perspectiva visual y orientación
- **Decisión:** teléfono en horizontal; batallas de lado (Goku a la izquierda, enemigos a la derecha, como en la serie); entre capítulos, mapa ilustrado con puntos que se tocan.
- **Motivo:** se parece al anime, sirve con imágenes oficiales tal cual y el horizontal luce la batalla de lado.
- **Descartado:** batalla de frente (no se ve a Goku pelear); diagonal tipo Pokémon (faltan imágenes de espaldas); vertical (Felipe prefiere horizontal); mapa del mundo explorable (mucho trabajo para empezar).
- **Origen:** conversación 2026-12-03 · maqueta `docs/maquetas/batalla-lateral.html`

## D-002 · 2026-12-03 · Configuración de Netlify en plan gratis
- **Decisión:** variables `DATABASE_URL` y `SESSION_SECRET` como variables normales (no "secretas"); login de Netlify solo en versiones de prueba (como los demás sitios de Felipe); publicar desde la sesión con `npm run deploy` (`--no-build`: se compila antes).
- **Motivo:** el plan gratis no permite elegir alcances, y una variable secreta los exige; el sitio heredó la protección "todo el sitio" de la cuenta, que impide entrar a los niños; la compilación de la CLI consulta un servicio de extensiones que el proxy de la sesión bloquea.
- **Descartado:** variables secretas (de pago); login de Netlify en producción (los niños no tienen cuenta).
- **Nota:** las variables solo las ven las funciones y quien entra al panel de Netlify; nunca llegan al teléfono (comprobado: `dist/` sin credenciales).
- **Origen:** T-002 paso 2

## D-001 · 2026-12-03 · Se permiten imágenes y sonidos oficiales de la serie
- **Decisión:** retirar R-003; usar material propio y oficial de Dragon Ball (R-009).
- **Motivo:** juego privado para la familia y algunos amigos, sin comercializar; Felipe asume el riesgo.
- **Descartado:** solo material propio — Felipe quiere los personajes reales, también para los niños.
- **Nota:** los archivos estáticos del sitio (imágenes, sonidos) los ve cualquiera que tenga el enlace; el PIN solo protege el progreso. Por eso el enlace no se publica.
- **Origen:** conversación de la primera sesión
