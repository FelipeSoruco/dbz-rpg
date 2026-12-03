# GitHub: sincronizar y subir

En este archivo, `<rama>` es siempre la **rama de memoria** del proyecto. Felipe autorizó commit y push directo a ella: la memoria siempre; el código después de su go. Usa salidas silenciosas (`-q`) y muestra solo errores.

## Rama de memoria

1. Léela de CLAUDE.md: `grep -m1 'Rama de memoria:' CLAUDE.md` (por ejemplo `**Rama de memoria:** prueba`).
2. **Si la línea no está** (la sesión pudo nacer en `main` antes de que la línea llegara ahí), búscala en las otras ramas:
   ```bash
   git fetch origin -q
   for r in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin | grep -v HEAD); do
     git cat-file -e "$r:proyecto/ESTADO.md" 2>/dev/null && \
     git show "$r:CLAUDE.md" 2>/dev/null | grep -m1 'Rama de memoria:' | sed "s|^|$r → |"
   done
   ```
   Si una o varias ramas declaran la misma rama de memoria, usa esa. Si declaran ramas distintas, pregunta a Felipe.
3. **Si no aparece en ninguna**, la rama de memoria es `main`.
4. **Cámbiate a ella** si no estás ahí:
   - Sin cambios locales: `git checkout -q <rama>` (si no existe localmente: `git checkout -q -b <rama> origin/<rama>`).
   - Con cambios locales sin subir: no los pierdas. Muéstralos en resumen y pregunta (llevarlos a la rama de memoria, guardarlos aparte con `git stash`, o descartarlos).
   - Después de cambiar, **vuelve a leer `proyecto/ESTADO.md` y `proyecto/REGLAS.md`**: los cargados al empezar la conversación venían de la otra rama.

## Sincronizar (al iniciar y antes de ejecutar)

```bash
git fetch origin <rama> -q
git status -sb | head -1                   # rama actual y si está atrasada o adelantada
git rev-list --count HEAD..origin/<rama>   # commits de la rama de memoria que no tengo
```

- **Atrasado y sin cambios locales:** `git pull --rebase -q origin <rama>`.
- **Con cambios locales sin commit** (por ejemplo, una sesión interrumpida en el PC): no los pises. Muéstralos en resumen (`git status -s`, `git diff --stat`) y pregunta a Felipe si se conservan (commit), se guardan aparte (`git stash`) o se descartan.
- **Rama con commits propios que no están en la rama de memoria** (trabajo que no se pudo subir antes): dilo y ofrece llevarlos (`git pull --rebase origin <rama>` y luego push a `<rama>`).
- **Si `<rama>` no es `main`**, revisa también `main`:
  ```bash
  git fetch origin main -q
  git rev-list --count origin/<rama>..origin/main   # commits de main que la rama de memoria no tiene
  ```
  Si es mayor que 0 (alguien fusionó o subió directo a `main`), avísalo en la primera línea de `iniciar` y ofrece traerlos (`git merge -q origin/main` en la rama de memoria), solo con go. Si hay conflictos, detente y explícalos.
- **No es un repositorio git o no tiene `origin`:** dilo una vez, trabaja igual con los archivos y ofrece crear el repositorio en GitHub (`gh repo create`), sin hacerlo sin permiso.

## Subir

```bash
git add <archivos tocados>        # nunca "git add -A" a ciegas
git diff --cached --name-only     # revisa: ¿hay .env, claves, tokens, archivos enormes?
git commit -q -m "<mensaje>"
git push -q origin HEAD:<rama>
```

Mensajes:
- Paso de ejecución: `T-012 paso 3/7: valida el correo en el formulario`
- Memoria: `memoria: T-012 decisiones registradas` · `memoria: cerrar sesión` · `memoria: T-012 hecha, prueba T-015`
- Código a medias al pausar: `WIP T-012 paso 4/7: <qué falta>` (solo si Felipe aceptó subirlo)

