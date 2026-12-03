# `/faro preparar`: instalación y migración no destructiva

Sirve para tres casos de instalación (§1–§6): proyecto sin memoria, proyecto con un CLAUDE.md antiguo, o proyecto con el método anterior `metodo-feli` (ESTADO.md, REGLAS.md, DECISIONES.md y PENDIENTES.md en la raíz, `docs/propuestas/`, `docs/sesiones/`). Y para actualizar la copia de Faro de un proyecto que ya lo usa (§7).

## 1. Inspeccionar sin gastar de más
- Sincroniza (`references/git.md`). Si hay cambios sin subir, resuélvelo antes.
- Lista la raíz, `docs/` y `.claude/`. Mide los documentos con `wc -l` antes de abrirlos.
- Lee entero el CLAUDE.md actual (contiene reglas). Busca respaldos anteriores (`find . -name 'CLAUDE.antes*' -not -path './.git/*'`): son **históricos**, no se inventarían como reglas vigentes (sus reglas ya se migraron en su momento), solo se mueven al archivo. De la versión 1, lee REGLAS.md y las filas abiertas de PENDIENTES.md; de DECISIONES.md, solo cuenta las entradas (`grep -c '^## D-'`).
- De `docs/propuestas/`, busca las que no estén en estado `aplicada`.

## 2. Inventariar
- **Reglas:** numera cada regla o instrucción del CLAUDE.md antiguo y de REGLAS.md: `antigua #n → destino` (CLAUDE.md, REGLAS.md con ID, DECISIONES.md, o "duplicado de #m"). Marca las contradicciones; no las resuelvas tú.
- **Pendientes (`metodo-feli`):** cada fila abierta de PENDIENTES.md pasa a:
  - una tarea `T-NNN` (si es trabajo por hacer), con `Origen: P-xxx`;
  - una pregunta `Q-NNN` (si es una pregunta o una decisión por tomar);
  - una tarea `prueba` (si es algo por probar);
  - una tarea `gestión` (si es algo que hace una persona fuera del código: trámite, cuenta, consola, revisión).
  Las filas cerradas van a `proyecto/archivo/TAREAS-cerradas.md`, conservando su ID original.
- **Propuestas en curso (`metodo-feli`):** cada una se convierte en una tarea con sus decisiones ya registradas y el estado que corresponda (`analizada`, `planificada`…).
- **Tareas o pruebas olvidadas:** busca en las bitácoras recientes (`docs/sesiones/`, solo las secciones "Pruebas" y "Pendientes") cosas que no se probaron o quedaron sin hacer, y propónlas como tareas.
- **Plataforma:** si el proyecto no la declara, asume PC y pregunta una sola vez si también debe funcionar en móvil.

## 3. Proponer y esperar
Muestra en corto:
- La estructura final (`proyecto/…`, `.claude/skills/faro/`, CLAUDE.md nuevo).
- El inventario: "N reglas → destino", "N pendientes → X tareas, Y preguntas, Z pruebas", "N propuestas en curso → tareas".
- Lo que **no** cambia (código, documentos que siguen igual).
- Las contradicciones o dudas encontradas.
- **Una pregunta única: la rama de memoria.** Antes, detecta los candidatos: ramas remotas activas con commits que `main` no tiene (`git for-each-ref --sort=-committerdate refs/remotes/origin`, `git rev-list --count origin/main..origin/<r>`) y archivos de despliegue (`netlify.toml`, `vercel.json`, `.github/workflows/`). Pregunta:
  > **Rama de memoria:** ¿a qué rama subo la memoria y el código aprobado?
  > A) `main` · B) `<rama de pruebas detectada>`
  > ⭐ Recomiendo `main`, salvo que publicar `main` cueste dinero (por ejemplo, un despliegue automático de pago) o que `main` solo deba recibir código ya probado: en ese caso, la rama de pruebas. A `main` solo se pasará con pull request y tu go.
  Si el proyecto ya tiene la línea `**Rama de memoria:**`, muéstrala y pregunta solo si sigue vigente.
