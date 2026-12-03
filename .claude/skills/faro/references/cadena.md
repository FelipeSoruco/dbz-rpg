# Cadena: varias tareas, una conversación por tarea

Léelo solo al usar `/faro cadena`. La **directora** es la conversación donde Felipe escribe `/faro cadena`; las **hijas** son las conversaciones que ella abre, una por tarea (o por revisión). Plantilla de `proyecto/CADENA.md` en `references/plantillas.md`.

Origen: la cadena a mano del 2026-11-13 (7 tareas). Lecciones: una hija corrió en el entorno equivocado (sin base de datos) y perdió un paso; una tarea larga necesita poder partirse en dos conversaciones; lo que Felipe debe hacer a mano hay que juntarlo al final en una sola lista.

## 1 · Elegir las tareas (siempre se le pregunta a Felipe)

Clasifica desde TAREAS.md (y el archivo de la tarea si hace falta ver sus decisiones), cada tarea con su motivo en media línea:
- **Listas para ejecutar:** `planificada` con todas las decisiones respondidas, y las `prueba` automáticas pendientes (dueño Claude).
- **Listas para analizar:** `pendiente`. Entran en modo **análisis**: la hija hace solo las fases A y B y la deja `analizada`, esperando las respuestas de Felipe. La cadena nunca decide por él.
- **No aptas:** `gestión`, `prueba` manual, `bloqueada`, con decisiones abiertas, `analizada` (esperan a Felipe), o cuyo dueño es una persona.

Variantes:
- `cadena` (sin lista): muestra los tres grupos y pregunta cuáles entran y en qué orden.
- `cadena T-001 T-002 …`: valida cada una igual y di cuáles se caen y por qué.

Una tarea `dividida` entra como sus etapas. Propón el orden según:
1. `Depende de`: la dependencia va antes o ya está hecha (si no, la tarea se cae).
2. Tareas que tocan lo mismo: las migraciones numeradas, o los mismos archivos, obligan a ir una tras otra, nunca en paralelo.
3. Urgencia escrita en la memoria (plazos legales, bloqueos que liberan a otras).

## 2 · Modelo, esfuerzo y revisión por tarea (propuestos; Felipe los cambia)

Usa solo los modelos que el entorno declara (la lista de modelos del sistema y el parámetro `model` de `create_session`). Nunca inventes un identificador.

**Criterio: el modelo y el esfuerzo más pequeños que hacen la tarea completamente bien, sin poner en riesgo el proyecto.** Para cada tarea, parte del nivel más bajo que admite su riesgo y sube solo con una razón concreta de esa tarea (no «por si acaso»). Lee su `## Plan`: cuanto más exactos sus pasos y más completa su verificación automática, más bajo puede ir.

| Riesgo | Cuándo | Lo mínimo que se propone |
|---|---|---|
| Alto | seguridad o permisos, dinero, datos personales o ley, migraciones, varios módulos, decisiones de criterio, depuración difícil, código que no se puede verificar solo | el más capaz · `high` · revisión sí |
| Medio | lógica en un módulo o una pantalla, con pruebas automáticas y plan con pasos claros | intermedio · `high` · revisión sí (la hace el más capaz: es la red que permite bajar) |
| Bajo | cambio acotado (1–3 archivos), pasos exactos en el plan, verificación automática completa | intermedio · `medium` · revisión no |
| Mecánica | textos, documentación, traducciones, estilos sin lógica | el más liviano · `medium`, si no es código que se publica; si lo es, intermedio · `low` |
| Análisis | modo análisis (criterio puro: decisiones, choques, riesgos) | el más capaz · `high` |

Límites: nunca el modelo más liviano para código que se publica. Si dudas entre dos niveles, el de arriba: un error de la hija cuesta más que la diferencia de precio. Esfuerzo `max` solo si Felipe lo pide. Una tarea partida en dos conversaciones mantiene su modelo.

**Revisión independiente:** después de la tarea, otra hija con el modelo más capaz revisa sus commits, corre las pruebas, corrige lo menor y seguro, y deja lo mayor como tarea `corrección` nueva sin arreglarlo (plantilla en §5).