### Si el push falla
- **Rechazado porque la rama avanzó** (otra sesión o cuenta subió algo): `git pull --rebase -q origin <rama>` y reintenta una vez.
  - Si hay conflictos en archivos de memoria (TAREAS.md, ESTADO.md…): combina las dos versiones a mano conservando las filas de ambos lados; si dos tareas nuevas tomaron el mismo ID, renumera la tuya. Luego `git rebase --continue`.
  - Si hay conflictos en código: detente (`git rebase --abort`) y explícale a Felipe qué chocó antes de tocar nada.
- **Error de red:** reintenta hasta 3 veces con espera (2 s, 4 s, 8 s).
- **Sin permiso para la rama de memoria** (la cuenta no tiene escritura, la rama está protegida, o el entorno solo permite subir a la rama de la sesión, como puede pasar en Claude Code web):
  1. Sube a la rama actual: `git push -q -u origin HEAD`.
  2. En ESTADO.md, línea **Rama del trabajo**, anota esa rama.
  3. Dile a Felipe en una línea: "No pude subir a `<rama>`; quedó en la rama `<rama actual>`. Para llevarlo: crea un pull request hacia `<rama>` en GitHub y fusiónalo, o dime y lo creo con `gh pr create --base <rama>`."
  4. En la siguiente sesión, `iniciar` lo detectará (§Sincronizar) y ofrecerá llevarlo a la rama de memoria.

## Fusionar a `main` (solo si la rama de memoria no es `main`)

Nunca automático. Solo cuando Felipe da el go explícito para pasar a `main` lo probado:
```bash
gh pr create --base main --head <rama> --title "<resumen>" --body "<tareas incluidas: T-…; pruebas hechas: T-…>"
```
Felipe revisa y fusiona en GitHub (o pide que lo fusiones con `gh pr merge`). Antes, recuérdale en una línea si hay tareas de prueba abiertas sobre lo que se va a pasar.

## Claude Code web

Cada sesión parte de una copia nueva del repositorio, en la **rama por defecto** (normalmente `main`), y suele trabajar en una rama propia (`claude/...`). Por eso, antes de leer o escribir la memoria, cámbiate a la rama de memoria (§Rama de memoria) y sube con `git push origin HEAD:<rama>`. Si el entorno lo rechaza, aplica "Sin permiso para la rama de memoria".

Si la rama de memoria no es `main`, Felipe puede poner esa rama como **rama por defecto** en GitHub (Settings → General → Default branch). Así las sesiones nacen directamente en ella y no hay que cambiarse ni releer ESTADO.md. Es su decisión, por proyecto: cambia también la rama que GitHub propone por defecto para los pull requests.

## Despliegues de pago

Si alguna rama que recibe la memoria publica en un servicio que cobra por publicación, conviene que ese servicio **no publique cuando un commit solo cambia la memoria**. Propónlo como tarea (con su análisis y el go de Felipe); nunca lo apliques por tu cuenta.

Netlify, en `netlify.toml`:
```toml
[build]
  ignore = "git diff --quiet $CACHED_COMMIT_REF $COMMIT_REF -- . ':(exclude)proyecto/' ':(exclude).claude/' ':(exclude)CLAUDE.md'"
```
Si solo cambiaron esos archivos, el comando termina sin diferencias y Netlify salta la publicación. Otros servicios (Vercel: "Ignored Build Step"; Cloudflare Pages: reglas de rutas de compilación) tienen opciones equivalentes: búscalas en su documentación antes de proponer.

## Nunca
- `git push --force` a `main` ni a la rama de memoria.
- Subir a `main` si la rama de memoria es otra.
- Borrar ramas, reescribir el historial publicado o descartar cambios de Felipe sin preguntar.
- Subir secretos. Si detectas uno ya subido, avisa a Felipe de inmediato: hay que cambiar esa clave, no basta con borrarla del repositorio.
