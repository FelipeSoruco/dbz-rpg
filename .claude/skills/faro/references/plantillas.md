# Plantillas de los archivos del proyecto

Escribe en el idioma del proyecto. Sé breve: cada línea debe servirle a una sesión futura. Fechas en formato AAAA-MM-DD.

## CLAUDE.md (≤ ~50 líneas; se carga en cada conversación)

```markdown
# <Nombre del proyecto>

<Qué es y para quién, en 2–3 líneas.>
**Plataforma:** PC (escritorio). <Si también debe funcionar en móvil o tablet, dilo aquí.>
**Rama de memoria:** main   <!-- Cámbiala a la rama de pruebas si publicar main cuesta dinero o si main solo debe recibir código probado. -->

## Cómo trabajamos (método Faro)
- Al empezar una conversación: `/faro`. Para trabajar una tarea: `/faro tarea T-NNN` (o describe la idea). Para encadenar varias: `/faro cadena`.
- Ninguna tarea se programa sin decisiones respondidas y el "go" de Felipe.
- La memoria vive en `proyecto/` y se sube a la rama de memoria después de cada paso. A `main` solo se fusiona con el go de Felipe. Para pausar: `/faro cerrar`.
- Si hay una tarea "en ejecución" en el estado, ofrece retomarla antes que nada.

## Dónde buscar
- Tareas abiertas: proyecto/TAREAS.md · Preguntas: proyecto/PREGUNTAS.md
- Decisiones: proyecto/DECISIONES.md (buscar, no leer entero)
- Detalle de una tarea: proyecto/tareas/ · Cerradas: proyecto/archivo/
- Código: <carpetas principales y qué hay en cada una>
- Comandos: <instalar> · <ejecutar> · <probar>

## Estado actual
@proyecto/ESTADO.md

## Reglas
@proyecto/REGLAS.md
```

## proyecto/ESTADO.md (≤ ~2 KB, una idea por línea; se reemplaza entero)

```markdown
# Estado — actualizado AAAA-MM-DD

**En curso:** T-NNN <título> · paso n/m · siguiente: <acción exacta>   ← o "nada en curso"
**Rama del trabajo:** <rama de memoria>   ← o la rama donde quedó, si no se pudo subir a la rama de memoria
**🧪 Pruebas pendientes:** T-NNN <título>, T-NNN …   ← o "ninguna"
**Bloqueos / preguntas urgentes:** <IDs o "ninguno">
**Funciona y está verificado:** <puntos breves>
**Problemas conocidos:** <puntos breves o "ninguno conocido">
**Próximo paso sugerido:** <una acción>
```

Durante una cadena, ESTADO.md lleva además la línea `**Cadena:** proyecto/CADENA.md · n/N · <estado>` y el bloque `**Lo que Felipe debe hacer:**` (lista); quien lo reemplace los conserva.

## proyecto/TAREAS.md (solo tareas abiertas)

```markdown
# Tareas abiertas

| ID | Tipo | Título | Estado | Depende de | Dueño |
|---|---|---|---|---|---|
| T-012 | desarrollo | Login con Google | en ejecución (paso 3/7) | — | Claude |
| T-013 | prueba | Probar login con Google | pendiente | T-012 | Felipe |
| T-014 | gestión | Crear la cuenta de Google Cloud del cliente | pendiente | — | Felipe |
```

Las filas de tareas cerradas (hechas o descartadas) se mueven a `proyecto/archivo/TAREAS-cerradas.md`, con la misma tabla y la fecha de cierre.

## proyecto/tareas/T-NNN-<tema>.md

```markdown
# T-NNN · <título>

**Tipo:** desarrollo | etapa | prueba | corrección | investigación | gestión
**Estado:** pendiente
**Depende de:** — · **Etapa de:** — · **Dueño:** Claude | Felipe
**Origen:** <conversación, tarea o pregunta que la generó, fecha>

## Objetivo
<qué se quiere lograr y por qué, 1–4 líneas>

## Impacto
- Toca: <módulos, pantallas, datos, archivos>
- Tareas/preguntas relacionadas: <IDs y relación>
- ⚠️ Choques: <R-/D- IDs y qué contradicen, o "ninguno">
- Cobertura: <qué se revisó y qué no>

## Decisiones
- 1 · <título>: A) … B) … ⭐ recomendada B → **elegida: B** (<motivo en media línea>)
- 2 · <título>: … → **pendiente: Q-NNN**

## Plan
**Solución:** …
**Funcionamiento:** … · Criterios de aceptación:
- Dado …, cuando …, entonces …
**Seguridad:** …
**Ergonomía:** …

## Pasos
- [ ] 1 · <paso> — verificar: <cómo>
- [ ] 2 · …

## Avance
- AAAA-MM-DD · paso 1: <qué se hizo> · verificado: <cómo>

## Cierre
<qué quedó, qué no, prueba creada (ID), tareas nuevas>
**Qué aprendió Felipe:** <1–3 ideas>

## Tiempo
- inicio AAAA-MM-DD HH:MM UTC
- fin AAAA-MM-DD HH:MM UTC
- **Total: ≈N h en S sesiones** (tiempo.py, fecha)
```

Las secciones se agregan a medida que la tarea avanza: no escribas secciones vacías. `## Tiempo` va siempre al final (`references/tiempo.md`).

### Tarea de etapa
Igual, con `**Etapa de:** T-padre` y, en `## Decisiones`, solo: `Ver T-padre (decisiones 1–N)` más las propias de la etapa si las hay.