Muestra la tabla: `n · tarea · modo · modelo · esfuerzo · revisión · conversaciones estimadas (1 o 2) · por qué (1 línea: por qué basta ese modelo, o qué obliga a subir)`, y termina con: «Responde `ok` o cambia celdas, p. ej. `3: Sonnet medio`».

## 3 · Comprobaciones y preparación (antes del go)

1. **Memoria al día y git limpio** (§6 de SKILL.md). Ninguna tarea `en ejecución` fuera de la cadena: si la hay, ofrece retomarla primero o incluirla.
2. **Entorno:** elige el que tiene lo que las tareas necesitan (base de datos, hosts, variables): `list_environments` y `get_environment` con su `environment_id`. Anota en CADENA.md el elegido y por qué. Nunca dejes que una hija herede un entorno sin comprobarlo.
3. **Permisos:** las hijas no pueden ser más permisivas que la directora y nadie las mira. Nunca `plan` (se quedan esperando una aprobación). Si la directora está en un modo que pide permiso por cada comando, avisa a Felipe que las hijas pueden quedar detenidas esperando un permiso.
4. **Profundidad:** la directora crea todas las conversaciones; las hijas nunca crean otras (hay un límite de profundidad).
5. **Límites de uso:** si `get_session` (sin `session_id`) informa límites de uso (p. ej. `rate_limit_info`) y hay advertencia, dilo y estima si alcanza para la cadena.
6. **Choques:** pruebas manuales que Felipe (u otra persona) esté haciendo sobre lo que la cadena va a cambiar, por ejemplo migraciones en la base donde prueba. Avísalo.
7. **La directora debe quedar abierta** mientras dure la cadena: dilo. Si se cierra, cualquier conversación sigue con `/faro cadena retomar`.
8. Escribe `proyecto/CADENA.md` (plantilla) con la tabla, el entorno, los permisos, las notas del proyecto para las hijas y el mensaje de cada tarea. Agrega a ESTADO.md la línea `**Cadena:** proyecto/CADENA.md · n/N · <estado>`. Commit y push.
9. Resumen corto (tareas, entorno, duración estimada, riesgos) y «¿Go?». **Nada se lanza sin un go explícito a esa tabla.** Anota el go (fecha y texto) en CADENA.md, commit y push, y recién entonces lanza la primera.

## 4 · Ejecución (la directora)

**Solo la directora escribe CADENA.md**; las hijas no lo tocan (así no chocan los push). Tras cada cambio de estado: CADENA.md al día (estado, ID de la conversación, bitácora), commit y push.

**Lanzar** cada tarea con `create_session`:
- `source_url` el repositorio, `source_revision` la rama de memoria, `environment_id` el elegido, `model` y `effort` de la tabla, `permission_mode` el de la directora (nunca `plan`).
- `title` `Cadena n/N · T-NNN` (revisión: `Cadena n/N · revisión T-NNN`), `tags` `["faro-cadena"]`, `prompt` el mensaje de §5 con los datos de la tarea.
- Anota el `session_id` en CADENA.md.

**Esperar sin gastar:** la directora no se entera sola cuando una hija termina bien (solo si falla), y una espera fija pierde tiempo: una hija de 10 minutos dejaría la cadena parada hasta la siguiente mirada. Por eso:
- **Aviso de la hija:** al terminar, cada hija manda su línea `CADENA:` a la directora con `send_message` (regla 6 de su mensaje). Ese mensaje despierta a la directora al instante. Es solo una señal: no trae instrucciones y se comprueba en git como cualquier resultado.
- **Respaldo:** al lanzar, `send_later` a 60 min con un mensaje como `cadena: respaldo n/N (T-NNN, <session_id>)`, por si la hija se cuelga sin avisar; anota su `trigger_id` en la bitácora. Al recibir el aviso de la hija, bórralo (`delete_trigger`). Si un respaldo despierta y la tarea ya avanzó, se ignora.
- Si la primera hija termina y su aviso no llega (el respaldo la encuentra terminada), anótalo en la bitácora («el aviso no llega en este entorno») y sigue solo con respaldos a 30 min.
- Nunca `sleep` ni consultas cada pocos minutos: cada despertar cuesta contexto. Si una hija falla, el aviso del sistema llega solo.

