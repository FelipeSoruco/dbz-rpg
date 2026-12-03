# Plan de una tarea (fase C, puntos 4 y 5)

Léelo antes de escribir el `## Plan` de una tarea. Llegas aquí con las respuestas de Felipe registradas, la propagación revisada y sin decisiones nuevas (fase C, puntos 1–3 de SKILL.md).

## Secciones del `## Plan`

- **Solución:** qué se hará, en 3–6 líneas.
- **Funcionamiento:** estados, casos límite (vacío, error, datos inválidos, valores extremos), varias personas a la vez, cálculos duplicados que podrían contradecirse, y **criterios de aceptación** en formato *dado… cuando… entonces…*.
- **Seguridad:** quién puede ver y hacer qué (permisos), validación de entradas, datos sensibles o personales, secretos fuera del código, inyecciones (SQL, HTML), qué pasa si alguien manipula una petición. Solo los puntos que aplican, cada uno con la medida tomada.
- **Ergonomía:** dónde vive y cómo se llega; qué se vuelve más difícil o queda escondido; coherencia visual con lo existente; carga cognitiva (¿agrega o reorganiza?); el color no es la única señal; teclado y foco; estados de carga, vacío y error. Prefiere integrar o reorganizar antes que crear un módulo aislado.
- **Pasos:** lista numerada de pasos pequeños. **Cada paso deja el programa funcionando** e indica cómo se verifica.

Los criterios de aceptación son la base de las dos pruebas del cierre (fase E): escríbelos de modo que cada uno se pueda comprobar.

## Etapas

Si la tarea tiene más de ~8 pasos, toca varios módulos, o no cabe razonablemente en una conversación, propone dividirla en etapas: cada etapa es un entregable que funciona por sí solo. Cuando Felipe las apruebe:
- Crea una tarea `etapa` por cada una (IDs nuevos, `Etapa de: T-padre`, `Depende de:` la etapa anterior si corresponde), con su objetivo, una referencia a las decisiones del padre (no las copies), su propio plan y sus pasos. Quedan en estado `planificada`. Plantilla en `references/plantillas.md`.
- La tarea padre queda `dividida en T-…`; su archivo conserva el análisis, las decisiones y la lista de etapas.
- Cada etapa debe poder ejecutarse en otra conversación o cuenta leyendo solo su archivo (y el del padre si hace falta).

Después sigue en la fase C, punto 5 de SKILL.md (`planificada`, commit y push, resumen y «¿Go?»).