- **Llaves de Claude** (si el proyecto usa servicios con consola web: base de datos, publicación, pagos; detéctalos por `netlify.toml`, `vercel.json`, conexiones en la configuración, scripts): ofrece dejar ahora una llave de la API por servicio para que Claude haga esos pasos en vez de Felipe (`references/consejos.md` §1–§3). La respuesta, sí o no, va a la línea `**Llaves de Claude:**` de CLAUDE.md; las aceptadas, como decisión.
Espera la aprobación explícita de Felipe.

## 4. Aplicar
1. **Respaldos:** si existe el respaldo que creó `metodo-feli` (normalmente `docs/CLAUDE.antes-metodo-feli.md`), muévelo con `git mv` a `proyecto/archivo/CLAUDE.antes-metodo-feli.md`. Luego copia el CLAUDE.md actual a `proyecto/archivo/CLAUDE.antes-faro.md`. Así quedan los dos, y el nombre de cada uno dice antes de qué método se hizo.
2. **Instala la skill en el repositorio:** copia la carpeta completa de esta skill (la carpeta que contiene este SKILL.md, indicada como directorio base al cargarla) a `.claude/skills/faro/`. Si ya existe una copia, compara la línea `# Faro · vX` y actualízala solo si esta es más nueva (dilo).
3. Crea `proyecto/` con los archivos según `references/plantillas.md`. Si venía de `metodo-feli`, usa `git mv` para mover REGLAS.md y DECISIONES.md a `proyecto/` (conserva el historial) y luego ajusta el formato si hace falta. Mueve `docs/propuestas/` y `docs/sesiones/` a `proyecto/archivo/`.
4. Convierte PENDIENTES.md según el inventario y luego muévelo a `proyecto/archivo/PENDIENTES-metodo-feli.md` (no lo borres).
5. Escribe el CLAUDE.md nuevo (con la línea `**Rama de memoria:** <rama>`, `@proyecto/ESTADO.md` y `@proyecto/REGLAS.md`) y ESTADO.md. Trabaja y sube en la rama de memoria (cámbiate a ella antes de aplicar, `references/git.md`).
6. No borres ningún documento existente. Si alguno queda obsoleto, propone qué hacer con él.
7. **Nunca sobrescribas un archivo.** Antes de crear o mover cualquier archivo, comprueba que el destino no exista. Si existe, no lo pises: usa un nombre con sufijo (`-2`, `-3`) y menciónalo en el inventario.

## 5. Verificar
- Cada regla antigua tiene un destino: "N reglas antiguas → N ubicadas (X fusionadas como duplicados)".
- Cada pendiente abierto tiene una tarea, una pregunta o una prueba: "N pendientes → N convertidos".
- CLAUDE.md contiene la línea `**Rama de memoria:**`, `@proyecto/ESTADO.md` y `@proyecto/REGLAS.md`, y esos archivos existen.
- `.claude/skills/faro/SKILL.md` existe.
- CLAUDE.md tiene la línea `**Llaves de Claude:**` si el proyecto usa servicios con consola web.
- Puesta a punto (§8): reporte mostrado; recortes del proyecto solo con go.

## 6. Subir y terminar
Commit `memoria: instala Faro` y push a la rama de memoria (`references/git.md`). Si la rama de memoria no es `main`: `main` recibirá la instalación con la próxima fusión, y mientras tanto `iniciar` encuentra la rama de memoria buscándola en las ramas remotas. Si el proyecto publica en un servicio de pago, menciona en una línea la opción de no publicar cuando solo cambia la memoria (`references/git.md`, "Despliegues de pago") y ofrece crearla como tarea. Termina con un resumen corto, el recuento de la verificación y: "Abre una conversación nueva y escribe `/faro`".

## 7. Actualizar Faro (aviso 🔄 de `iniciar`)

Hay dos copias posibles: la del repositorio (`.claude/skills/faro/`) y la de la cuenta de Felipe (`~/.claude/skills/faro/`, o en Claude Code web `~/.claude/skills/<carpeta>/<id>/faro/`). **Cuando el repositorio tiene copia, Claude Code carga esa** aunque la de la cuenta sea más nueva; por eso se comparan.