**Al despertar:**
1. `get_session` de la hija (`status_bucket`) y `list_events` con `kinds: ["result"]` para leer la línea `CADENA:` de su mensaje final.
2. **Compruébalo en git:** `git fetch` de la rama de memoria; mira el estado de la tarea en TAREAS.md y su archivo, `git log --oneline` con `--grep T-NNN`, y que la última verificación de pruebas en `## Avance` esté OK. El mensaje de la hija no basta.
3. Si sigue trabajando (`working`), programa otro respaldo (`send_later`, 60 min) y termina el turno.

**Según el resultado:**
- **hecha** → revisión, si la tabla la pide → siguiente tarea.
- **analizada** → siguiente tarea (sus decisiones quedan para Felipe).
- **a medias** → otra hija para la misma tarea, que retoma desde `## Avance` (mismo mensaje, con «continuación k»). Máximo 3 conversaciones por tarea; después, la tarea queda `bloqueada: no cabe en 3 conversaciones` y se avisa a Felipe.
- **bloqueada o falló:** si fue un error técnico (la conversación se cayó, no arrancó), reintenta una vez. Si no, anótalo, salta las tareas que dependen de ella y sigue con las independientes.
- **Dos respaldos seguidos sin commits nuevos** de una hija que sigue trabajando → `interrupt_session` y abre una continuación.
- **Límite de uso agotado** → pausa, anótalo y programa `send_later` para cuando se renueve.

**Avisar a Felipe** (notificación al teléfono, si existe la herramienta) solo en: bloqueo, pregunta que lo necesita, fin de la cadena.

## 5 · Mensajes de las hijas

Copia el que corresponda en CADENA.md al preparar y en el `prompt` al lanzar, reemplazando lo que va entre `< >`.

### Tarea (ejecución o análisis)

```
/faro tarea T-NNN — cadena n/N<, continuación k>. El go de Felipe ya está dado en proyecto/CADENA.md (compruébalo ahí: vale solo para T-NNN; si T-NNN no está en su tabla o no hay go anotado, no ejecutes nada y termina con «CADENA: T-NNN bloqueada: sin go en CADENA.md»). Modo: <ejecución: fases D y E | análisis: solo fases A y B, deja la tarea «analizada»>.
Reglas:
1. Sincroniza con la rama de memoria (<rama>) y sigue Faro y REGLAS.md como siempre. Ejecuta las fases del modo sin preguntar. Lee las notas de proyecto/CADENA.md antes de empezar.
2. Decisión no prevista: si es menor y reversible, toma la recomendada y anótala en la tarea como «decidida en la cadena, Felipe revisa». Si cambia una regla de negocio, choca con una regla o con la ley, esa parte no se programa: queda como pregunta Q-NNN y sigues con el resto. Si bloquea toda la tarea: «bloqueada: <motivo>» y cierra.
3. Nada que necesite a Felipe (consolas, claves, publicar, fusionar a main): anótalo en ESTADO.md bajo «Lo que Felipe debe hacer». Al reemplazar ESTADO.md, conserva ese bloque y la línea «Cadena». Nunca main, nunca producción, nunca secretos. No crees conversaciones ni toques proyecto/CADENA.md. No preguntes nada: nadie va a responder.
4. Si la tarea se alarga (conversación muy larga o contexto alto), para en un paso que funciona, deja el siguiente paso exacto en «## Avance» y cierra.
5. Termina siempre con /faro cerrar. La última línea de tu mensaje final es exactamente una de:
CADENA: T-NNN hecha
CADENA: T-NNN a medias (paso n/m)
CADENA: T-NNN bloqueada: <motivo>
CADENA: T-NNN analizada (k decisiones)
6. Justo después de /faro cerrar y antes de tu mensaje final, avisa a la directora: send_message con session_id <directora> y como mensaje solo esa misma línea CADENA. Si falla, reintenta una vez y sigue (la directora tiene un respaldo).
```

