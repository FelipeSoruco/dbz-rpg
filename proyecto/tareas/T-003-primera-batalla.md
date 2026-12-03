# T-003 · Etapa 2: primera batalla Goku contra el dinosaurio, con experiencia y nivel

**Tipo:** desarrollo · **Estado:** planificada
**Depende de:** T-002 · **Dueño:** Claude
**Origen:** primera sesión, 2026-12-03 (roadmap, Etapa 2 y capítulo 1: montaña Paoz)

## Objetivo
Combate por turnos en la montaña Paoz: Goku contra un dinosaurio. Vida y ki; acciones Golpe (sin ki), Cargar ki y Kamehameha con barra de timing (soltar en la zona dorada = crítico; pasarse lo desperdicia). Al ganar, experiencia y subida de nivel (más vida, ki y fuerza), guardadas en Neon por perfil.

## Impacto
- Toca: `src/engine/` (reglas puras, con tests), `src/screens/battle.js`, `content/` (Goku, técnicas, dinosaurio, capítulo 1).
- Preguntas creativas: Q-002 (dinosaurio), Q-003 (color del Kamehameha).
- ⚠️ Choques: ninguno.

## Decisiones
- Sin decisiones técnicas propias: usa las de T-002. Valores de daño y experiencia: los ajusta Claude y se prueban jugando.
