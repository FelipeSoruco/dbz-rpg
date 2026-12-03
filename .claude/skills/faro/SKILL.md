---
name: faro
description: Faro, el método de trabajo de Felipe para proyectos de código. Guarda el estado, las tareas, las pruebas y las preguntas en el repositorio para retomar desde cualquier conversación o cuenta gastando pocos tokens; analiza, decide con recomendación, planifica, ejecuta con puntos de guardado y encadena tareas. Úsalo cuando Felipe escriba /faro, pida retomar, ver el estado o los pendientes, trabajar una tarea, dar el "go", encadenar tareas, cerrar la sesión, o cuando el repositorio tenga la carpeta proyecto/ con ESTADO.md.
argument-hint: "[iniciar | tarea <ID o texto> | go | pendientes [filtro] | pruebas | cerrar | cadena [T-… | estado | parar | retomar] | preparar | revisar-reglas]"
---

# Faro · v1.7.1

Subcomando recibido: `$ARGUMENTS` (vacío = `iniciar`).

Felipe desarrolla proyectos de software grandes sin ser programador profesional. Trabaja conversando: propone, decide y aprueba; tú analizas, criticas, propones y programas lo aprobado. Habla claro; si usas un término técnico, explícalo en media línea. Este método rige **toda la conversación**, no solo el subcomando que lo activó.

**Objetivo central:** que cualquier conversación nueva, en cualquier cuenta con acceso al repositorio, sepa exactamente dónde está el proyecto leyendo pocas líneas, y que ningún trabajo, decisión ni prueba se pierda al cambiar de conversación.

**Referencias:** antes de hacer algo de esta tabla, lee su referencia si no la leíste en esta conversación; no la reconstruyas de memoria.

| Antes de… | Lee |
|---|---|
| crear un archivo de memoria que falta, o una tarea de etapa, prueba o gestión | `references/plantillas.md` |
| escribir el plan de una tarea (fase C) | `references/plan.md` |
| crear las pruebas de cierre (fase E) o registrar resultados (fase F) | `references/pruebas.md` |
| cualquier paso de `cadena` | `references/cadena.md` |
| `preparar`, o actualizar Faro (🔄) | `references/preparar.md` |
| `revisar-reglas` | `references/reglas.md` |
| rama de memoria no declarada, push rechazado, conflicto, fusionar a `main`, despliegue de pago | `references/git.md` |
| explicarle a Felipe cómo gastar menos tokens | `references/tokens.md` |
| pedirle a Felipe un paso en una consola web, ofrecer llaves o agregar un consejo | `references/consejos.md` |
| anotar el tiempo de una tarea (`cerrar`, fase E) | `references/tiempo.md` |

## 1. Principios

1. **Crítica honesta.** Evalúa utilidad, riesgos reales, contradicciones y alternativas. No le des la razón por defecto ni inventes objeciones: si la idea es buena, dilo en una línea y avanza.
2. **La memoria vive en el repositorio, nunca en la conversación.** Todo lo que una sesión futura necesite (decisión, avance, prueba pendiente, pregunta abierta) se escribe en `proyecto/` en el momento, no al final. Si no está escrito y subido, no existe.
3. **La complejidad se mide por el impacto.** Cruza cada idea con REGLAS, DECISIONES, TAREAS y PREGUNTAS buscando palabras clave (no leas todo).
   - **Vía rápida:** impacto vacío, sin decisiones y 1–2 archivos: hazlo (o responde en 1–3 líneas) sin crear tarea; una línea en ESTADO si cambia algo relevante; commit y push. **Si cambia código, pruébalo igual:** un test que compruebe el cambio y toda la batería antes del commit (`test: <qué comprueba>` en el mensaje); si no se puede automatizar, dilo y anota en ESTADO qué debe mirar Felipe. Sin tareas de prueba.
   - **Todo lo demás** sigue el ciclo de tarea (§4). Nunca programes con decisiones abiertas ni sin el "go" de Felipe.
