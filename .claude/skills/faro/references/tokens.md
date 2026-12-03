# Ahorro de tokens: guía rápida para Felipe

Muéstrala solo si Felipe pregunta, y solo la parte pertinente.

## Por qué una pregunta corta puede costar mucho
En cada respuesta el modelo procesa todo el contexto de la conversación: instrucciones, historial, archivos leídos y salidas de comandos. Una pregunta de 12 palabras al final de una conversación larga arrastra todo eso. Además, una sola instrucción puede implicar varias llamadas al modelo (leer, editar, probar). La caché abarata el contexto repetido, pero caduca tras un rato de inactividad, y el contexto sigue ocupando espacio.

## Comandos útiles de Claude Code
| Comando | Para qué | Cuándo |
|---|---|---|
| `/context` | Ver qué ocupa el contexto | Cuando la sesión se siente pesada |
| `/cost` | Ver el consumo de la sesión | Para investigar un gasto |
| `/model` | Ver o cambiar el modelo | Al empezar una tarea |
| `/compact` | Resumir el historial y seguir | Tarea larga que aún no termina |
| `/clear` | Vaciar la conversación (no borra archivos) | Al cambiar de tarea o etapa, **después** de `/faro cerrar` |

## Reglas prácticas
1. **Una conversación por tarea o etapa**, no por proyecto. La memoria vive en `proyecto/` y está en GitHub.
2. **Cambia de conversación cuando cambia el objetivo**, no cada N mensajes.
3. **Modelo según dificultad:** el más liviano para consultas y cambios mecánicos; el intermedio para el desarrollo normal; el más potente para arquitectura y depuración difícil.
4. **Pide lecturas acotadas:** "solo el módulo X", "solo los errores".
5. **Planifica los cambios grandes y divídelos en etapas**: un plan aprobado sale más barato que rehacer, y cada etapa cabe en una conversación corta.
6. **Evita volcar logs y resultados gigantes** en la conversación.
7. **Analiza con un modelo potente y ejecuta con uno intermedio**: el plan queda escrito en la tarea, así que la ejecución puede hacerse en otra conversación con un modelo más barato.
8. **En una cadena** (`/faro cadena`) manda el criterio de `references/cadena.md` §2: el modelo y el esfuerzo más pequeños que hacen la tarea completamente bien, según su riesgo, y nunca el más liviano para código que se publica.

## Cuenta Pro
- El uso incluido en la suscripción y los créditos extra se descuentan de tu cuenta Claude.
- Si alguna vez aparecen cargos de API que no esperabas, revisa que no esté definida la variable `ANTHROPIC_API_KEY`: si existe, Claude Code puede facturar por API en lugar de usar la suscripción.
