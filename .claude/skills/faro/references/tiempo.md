# Tiempo de trabajo por tarea

Para que Felipe sepa cuánto tomó cada tarea (su planilla de horas) sin anotarlo él. Se mide con el reloj (marcas al abrir y cerrar) y con los commits de la tarea, descontando las pausas de más de 30 minutos.

## 1. Marcas en la tarea
Sección `## Tiempo` al final del archivo de la tarea (se crea con la primera marca). Hora UTC de `date -u '+%F %H:%M'`:

```markdown
## Tiempo
- inicio 2026-11-21 10:05 UTC
- fin 2026-11-21 10:33 UTC
- inicio 2026-11-21 14:02 UTC
- fin 2026-11-21 15:10 UTC
- **Total: ≈1,6 h en 2 sesiones** (tiempo.py, 21-nov)
```

- **`inicio`:** al tomar la tarea (`/faro tarea T-NNN`), al dar el `go` en otra conversación o al retomarla. Una por conversación: si ya hay un `inicio` de esta conversación sin `fin`, no agregues otro.
- **`fin`:** en `cerrar` (con la tarea abierta) y en la fase E. Va en el mismo commit que el resto de la memoria.
- Un `inicio` siempre abre una sesión nueva: el hueco entre conversaciones no cuenta.
- En una cadena, la hija marca su tarea igual (inicio al empezar, fin al cerrar).

## 2. El cálculo
`python3 <carpeta de la skill>/scripts/tiempo.py T-NNN` (en el repositorio: `.claude/skills/faro/scripts/tiempo.py`; `--fila` imprime también la fila de HORAS.md). Junta las marcas y los commits que nombran la tarea o tocan su archivo, corta donde hay más de 30 minutos sin nada (`--pausa N` para otro valor) y suma cada sesión del primer al último momento.
- Sin `fin` (conversación cortada): la sesión llega hasta el último commit.
- Un tramo largo sin commits ni marcas (p. ej. Felipe en una consola por 45 minutos) no cuenta: por eso conviene subir la memoria tras cada paso, como ya pide la fase D.
- Una sesión de un solo momento vale 0 minutos; el programa lo avisa.
- Es una estimación: el total que Felipe corrija manda (se anota «corregido por Felipe: N h»).

## 3. Dónde se anota
- **`cerrar` con una tarea abierta:** marca `fin`, corre el cálculo y deja la línea `- Hasta ahora: ≈N h en S sesiones (tiempo.py, fecha)` bajo las marcas (reemplaza la anterior «Hasta ahora»).
- **Fase E:** marca `fin`, corre el cálculo, deja `- **Total: …**` en `## Tiempo` y menciona el total en la respuesta final.
- **Planilla `proyecto/HORAS.md`** (si el proyecto la lleva): al cerrar la tarea, agrega la fila que da `--fila` (`| fecha | ≈N (S sesiones; tiempo.py; Felipe corrige) | T-NNN: título |`). Las tareas de prueba automática y las de gestión que Claude solo acompaña no llevan fila propia: su tiempo cae en la tarea madre o en la fila de sesión.
- **Trabajo fuera de tareas** (vía rápida, `iniciar`, respuestas cortas): `cerrar` deja una fila de sesión en HORAS.md, del primer al último commit de la conversación que no sean de una tarea, con «sesión» y lo que se hizo.
- Una tarea que se cierra en otra conversación suma todas sus sesiones: el programa las encuentra en git y en las marcas.