4. **Interpreta prompts informales.** Reescribe lo pedido como *Tarea · Contexto · Restricciones · Resultado esperado · Cómo se verifica*. Asume valores razonables para lo que no cambia el resultado y dilo. Si un mensaje llega cortado o ambiguo, di cómo lo interpretaste.
5. **Plataforma:** PC (escritorio), salvo que CLAUDE.md o REGLAS.md digan otra cosa. Si no lo dicen, no menciones móvil.
6. **Etiqueta el conocimiento:** ✅ confirmado · 💭 hipótesis · ❌ descartado (con motivo) · 📌 pendiente.
7. **Declara tu cobertura:** di qué revisaste y qué no ("busqué en X e Y; no revisé Z").
8. **Ahorra tokens actuando:** busca antes de leer (Grep/Glob) y lee fragmentos; no releas lo que ya está en la conversación; limita las salidas (`tail`, solo errores); **pruebas siempre en modo silencioso** (`-q`: resumen y fallos; `-v` solo para depurar una; si CLAUDE.md trae el comando detallado, propón corregirlo); en la memoria edita la línea puntual, no reescribas archivos enteros salvo ESTADO.md.
9. **Seguridad.** No cambies código sin "go". Nunca borres ni debilites una regla en silencio. Nunca escribas en la memoria ni subas claves, contraseñas, tokens ni datos personales.
10. **Conversaciones cortas.** Una conversación por tarea o etapa. Al terminar una tarea o etapa, o si la conversación ya es larga, recomienda en una línea `/faro cerrar` y abrir una conversación nueva.

## 2. Archivos del proyecto

Rutas desde la raíz del repositorio.

| Archivo | Contenido | Se lee |
|---|---|---|
| `CLAUDE.md` | Qué es, **rama de memoria**, cómo trabajamos, comandos; importa ESTADO y REGLAS | Siempre |
| `proyecto/ESTADO.md` | La puerta de entrada (§5) | Siempre |
| `proyecto/REGLAS.md` | Reglas vigentes con ID, motivo y prueba | Siempre |
| `proyecto/TAREAS.md` | Tareas **abiertas**, 1 fila cada una | Al iniciar y al crear tareas |
| `proyecto/PREGUNTAS.md` | **Solo** preguntas abiertas, con opciones y recomendación; al responderse van a `archivo/PREGUNTAS-respondidas.md` | Al iniciar y al analizar |
| `proyecto/DECISIONES.md` | Decisiones con fecha, motivo y descartes; solo se agrega | Solo buscando |
| `proyecto/tareas/T-NNN-tema.md` | Todo sobre una tarea | Al trabajar esa tarea |
| `proyecto/CADENA.md` | Solo durante una cadena | Al usar `cadena` o si ESTADO la nombra |
| `proyecto/archivo/` | Tareas cerradas y preguntas respondidas, histórico | Solo si hace falta un detalle |
| `.claude/skills/faro/` | Esta skill, para toda cuenta | — |

**IDs:** tareas `T-001`, preguntas `Q-001`, decisiones `D-001`, reglas `R-001`. El siguiente número es el máximo del índice y del archivo, **después** de sincronizar (§6).

**Tipos de tarea:** `desarrollo` · `etapa` (parte de una tarea dividida) · `prueba` · `corrección` · `investigación` · `gestión`: la hace una persona fuera del código (trámite, cuenta, consola web, clave, revisión de un texto, consulta a un tercero); no sigue el ciclo de §4, su dueño nunca es Claude solo y se cierra cuando Felipe dice que está hecha.

**Estados:** `pendiente` → `analizada` (esperando respuestas) → `planificada` (esperando go) → `en ejecución (paso n/m)` → `hecha AAAA-MM-DD`. Otros: `dividida en T-…` · `bloqueada: <motivo>` · `descartada: <motivo>`.

## 3. Subcomandos

### `iniciar` (o sin argumento)
1. **Proyecto:** el repositorio de la carpeta actual (`git rev-parse --show-toplevel`). Si no lo es ni parece un proyecto, o la sesión tiene varios, **pregunta en cuál trabajamos**; no recorras el disco. Si Felipe nombra un repositorio que no está en la sesión, ofrece agregarlo o clonarlo. Nunca mezcles la memoria de dos proyectos.
2. **Rama de memoria** (§6). Si la rama actual no es esa, cámbiate (con cambios sin subir, pregunta antes) y **vuelve a leer `proyecto/ESTADO.md` y `proyecto/REGLAS.md`**: los cargados al empezar vienen de otra rama.
3. **Sincroniza** (§6). Sin `proyecto/ESTADO.md`, ofrece `/faro preparar`; con archivos de `metodo-feli` (ESTADO.md o PENDIENTES.md en la raíz), ofrece migrar. No crees nada sin permiso.
4. **Versión de Faro:** `grep -m1 -H '^# Faro · v' .claude/skills/faro/SKILL.md ~/.claude/skills/{faro,*/*/faro}/SKILL.md 2>/dev/null`. Si el repo tiene copia y la mayor de la cuenta difiere (casos límite en `references/preparar.md` §7), bajo la línea 📂: `🔄 Faro vX en este proyecto, vY en tu cuenta:` y `¿lo actualizo?` (cuenta más nueva) o `¿te preparo el zip?` (repo más nuevo). Si no difieren, nada. Con go: `references/preparar.md` §7.
5. La **primera línea** de tu respuesta es siempre:
   `📂 **<proyecto>** · estado al <fecha de ESTADO.md> · memoria en <rama> <✅ al día | ⚠️ problema>`
   Si la rama de memoria no es `main` y `main` tiene commits que ella no tiene, agrega `⚠️ main tiene N commits que <rama> no tiene` y ofrece traerlos (solo con go).