### Tarea de gestión (la hace una persona fuera del código)
No sigue el ciclo de §4 (no hay análisis de seguridad ni ergonomía ni código). Su archivo, si hace falta, tiene solo `## Objetivo` y `## Pasos`: exactos, cortos y numerados para quien la hace (dónde entrar, qué pulsar, qué copiar de vuelta). Dueño: Felipe u otra persona, nunca Claude solo. Se cierra cuando Felipe dice que está hecha; si de su resultado sale trabajo de código, se crea otra tarea.

### Tarea de prueba automática (la hace Claude al cerrar T-MMM)

```markdown
# T-NNN · Prueba automática de T-MMM <qué>

**Tipo:** prueba (automática) · **Estado:** hecha AAAA-MM-DD · **Depende de:** T-MMM · **Dueño:** Claude

## Casos
| # | Dado / cuando / entonces | Test | Resultado |
|---|---|---|---|
| [x] 1 | Dado …, cuando …, entonces … | `tests/test_x.py` · `test_nombre` | OK |
| [x] 2 | … | … | falló → arreglado en <commit> / T-NNN corrección |

## No automatizables (pasan a la prueba manual T-NNN)
- <caso> — <por qué: otro sistema, pantalla real, servicio externo, aspecto>

## Batería completa
`<comando de pruebas>` · <n> tests · <OK | fallos> · AAAA-MM-DD
```

### Tarea de prueba manual

```markdown
# T-NNN · Probar <qué>

**Tipo:** prueba (manual) · **Estado:** pendiente · **Depende de:** T-MMM · **Dueño:** Felipe · **Automática:** T-NNN

## Cómo preparar la prueba
<datos de prueba, usuario, cómo abrir la pantalla; 1–4 líneas>

## Casos
| # | Dado / cuando / entonces | Resultado |
|---|---|---|
| [ ] 1 | Dado …, cuando …, entonces … | |
| [ ] 2 | … | |
```

## proyecto/PREGUNTAS.md

```markdown
# Preguntas abiertas

## Q-NNN · <pregunta> · AAAA-MM-DD
- **Contexto:** <1–2 líneas> · **Origen:** T-NNN
- **Opciones:** A) … B) … · ⭐ recomendada: B (<por qué>)
- **Bloquea:** <IDs o "nada">
- **Estado:** abierta
```

Cuando se responde: `**Estado:** respondida AAAA-MM-DD → <respuesta>` (y si es una decisión, entrada en DECISIONES.md). En el mismo commit, **mueve la pregunta entera** al final de `proyecto/archivo/PREGUNTAS-respondidas.md` (se crea con el título `# Preguntas respondidas` si no existe): PREGUNTAS.md solo guarda las abiertas.

## proyecto/REGLAS.md

```markdown
# Reglas vigentes

| ID | Regla | Motivo | Prueba |
|---|---|---|---|
| R-001 | <regla en una frase, accionable> | <por qué existe> | <test/comando que la verifica, "manual" o "—"> |

## Retiradas
| ID | Regla | Retirada | Reemplazada por |
```

Una regla por fila, sin duplicados. Nunca se borra una regla: se mueve a `## Retiradas`.

## proyecto/CADENA.md (solo mientras hay una cadena; solo la directora lo escribe)

```markdown
# Cadena AAAA-MM-DD · <n tareas>

**Go de Felipe:** <AAAA-MM-DD HH:MM, texto exacto>   ← vacío hasta el go; sin él no se lanza nada
**Directora:** <session_id> · **Rama de memoria:** <rama>
**Entorno:** <nombre> (<environment_id>) — <por qué: base de datos, hosts, variables>
**Permisos de las hijas:** <modo> · **Aviso:** cada hija avisa a la directora al terminar (`send_message`) · **Respaldo:** `send_later` a 60 min

## Notas del proyecto para las hijas
- <p. ej.: migraciones solo en la base de pruebas, nunca en la de Daniela; el refresco de la API lo hace Felipe al final>

## Tareas
| n | Tarea | Modo | Modelo | Esfuerzo | Revisión | Conv. est. | Estado | Conversaciones |
|---|---|---|---|---|---|---|---|---|
| 1 | T-NNN <título> | ejecución | <modelo> | <esfuerzo> | sí | 1 | por lanzar | — |
| 2 | T-NNN <título> | análisis | <modelo> | <esfuerzo> | no | 1 | por lanzar | — |

Estados: `por lanzar` · `corriendo` · `hecha` · `a medias (k/3)` · `analizada` · `en revisión` · `revisada: ok | corregida | hallazgos T-…` · `bloqueada: <motivo>` · `saltada: depende de T-…` · `detenida`.

## Mensajes
<el de tarea y el de revisión de references/cadena.md §5, con <rama> y <directora> ya puestas>

## Bitácora
- AAAA-MM-DD HH:MM · <lanzada / terminó / comprobada en git / reintento / pausa por límite de uso>
```

Al cerrar la cadena se mueve a `proyecto/archivo/cadenas/AAAA-MM-DD.md`.

## proyecto/DECISIONES.md (solo se agrega; la más reciente arriba)

```markdown
## D-NNN · AAAA-MM-DD · <título corto>
- **Decisión:** <qué>
- **Motivo:** <por qué>
- **Descartado:** <alternativa> — <por qué no>
- **Origen:** T-NNN
```

Si una decisión cambia otra anterior, la nueva dice "reemplaza D-00X" y la antigua se marca `(reemplazada por D-00Y)`.
