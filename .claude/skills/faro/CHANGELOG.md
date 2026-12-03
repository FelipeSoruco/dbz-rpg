# Faro · historial de cambios

## v1.7.1 · 2026-11-22
- Consejo: excluir `.claude` del revisor de estilo del proyecto (la copia de la skill no se corrige allí).

## v1.7.0 · 2026-11-21
- **Consejos para todo proyecto** (`references/consejos.md`, nuevo): antes de pedirle a Felipe un paso en una consola web, Claude busca si lo hace la API y ofrece primero darle una llave (formulario seguro, alcance mínimo, vencimiento, anotada como decisión); trucos y trampas de Netlify, Neon y GitHub, y de los traslados de cuentas (secretos que no viajan, límites de plan, escáner de secretos, autor de los commits). **Motivo:** en un traslado de cuentas, las consolas le quitaron horas a Felipe sin valor agregado (T-042 de Desires).
- **🔑 Llaves al comienzo:** `iniciar` (paso 8) y `preparar` ofrecen una vez dejar las llaves listas; el sí o el no queda en la línea `**Llaves de Claude:**` de CLAUDE.md.
- **Ofrecer lo aprendido:** al cerrar una tarea o la sesión, si algo sirve a otros proyectos, Faro ofrece agregarlo a los consejos (sube la versión menor, v1.7.x).
- **Tiempo por tarea** (`references/tiempo.md` y `scripts/tiempo.py`, nuevos): marcas `inicio`/`fin` en `## Tiempo` de la tarea al abrirla y cerrarla, más la hora de sus commits, descontando pausas de más de 30 min. El total va a la tarea, a la respuesta final (⏱️) y, si el proyecto lleva `proyecto/HORAS.md`, a una fila por tarea; el trabajo fuera de tareas, a una fila de sesión.
- `scripts/test_tiempo.py`: 14 pruebas de `tiempo.py` y de la forma de la skill (SKILL.md ≤ 20.000 bytes, referencias en la tabla, versión = CHANGELOG): `python3 .claude/skills/faro/scripts/test_tiempo.py`.
- Para seguir bajo el tope: el detalle de las pruebas de cierre (fase E, paso 2) pasa a `references/pruebas.md` §1, con la regla resumida en SKILL.md.

## v1.6.0 · 2026-11-19
- **SKILL.md más liviano: 27.563 → ~19.800 bytes (−28 %), sin perder reglas.** Lo que se usa en un solo momento pasa a `references/`: el detalle del plan (`plan.md`, nuevo), la fase F (`pruebas.md`, nuevo), `revisar-reglas` (`reglas.md`, nuevo), el procedimiento de `cadena` (ya estaba en `cadena.md`) y el formato de las tareas de gestión (`plantillas.md`). Lo repetido se escribe una vez. Lista de control frase por frase en la tarea T-051 de Photographer.
- **Tabla «Antes de… lee…»** al comienzo de SKILL.md, con las 8 referencias, y un aviso en cada parte movida («Antes de escribirlo, lee `references/plan.md`»).
- **Comprobación de versión entre copias** (`iniciar`, paso 4): si el repositorio tiene su copia de Faro y la de la cuenta es distinta, una línea 🔄 bajo la 📂 ofrece actualizar el repositorio (cuenta más nueva) o preparar el zip (repositorio más nuevo). Nada se copia sin go. Detalle en `references/preparar.md` §7. **Motivo:** cuando el repositorio tiene copia, Claude Code carga esa aunque la de la cuenta sea más nueva (en Photographer cargó la v1.2 con la v1.3.2 en la cuenta).
- **Puesta a punto con reporte de ganancia** (`references/preparar.md` §8): al instalar o actualizar Faro se miden SKILL.md, ESTADO, PREGUNTAS, CLAUDE.md y la salida de las pruebas, se proponen los recortes del proyecto (solo con go) y se muestra `archivo · antes · después · ganancia · cuándo se carga`.
- **Descripción de la skill más corta** (se carga en la lista de skills de toda conversación); la frase «Úsalo cuando…» no cambia.
- Prueba automática en Photographer: `tests/test_faro_skill.py` (referencias existen y están en la tabla, versión = CHANGELOG, SKILL.md ≤ 20.000 bytes).
- Para volver a la v1.5.0: rama `faro-v1.5.0` de Photographer (copiar `.claude/skills/faro/`).

## v1.5.0 · 2026-11-19
- **Pruebas en modo silencioso:** siempre solo el resumen y los fallos (p. ej. `-q`), y `-v` solo para depurar una prueba concreta. En Photographer, `-v` soltaba 113 KB (~28.000 tokens) cada vez que se corrían las pruebas; `-q`, 2,5 KB.
- **ESTADO.md se mide por tamaño (≤ ~2 KB, una idea por línea), no por líneas:** con 22 líneas pesaba 7 KB porque algunas eran párrafos. Lo hecho sale al cerrar la tarea siguiente; lo estable va al archivo de la tarea o a CLAUDE.md; antes de quitar algo se comprueba que esté escrito en otro lado.
- **PREGUNTAS.md solo guarda las abiertas:** al responder una, se mueve a `archivo/PREGUNTAS-respondidas.md` en el mismo commit.
- Felipe prefiere siempre conversación nueva + `/faro tarea T-NNN` antes que `/compact`: no se agrega la compactación preventiva.