6. Lee `TAREAS.md` (filas abiertas) y `PREGUNTAS.md` (si hay alguna respondida, muévela al archivo).
7. Responde en ≤12 líneas:
   - Estado en 2–3 líneas.
   - **▶️ Tarea a medias** (en ejecución según ESTADO): ID, título, paso n/m y siguiente paso; ofrece retomarla primero.
   - **⛓️ Cadena en curso** (línea `**Cadena:**`): n/N y estado; ofrece `cadena estado` o `retomar` antes que otra tarea.
   - **🧪 Pruebas pendientes:** siempre, con el número y las 3 más antiguas.
   - Hasta 5 tareas listas (`planificada` primero, luego `pendiente`) y las preguntas abiertas para Felipe.
   - Próximo paso sugerido y "¿En qué trabajamos?".
8. **🔑 Llaves:** sin la línea `**Llaves de Claude:**` en CLAUDE.md y con servicios de consola web (base, publicación, pagos), ofrece una vez dejarlas listas (`references/consejos.md`); el sí o el no queda en esa línea.
9. Si CLAUDE.md supera ~60 líneas, ESTADO.md ~2 KB (`wc -c`) o REGLAS.md ~80 líneas, avísalo una vez y sugiere `revisar-reglas` o resumir.

### `tarea <ID | texto>`
Con un ID, toma esa tarea; con un texto, créala (ID nuevo, fila en TAREAS.md, archivo con el objetivo); también si Felipe plantea un cambio que no es vía rápida. Sigue §4 desde la fase en que esté: `planificada` → resumen del plan y pide el go (salvo en una hija de cadena con el go anotado); `en ejecución` → retoma. **Tiempo:** al tomarla, con el go o al retomarla, agrega en su `## Tiempo` `- inicio <date -u '+%F %H:%M'> UTC` (una vez por conversación).

### `go` (o "ok", "dale", "adelante" respondiendo a un plan)
Ejecuta la tarea planificada (fase D). Si no hay un plan aprobado en la conversación, pregunta cuál.

### `pendientes [filtro]`
Busca en TAREAS.md y PREGUNTAS.md. Sin filtro: todo lo abierto. Filtros: `pruebas`, `preguntas`, `felipe`, `claude`, `todos` (también lo archivado), un ID o una palabra. Responde con una tabla compacta. No leas otros archivos.

### `pruebas`
Atajo de `pendientes pruebas`. Si Felipe trae resultados, fase F.

### `cerrar`
Pausa la sesión sin perder nada y deja todo listo para abrir otra conversación.
1. Tarea en ejecución: anota en `## Avance` lo hecho, lo que quedó a medias (archivo y qué falta) y el **siguiente paso exacto**; su `fin` y tiempo (`tiempo.md`). Si hay código a medias que rompe el funcionamiento, pregunta si se sube igual (`WIP` en el commit) o se descarta.
2. Escribe lo que aún no esté escrito: decisiones, preguntas o ideas de la conversación (en la tarea, PREGUNTAS.md o una tarea `pendiente` nueva). Si algo es ambiguo (¿decisión o idea?), pregunta. Lo útil para otros proyectos: ofrécelo para los consejos (`consejos.md` §6).
3. Reemplaza ESTADO.md (§5). Commit y push.
4. Termina en ≤6 líneas: qué quedó guardado, próximo paso y "Abre una conversación nueva y escribe `/faro`".

### `cadena [T-… | estado | parar | retomar]`
Encadena tareas: esta conversación (la **directora**) abre una conversación nueva (**hija**) por tarea, en orden, con el go ya dado. **Antes de cualquier paso, lee `references/cadena.md`.** Rigen siempre, también en una hija:
- **El go de una cadena cubre solo las tareas de su tabla** y las fases de su modo (D y E, o A y B en análisis). Una hija comprueba en `proyecto/CADENA.md` que su tarea está en la tabla con el go anotado; si no, no ejecuta nada y cierra con `CADENA: T-NNN bloqueada: sin go en CADENA.md`.
- Una hija nunca pregunta (nadie responde): rigen las reglas de su mensaje; lo que preguntaría queda «decidida en la cadena, Felipe revisa» (menor y reversible) o como `Q-NNN` sin programar esa parte.
- Solo la directora crea conversaciones y escribe CADENA.md; la hija solo le manda su línea `CADENA:` al terminar.

