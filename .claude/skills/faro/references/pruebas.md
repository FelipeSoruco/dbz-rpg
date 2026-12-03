# Pruebas: al cerrar una tarea (fase E) y sus resultados (fase F)

## 1. Pruebas al cerrar una tarea (fase E, paso 2)
**Dos tareas** (tipo `prueba`, `Depende de: T-NNN`), repartiendo cada caso *dado / cuando / entonces* de los criterios:
- **a) Automática** (dueño Claude): se crea **y se hace ahora**. Tests de los casos normales, límite y de error del plan (los de la ejecución cuentan: nómbralos y agrega los que falten); **toda** la batería en modo silencioso; por caso, el test y su resultado. Un fallo menor y dentro del alcance se arregla (y se corre todo otra vez); si no, tarea `corrección`. Queda `hecha` y va al archivo con la tarea.
- **b) Manual** (dueño Felipe): solo lo no automatizable aquí (otro sistema, pantalla o dispositivo real, servicio externo, aspecto o comodidad), cada caso con su porqué. Queda `pendiente`. Si los tests lo cubren todo, no la crees y dilo.
- Si la tarea no cambió código ni comportamiento, dilo y no crees ninguna.

## 2. Resultados (fase F)
Léelo cuando Felipe traiga resultados de una prueba (`/faro pruebas`, o los cuente sin el subcomando).

1. Regístralos en la tarea de prueba: marca la casilla del caso y escribe su resultado.
2. Por cada caso que falló, crea una tarea `corrección` enlazada (o propón arreglarlo ya, si es vía rápida: principio 3 de SKILL.md).
3. Cuando todos los casos tengan resultado, cierra la tarea de prueba como en la fase E (pasos 5 y 6: `hecha`, `## Cierre`, al archivo, ESTADO, commit y push), sin crear otra prueba.
4. Si una tarea `prueba` automática quedó pendiente (de antes de Faro v1.4), hazla como en §1 a.