**A · La de la cuenta es más nueva → actualizar el repositorio** (solo con go)
1. Muestra en ≤5 líneas qué cambia: las entradas del CHANGELOG de la cuenta posteriores a la versión del repo.
2. Con go, copia **solo la carpeta `faro`** de la cuenta sobre la del repo, sin dejar archivos viejos: `rsync -a --delete <cuenta>/faro/ .claude/skills/faro/` (si no hay `rsync`: borra `.claude/skills/faro/` y copia la carpeta con `cp -r`). Nada fuera de esa carpeta.
3. Haz la puesta a punto del proyecto (§8).
4. Commit `Faro vX → vY` y push a la rama de memoria. Dile a Felipe que la versión nueva rige desde la **próxima** conversación (esta ya cargó la vieja).

**B · La del repositorio es más nueva → subirla a la cuenta**
1. Prepara el zip con la carpeta `faro` en su raíz: `cd .claude/skills && zip -qr <carpeta temporal>/faro-vX.Y.Z.zip faro`. En Claude Code web, en el directorio temporal de la sesión, y envíaselo a Felipe; en el PC, fuera del repositorio. No lo subas al repositorio.
2. Dile en una línea cómo subirlo: claude.ai → Ajustes → Capacidades → Skills → subir el .zip (reemplaza la versión anterior).
3. Si Felipe no lo sube ahora, deja la línea «Subir Faro vX.Y.Z (.zip) a la cuenta» en «Lo que Felipe debe hacer» de ESTADO.md.

Casos límite: `v1.3` = `v1.3.0`; sin copia en la cuenta, o una sola copia, no se avisa; si hay varias en la cuenta, cuenta la de versión mayor; una versión ilegible se trata como «no se sabe» y no se ofrece nada.

## 8. Puesta a punto con reporte de ganancia

Cada vez que Faro se instala (§1–§6) o se actualiza en un proyecto (§7 A). Objetivo: que el proyecto también gaste menos, no solo la skill, y que Felipe vea cuánto se gana.

1. **Mide sin cambiar nada** (`wc -c`; tokens ≈ bytes ÷ 4):
   - `.claude/skills/faro/SKILL.md` antes (la versión anterior, `git show HEAD:<ruta> | wc -c`; 0 si no había) y después;
   - `proyecto/ESTADO.md`, `proyecto/PREGUNTAS.md`, `CLAUDE.md`, `proyecto/REGLAS.md`;
   - la salida del comando de pruebas de CLAUDE.md (`<comando> 2>&1 | wc -c`). Si la batería tarda más de ~5 min o necesita algo que el entorno no tiene, no la corras: mira si el comando es detallado (`-v`, `--verbose`) y estima.
2. **Propón los recortes del proyecto**, cada uno con su ganancia:
   - ESTADO.md de más de ~2 KB → rehacerlo según §5 de SKILL.md (una idea por línea; lo hecho y lo estable, fuera). Antes de quitar una línea, comprueba que esté escrita en otro lado (tarea, DECISIONES, CLAUDE.md); si no, muévela ahí.
   - PREGUNTAS.md con preguntas ya respondidas → moverlas a `proyecto/archivo/PREGUNTAS-respondidas.md`, sin borrar texto.
   - Comando de pruebas detallado en CLAUDE.md → su modo silencioso (solo resumen y fallos).
   - CLAUDE.md de más de ~60 líneas o REGLAS.md de más de ~80 → sugerir `revisar-reglas` o resumir (no se hace en la puesta a punto).
3. **Solo con go**, aplica los recortes aceptados en un commit aparte (`memoria: puesta a punto Faro vY`), separado del commit de la skill.
4. **Muestra el reporte:**

   | Archivo | Antes | Después | Ganancia | Cuándo se carga |
   |---|---|---|---|---|
   | SKILL.md | 27,6 KB | 19,8 KB | −28 % | en cada `/faro` |
   | ESTADO.md | … | … | … | en toda conversación |
   | Salida de las pruebas | … | … | … | cada vez que se corren |

   «Después» de un recorte no aceptado: «(propuesto)». Si no hay nada que recortar, dilo en una línea en vez de la tabla del proyecto.