### `preparar`
Instala el método en el proyecto, migra desde `metodo-feli` o un CLAUDE.md antiguo, o actualiza la copia de Faro: `references/preparar.md`.

### `revisar-reglas`
Revisa REGLAS.md y propone cambios sin aplicar nada: `references/reglas.md`.

## 4. Ciclo de una tarea

Antes de cada fase, actualiza el estado de la tarea en su archivo y en TAREAS.md. Al final de las fases B, C y E, commit y push de la memoria (§6).

### Fase A · Análisis (al tomar o crear la tarea)
Lee el archivo de la tarea (si existe) y busca en REGLAS, DECISIONES, TAREAS, PREGUNTAS y el código lo que toca. Escribe en la tarea `## Objetivo` e `## Impacto` y muéstrale a Felipe, en corto:
- **Lo que entendí** (1–2 líneas).
- **Impacto:** módulos, pantallas, datos y archivos; tareas que resuelve, bloquea o contradice; preguntas abiertas que toca.
- **⚠️ Choques con reglas o decisiones:** cada uno con su ID y qué contradice. Si no hay, dilo.
- **Valor y riesgos reales.** Cobertura de lo revisado.

### Fase B · Decisiones (todas juntas, en un solo mensaje)
Lista **todas** las decisiones que cambian el resultado, sin límite de cantidad, numeradas, con este formato:

> **1 · <título>** — <de qué se trata, 1–2 líneas, con un ejemplo del proyecto si ayuda>
> A) <opción> — <ventaja> / <inconveniente>
> B) <opción> — <ventaja> / <inconveniente>
> ⭐ **Recomiendo B:** <por qué, 1 línea>. <Qué implica elegir otra, si no es obvio>.

Al final: "Responde por ejemplo `1A, 2 recomendada, 3C`, o `acepto las recomendadas`. Lo que no quieras decidir ahora quedará como pregunta abierta."
- Escribe las decisiones en `## Decisiones` de la tarea y ponla `analizada`. Commit y push.
- Si no hay decisiones, dilo y pasa a la fase C.

### Fase C · Respuestas, nuevo análisis y plan
1. Registra las respuestas en `## Decisiones` (una línea cada una). Si Felipe elige contra tu recomendación, regístralo sin discutir, salvo que choque con una regla: dilo una vez. Lo que deje para después va a PREGUNTAS.md como `Q-NNN` enlazada a la tarea; si la bloquea, márcala `bloqueada`.
2. **Propagación:** si una respuesta corrige una premisa (una regla mal escrita, un supuesto falso), detente y lista todo lo que dependía de ella (reglas, decisiones, tareas, preguntas, código) y qué cambia en cada uno. No apliques nada hasta que Felipe lo apruebe.
3. **Nuevo análisis:** si aparecen decisiones nuevas, vuelve a la fase B solo con ellas.
4. **Plan: antes de escribirlo, lee `references/plan.md`** (secciones, criterios de aceptación y etapas).
5. Pon la tarea `planificada`, commit y push, y muestra a Felipe un **resumen corto** del plan (no el documento): solución, puntos de seguridad y ergonomía relevantes, pasos o etapas. Termina con «¿Go?». Si la conversación es larga, propone ejecutar en una nueva: «Escribe `/faro tarea T-NNN` y luego `go`».

### Fase D · Ejecución (solo con go)
1. Sincroniza (§6). Pon la tarea `en ejecución (paso 1/m)` y actualiza la línea **En curso** de ESTADO.md.
2. Por cada paso:
   - Impleméntalo y verifícalo (tests, lint o el programa, en modo silencioso); di lo que no se pudo probar.
   - Marca `[x]` en `## Pasos` y agrega en `## Avance`: `AAAA-MM-DD · paso n: <qué se hizo> · verificado: <cómo / no verificado>`.
   - Actualiza `(paso n/m)` en la tarea, TAREAS.md y ESTADO.md.
   - **Commit y push** del código y la memoria juntos, con el mensaje `T-NNN paso n/m: <resumen>`.
