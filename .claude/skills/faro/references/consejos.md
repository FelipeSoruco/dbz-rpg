# Consejos para todo proyecto: servicios, llaves y trampas conocidas

Se lee **antes de pedirle a Felipe un paso en una consola web** (Neon, Netlify, GitHub, Vercel, Supabase, Google Cloud, una pasarela de pago…), al ofrecer las llaves en `iniciar` o `preparar`, y al agregar un consejo (§6). Es general: aquí no van datos, nombres ni claves de ningún proyecto.

## 1. Principio: Claude con llave antes que Felipe con el ratón
Cada paso en una consola le cuesta tiempo a Felipe, sin agregar valor, y es donde más se equivoca uno (pegar una clave incompleta, el contexto equivocado, un pantallazo con una clave a la vista). Antes de escribirle pasos manuales:
1. ¿Lo hace la API del servicio? Casi todo botón de una consola tiene su llamada (variables, publicar, reintentar, registros, ramas, contraseñas, refrescar un esquema). Búscala en la referencia de la API.
2. ¿Hay una llave para Claude en este proyecto? Mira la línea `**Llaves de Claude:**` de CLAUDE.md y el entorno: los hosts con credencial que el entorno declara ya funcionan.
3. Si no hay llave: **ofrece primero la vía con llave** (§2), en 1–2 líneas, con lo que se ahorra. Si Felipe no quiere, recién entonces los pasos manuales: cortos, numerados y con la ruta exacta de menús.

## 2. Cómo dar el control a Claude sin exponer nada
- **Dónde se guarda:** en Claude Code web, con el formulario seguro (`request_credential`): la llave queda como secreto de red del entorno, el proxy la inyecta y Claude nunca ve el valor. En el PC, en una variable de entorno que Felipe pone fuera del repositorio. **Nunca** en el chat, en un archivo del repositorio ni en un pantallazo.
- **Alcance más chico que sirva:** una llave de proyecto antes que de organización; si el servicio no tiene alcances (p. ej. una llave personal que ve todo lo de la cuenta), el límite se pone por regla escrita.
- **Vencimiento:** 30 días si el servicio lo permite; anota la fecha y cuándo borrarla.
- **Nombre reconocible** («Claude <proyecto>»), para borrarla sin dudar.
- **Escríbelo como decisión** (D-NNN): qué servicio, qué alcance, qué puede hacer Claude, qué no (lo típico: producción, facturación, personas y otros proyectos solo con el go de Felipe para cada paso), vencimiento y quién la borra. Y una línea en CLAUDE.md: `**Llaves de Claude:** <servicio> (D-NNN, alcance, vence …)`.
- **Claves que genera Claude** (contraseñas de roles de la base, llaves de cifrado o de avisos): Claude las crea y las carga con la API, sin que pasen por nadie. Si no hay API, se entregan en un archivo de la sesión (nunca en el repositorio) y se borran después.

## 3. Por servicio
**Netlify** (API `api.netlify.com/api/v1`; llave en User settings → Applications → Personal access tokens, con vencimiento)
- La llave es de la persona y ve todos sus equipos y sitios: el límite (p. ej. «solo el contexto de ramas») va por regla.
- Con ella: variables por contexto (crear, cambiar, marcar secreta), publicar y reintentar, leer registros de construcción y de funciones.
- Las funciones toman las variables **al publicar**: tras cambiarlas, hay que republicar. Si el sitio ignora los commits que no tocan su carpeta base, el commit debe tocarla.
- Una variable secreta exige valor en todos los contextos: usa un valor largo y raro (`SIN-CONFIGURAR-PRODUCCION`), nunca una palabra común: el escáner de secretos busca ese valor en el código construido y una palabra corta lo hace fallar.
- Los valores secretos no se pueden volver a ver: al trasladar un sitio, se regeneran, no se copian.
- Planes gratis o personales: solo publican commits de autores reconocidos (miembros con la cuenta de Git vinculada) y no construyen repositorios privados de organizaciones. Con el autor por defecto de Claude sale «unrecognized Git contributor»: se configura `git config user.name/user.email` con la cuenta autorizada (su correo «noreply» de GitHub), solo con permiso de su dueño.

**Neon** (API `console.neon.tech/api/v2`; llave en la organización → API keys, mejor una de proyecto)
- Con ella: ramas (crear, restablecer), roles y contraseñas, puntos de conexión y configuración de la Data API.
- Al trasladar un proyecto a otra organización, los hosts y las conexiones no cambian.
- El plan gratis tiene una cuota mensual de cómputo que se agota sin aviso claro: tope de autoescalado bajo y suspensión por inactividad en las ramas que no son producción.
- Restablecer una rama desde su madre borra su configuración propia (marcas, dominios de autenticación, claves): ten la lista para reponerla.

**GitHub**
- En Claude Code web se usa la app de Claude y sus herramientas; al trasladar un repositorio hay que instalar la app donde quedó y reconectar. La dirección vieja redirige, pero las menciones en documentos y configuraciones hay que cambiarlas.
- En un repositorio personal, solo su dueño ve y cambia los secretos de Actions; un colaborador, aun con permiso Admin, no.

**La copia de Faro en el repositorio**
- Excluye `.claude` del revisor de estilo del proyecto (p. ej. ruff: `extend-exclude = [".claude"]` en `pyproject.toml`): los scripts de la skill traen su propio estilo y no se corrigen allí, porque la copia debe quedar idéntica a la de la cuenta.

## 4. Trampas al trasladar cuentas o armar producción
- **Antes de mover nada**, comprueba en cada servicio qué permite el plan de destino (miembros, repositorios privados, cuotas). La mitad de los imprevistos de un traslado son límites de plan.
- **Haz el traslado antes de armar producción:** después obliga a rehacer autenticación, variables y secretos.
- **Los secretos no viajan:** prepara la lista de cada clave, dónde vive y cómo se regenera. Al rotar una llave de cifrado, lo cifrado con la anterior queda ilegible para siempre: comprueba antes si hay datos cifrados. Al rotar una llave de avisos, las suscripciones existentes dejan de servir.
- **Una variable cargada no es una variable correcta:** compruébala con una prueba real (la función responde, el rol entra a la base).
- **Pantallazo con una clave a la vista = clave quemada:** se regenera.
- **Verificación en dos pasos en el teléfono de otra persona** bloquea trámites (p. ej. contraseñas de aplicación): coordina antes con quien lo tiene.
- Cuenta a nombre de la organización (correo propio, dueña la responsable, los demás como miembros con su propia cuenta); nadie comparte claves.

## 5. Lo que nunca
- Producción, facturación, personas u otros proyectos sin el go explícito de Felipe para ese paso.
- Escribir un valor secreto en el repositorio, la memoria, el chat o un registro.
- Debilitar una protección (un escáner de secretos, un control de acceso) para que algo pase: se busca la causa.

## 6. Agregar un consejo
Al cerrar una tarea (fase E) o la sesión (`cerrar`), si aprendimos algo que serviría en **otro** proyecto (una trampa de un servicio, un atajo con una API, un límite de plan), ofrécelo en una línea: «¿Agrego a los consejos de Faro: <idea en 10 palabras>?». Con el sí:
1. Escríbelo en la sección que corresponda: general, sin datos ni nombres del proyecto, sin claves, en 1–2 líneas.
2. Sube la versión menor de Faro (`v1.7.0` → `v1.7.1`) en SKILL.md y CHANGELOG (`- Consejo: <idea>`).
3. Commit y push (§6 de SKILL.md); al final de la sesión ofrece el zip para la cuenta (`references/preparar.md` §7 B).