## v1.4.0 · 2026-11-18
- **Cadena: el modelo más pequeño que basta.** La tabla propone por tarea el modelo y el esfuerzo más pequeños que la hacen completamente bien sin arriesgar el proyecto (niveles Alto, Medio, Bajo, Mecánica y Análisis en `references/cadena.md` §2), con el porqué en una línea. Antes, «el más capaz salvo mecánica», y casi todo salía con el modelo más grande · `high`. Se mantienen: nunca el más liviano para código que se publica; ante la duda, el nivel de arriba; `max` solo si Felipe lo pide.
- **Pruebas al cerrar cada tarea, en dos tareas:** una **automática** (de Claude), que se hace en el momento (tests de los criterios de aceptación y toda la batería corrida) y se cierra, y una **manual** (de Felipe), solo con lo que no se puede automatizar. Antes, una sola tarea mezclaba ambas y los tests automáticos quedaban «sugeridos». Plantillas nuevas en `references/plantillas.md`.
- **Vía rápida:** si cambia código, también lleva su test automático y la batería corrida antes del commit (sin tareas de prueba).
- Pedido de Felipe, 18-nov.

## v1.3.2 · 2026-11-14
- **Cadena sin esperas muertas:** cada hija, al terminar, manda su línea `CADENA:` a la directora con `send_message`, que la despierta al instante y lanza la siguiente. La mirada programada (`send_later`) queda solo como respaldo a 60 min (antes 30–45 min fijos). Si el aviso no llega en un entorno, la cadena sigue con respaldos a 30 min.
- **Motivo:** la directora solo recibe aviso cuando una hija falla, no cuando termina bien; con la mirada cada 40 min, hijas de 10 minutos dejaban la cadena parada y una cadena de 2–3 horas se estimaba en 8–10 (pregunta de Felipe, 14-nov).

## v1.3.1 · 2026-11-14
- `iniciar` muestra una cadena en curso (línea `**Cadena:**` de ESTADO) y ofrece `cadena estado` o `cadena retomar`.
- `references/tokens.md`: en una cadena manda el criterio de modelos de `references/cadena.md` §2 (antes la regla 7 sugería ejecutar siempre con un modelo intermedio).
- Plantilla de CLAUDE.md: menciona `/faro cadena`.

## v1.3 · 2026-11-14
- **Subcomando nuevo `cadena`** (`cadena [T-… | estado | parar | retomar]`): una conversación directora abre una conversación nueva por cada tarea, en orden; cada una corre sola con el go ya dado, termina con `/faro cerrar` y la directora lanza la siguiente. Felipe elige las tareas (listas para ejecutar, para analizar —solo fases A y B— y no aptas), aprueba modelo, esfuerzo y revisión independiente por tarea, y da un go explícito a esa tabla, que cubre solo esas tareas.
- La directora comprueba el entorno antes de lanzar, espera con `send_later` (sin consultar seguido), verifica cada resultado en git, continúa una tarea a medias (máximo 3 conversaciones), reintenta o salta las bloqueadas, y al final junta en ESTADO una sola lista de lo que Felipe debe hacer a mano. Modo manual sin herramientas de conversaciones.
- Detalle y mensajes de las hijas en `references/cadena.md` (se lee solo al usar `cadena`); plantilla de `proyecto/CADENA.md` en `references/plantillas.md`; límites nuevos en §7.
- **Motivo:** la cadena hecha a mano el 13-nov (7 tareas) funcionó, pero una conversación corrió en el entorno equivocado y perdió un paso, faltaba poder partir una tarea larga en dos conversaciones, y lo que Felipe debía hacer a mano quedó repartido.

## v1.2 · 2026-11-09
- **Tipo de tarea nuevo `gestión`:** lo que hace una persona fuera del código (trámite, cuenta, consola web, clave, revisión, consulta a un tercero). No sigue el ciclo de §4: solo objetivo y pasos exactos para quien la hace; se cierra cuando Felipe dice que está hecha. Nació al migrar Desires (20 pendientes de este tipo).
- `preparar` convierte esos pendientes en tareas `gestión`; plantillas al día.

## v1.1 · 2026-11-09
- **Rama de memoria configurable por proyecto**: línea `**Rama de memoria:** <rama>` en CLAUDE.md (por defecto `main`). Para proyectos donde publicar `main` cuesta dinero o `main` solo recibe código probado (caso Desires: rama `prueba`).
- `iniciar` lee la rama de memoria (si falta en CLAUDE.md, la busca en las ramas remotas), se cambia a ella y relee ESTADO.md y REGLAS.md; avisa si `main` tiene commits que la rama de memoria no tiene.
- Si la rama de memoria no es `main`, Faro nunca sube a `main`: la fusión es con pull request y go de Felipe.
- `preparar` pregunta la rama de memoria una sola vez, con recomendación.
- `references/git.md`: todo usa la rama de memoria; secciones nuevas "Rama de memoria", "Fusionar a main" y "Despliegues de pago" (cómo evitar publicar cuando solo cambia la memoria, p. ej. `ignore` en netlify.toml).

## v1.0 · 2026-11-09
- Primera versión, sucesora de `metodo-feli`.