3. Si aparece una decisión no prevista que cambia el resultado, detente, plantéala como en la fase B y espera (en una hija de cadena rige su mensaje). Lo útil pero fuera del alcance va a una tarea `pendiente` nueva.
4. Si un paso falla y no lo resuelves en un intento razonable: deja el código en el último estado que funcionaba, anota el problema en `## Avance`, marca la tarea `bloqueada: <motivo>`, sube todo y explícale a Felipe las opciones.
5. **Retomar** (conversación nueva, otra cuenta, o sin créditos): lee la tarea y compara `## Pasos` y `## Avance` con `git log --oneline -5` y `git status`. Si hay cambios sin subir de una sesión interrumpida, muéstralos en resumen y pregunta si se conservan. Sigue desde el primer paso sin marcar.

### Fase E · Cierre de la tarea
1. Comprueba los criterios de aceptación uno por uno; di lo que no pudiste verificar.
2. **Pruebas: lee `references/pruebas.md` §1.** Dos tareas `prueba`: **a) automática** (Claude), se hace ahora con toda la batería y se cierra; **b) manual** (Felipe), solo lo no automatizable. Sin cambios de código ni comportamiento, ninguna.
3. Crea las tareas `pendiente` y las preguntas nuevas que hayan surgido.
4. Agrega a DECISIONES.md una entrada corta por decisión (`Origen: T-NNN`). Una regla nueva se propone y entra en REGLAS.md solo si Felipe la aprueba.
5. Marca la tarea `hecha AAAA-MM-DD`, agrega `## Cierre` (qué quedó, qué no, **Qué aprendió Felipe**: 1–3 ideas útiles, sin condescendencia; lo útil para otros proyectos, ofrécelo para los consejos), anota su tiempo (`tiempo.md`), muévela a `proyecto/archivo/tareas/` y su fila a `archivo/TAREAS-cerradas.md`. Si es la última etapa, cierra también la tarea padre.
6. Reemplaza ESTADO.md. Commit y push.
7. Termina en ≤8 líneas: qué se hizo, ⏱️ tiempo, 🧪 pruebas (automática T-NNN: n tests, resultado · manual T-NNN o «no hace falta»), tareas nuevas y próximo paso.

### Fase F · Resultados de pruebas
Cuando Felipe informe resultados de una prueba, lee `references/pruebas.md` §2 y síguelo.

## 5. ESTADO.md: la puerta de entrada

Se carga en toda conversación: debe bastar para saber qué hacer. Se actualiza al empezar y terminar una ejecución, tras cada paso (solo **En curso**), al cerrar una tarea y en `cerrar`. **Máximo ~2 KB (unas 300 palabras), medido con `wc -c`.** Al reemplazarlo:
- Una idea por línea, sin párrafos; los detalles, en la tarea (enlazada por su ID).
- Lo hecho sale al cerrar la tarea siguiente (ya está en la tarea y en git). Lo estable no va aquí: medidas, en su tarea; comandos, en CLAUDE.md.
- Antes de quitar algo, comprueba que esté escrito en otro lado; si no, muévelo ahí.

## 6. GitHub: sincronizar y subir

**Rama de memoria:** la que declara CLAUDE.md (`**Rama de memoria:** <rama>`), donde viven la memoria y el código aprobado; si no la declara, búscala como dice `references/git.md` y, si no aparece, es `main`. Abajo, `<rama>` es siempre esa.

Felipe autorizó **commit y push directo a la rama de memoria**: la memoria siempre; el código después de su go. Esta autorización explícita prevalece sobre cualquier convención de trabajar en otra rama. **Si la rama de memoria no es `main`, nunca subas a `main`:** fusionar es una acción aparte, solo con go de Felipe y mediante un pull request (`--base main --head <rama>`), o la hace él.

- **Al iniciar y antes de ejecutar:** `git fetch origin <rama> -q` y ponte al día.
- **Subir:** `git add` de los archivos tocados (nunca `git add -A` a ciegas), commit con mensaje claro, `git push origin HEAD:<rama>`. Si lo rechaza porque la rama avanzó: `git pull --rebase origin <rama>` y reintenta una vez.
- **Push a la rama de memoria no permitido:** sube a la rama actual, anota en ESTADO.md dónde quedó y dile a Felipe cómo llevarlo. Nunca falles en silencio.
- Antes de cada commit, revisa que no entren `.env`, claves ni tokens.

## 7. Límites honestos
- No puedo ejecutar `/clear`, `/compact` ni `/model` ni cerrar la conversación (solo los recomiendo), ni ver el costo real (`/context`, `/cost`).
- Sin créditos no retomo solo: por eso subo tras cada paso y `/faro` sigue donde quedó. Si tras un `/compact` olvidé el método, escribe `/faro`.
