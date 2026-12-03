# Reglas vigentes

| ID | Regla | Motivo | Prueba |
|---|---|---|---|
| R-001 | Nunca poner credenciales en el cliente ni en el repositorio: todo en variables de entorno de Netlify. | Seguridad; el código del cliente es público para quien abre la app. | revisión antes de cada commit; búsqueda de `postgres://` en `dist/` |
| R-002 | El contenido (capítulos, enemigos, técnicas, diálogos) va en JSON en `content/`; el motor no tiene datos de la historia escritos en el código. | Sumar sagas sin tocar el motor. | test que carga todo `content/` y valida su forma |
| R-004 | Textos del juego en español, con frases cortas y fáciles de leer para niños de 8 y 10 años. | Los jugadores son Agustín (8) y Marcel (10). | manual |
| R-005 | Pensado primero para teléfono: controles táctiles, botones grandes, se puede jugar sin conexión. | Se juega en el teléfono instalado como app. | prueba en vista móvil (Playwright) + manual en el teléfono |
| R-006 | Las decisiones creativas se presentan como 2 o 3 opciones simples para que elijan los niños. | Programamos con ellos al lado; el juego es de ellos. | — |
| R-007 | Cada sesión termina con algo jugable publicado en Netlify. | Avanzar en etapas pequeñas y probar en el teléfono. | manual |
| R-008 | Stack mínimo: Vite + JavaScript, sin frameworks pesados; cada dependencia nueva se justifica. | Simple de mantener y de entender. | — |
| R-009 | Se usan imágenes y sonidos propios (dibujos de los niños, formas, emojis) y también oficiales de la serie. El juego es privado: no se comercializa ni se publica el enlace. | Decisión de Felipe, que asume el riesgo (D-001). | — |

## Retiradas
| ID | Regla | Retirada | Reemplazada por |
|---|---|---|---|
| R-003 | Solo imágenes propias; nunca imágenes oficiales de la serie. | 2026-12-03 · uso privado familiar, Felipe asume el riesgo (D-001) | R-009 |