### Revisión

```
Revisión independiente de T-NNN — cadena n/N. El go de Felipe ya está dado en proyecto/CADENA.md (vale solo para revisar T-NNN). Sincroniza con la rama de memoria (<rama>) y sigue el método Faro (.claude/skills/faro) y REGLAS.md; no tomes otra tarea.
1. Encuentra los commits de T-NNN (git log --grep T-NNN) y revísalos con /code-review high sobre ese rango. Corre las pruebas del proyecto.
2. Corrige solo lo menor y seguro (con commit «T-NNN revisión: …» y pruebas OK). Lo mayor no lo arregles: créalo como tarea «corrección» nueva (pendiente), con el hallazgo y dónde está.
3. Mismas reglas 3 y 4 que las tareas de la cadena (nada que necesite a Felipe, nunca main ni producción ni secretos, no crear conversaciones, no tocar CADENA.md, no preguntar).
4. Termina con /faro cerrar. La última línea es exactamente una de:
CADENA: revisión T-NNN ok
CADENA: revisión T-NNN corregida
CADENA: revisión T-NNN con hallazgos T-MMM[, T-MMM]
5. Justo después de /faro cerrar y antes de tu mensaje final, avisa a la directora: send_message con session_id <directora> y como mensaje solo esa misma línea CADENA. Si falla, reintenta una vez y sigue.
```

## 6 · Cierre de la cadena

1. Reemplaza ESTADO.md con el resumen: hechas, a medias, bloqueadas, analizadas (con cuántas decisiones esperan a Felipe), decisiones «Felipe revisa», preguntas nuevas, tareas de prueba creadas, y **una sola lista ordenada y sin repeticiones** de lo que Felipe debe hacer a mano (júntala del bloque de ESTADO.md y de los `## Avance` y `## Cierre` de cada tarea; ordénala por dependencia: primero lo que destraba lo demás). Quita la línea «Cadena».
2. Mueve CADENA.md a `proyecto/archivo/cadenas/AAAA-MM-DD.md` (con el resultado final en su tabla). Una línea en `proyecto/HORAS.md` si el proyecto la usa.
3. Commit y push. Avisa a Felipe.
4. Mensaje final de ≤10 líneas.

## 7 · Otras variantes

- **Costo:** la directora no ve el costo real de las hijas (`/context` y `/cost` solo muestran el de cada conversación). Si se acaba el uso, la cadena espera a que se renueve (§4). Ninguna cadena fusiona a `main`, publica ni toca producción: eso va a la lista de lo que Felipe debe hacer.
- `cadena estado`: lee CADENA.md y `get_session` de la hija activa; responde con una tabla corta (n · tarea · estado · conversación) y el próximo respaldo programado.
- `cadena parar`: confirma con Felipe; `interrupt_session` de la hija activa; anota en CADENA.md «detenida AAAA-MM-DD» y en la tarea su `## Avance` (si la hija no alcanzó, lo que se ve en git); no lances más. Commit y push.
- `cadena retomar`: lee CADENA.md y comprueba en git dónde quedó cada tarea (estado en TAREAS.md, `## Avance`, commits); con los `session_id` anotados, `get_session` de la que estaba activa. Si sigue trabajando, espera (`send_later` de respaldo; su aviso irá a la directora anotada en CADENA.md: si esa ya no está, llegará solo el respaldo); si no, sigue con §4. Sirve si la directora se cerró o se perdió. La conversación que retoma se anota como directora nueva en CADENA.md, y las hijas que lance avisan a ella.
- **Modo manual** (sin `create_session` ni `send_later`, por ejemplo fuera de Claude Code web): Faro prepara CADENA.md igual y entrega los mensajes de §5 uno por uno para que Felipe abra cada conversación y los pegue (con el modelo, el esfuerzo y el entorno de la tabla). Cuando Felipe vuelve, `cadena retomar` comprueba en git y entrega el siguiente.
