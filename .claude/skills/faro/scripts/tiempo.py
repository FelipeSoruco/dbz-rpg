#!/usr/bin/env python3
"""Tiempo de trabajo de una tarea de Faro.

Junta las marcas de `## Tiempo` del archivo de la tarea (`- inicio AAAA-MM-DD HH:MM UTC`,
`- fin …`) y la hora de los commits que la nombran (`T-NNN` en el mensaje) o tocan su
archivo. Ordena todo, corta en sesiones donde hay una pausa de más de `--pausa` minutos
(30 por omisión) y donde aparece un `inicio`, y suma cada sesión (del primer al último
momento). Una sesión sin commits cuenta de `inicio` a `fin` si no tiene pausas largas.
Solo lee git y el archivo de la tarea; no escribe nada.

Uso: python3 tiempo.py T-NNN [--pausa 30] [--archivo ruta] [--repo carpeta] [--fila]
"""
import argparse
import glob
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

MARCA = re.compile(
    r"^\s*[-*]\s*(inicio|fin)\s+(\d{4}-\d{2}-\d{2})[ T](\d{1,2}:\d{2})(?::\d{2})?\s*(?:UTC|Z)?\b",
    re.IGNORECASE,
)


def buscar_archivo(repo, tarea):
    for patron in (f"proyecto/tareas/{tarea}-*.md", f"proyecto/tareas/{tarea}.md",
                   f"proyecto/archivo/tareas/{tarea}-*.md", f"proyecto/archivo/tareas/{tarea}.md"):
        hallados = sorted(glob.glob(os.path.join(repo, patron)))
        if hallados:
            return hallados[0]
    return None


def leer_marcas(texto):
    """Marcas de la sección `## Tiempo` (si no hay sección, de todo el archivo)."""
    m = re.search(r"^## Tiempo\s*$(.*?)(?=^## |\Z)", texto, re.M | re.S)
    zona = m.group(1) if m else texto
    marcas = []
    for linea in zona.splitlines():
        r = MARCA.match(linea)
        if r:
            t = datetime.strptime(f"{r.group(2)} {r.group(3)}", "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
            marcas.append((t, r.group(1).lower(), ""))
    return marcas


def git_log(repo, args):
    r = subprocess.run(["git", "-C", repo, "log", "HEAD", "--format=%at%x09%s", *args],
                       capture_output=True, text=True)
    if r.returncode != 0:
        return []
    salida = []
    for linea in r.stdout.splitlines():
        segundos, _, asunto = linea.partition("\t")
        if segundos.isdigit():
            salida.append((int(segundos), asunto))
    return salida


def leer_commits(repo, tarea, archivo):
    vistos = set()
    commits = []
    rutas = []
    if archivo:
        nombre = os.path.basename(archivo)
        rutas = [f"proyecto/tareas/{nombre}", f"proyecto/archivo/tareas/{nombre}"]
    fuentes = git_log(repo, ["-E", f"--grep={re.escape(tarea)}([^0-9]|$)"])
    if rutas:
        fuentes += git_log(repo, ["--", *rutas])
    for segundos, asunto in fuentes:
        clave = (segundos, asunto)  # el mismo commit copiado en dos ramas cuenta una vez
        if clave in vistos:
            continue
        vistos.add(clave)
        t = datetime.fromtimestamp(segundos, tz=timezone.utc)
        commits.append((t, "commit", asunto))
    return commits


def sesiones(eventos, pausa_min):
    eventos = sorted(eventos, key=lambda e: (e[0], e[1] != "inicio"))
    grupos = []
    for ev in eventos:
        nueva = (not grupos
                 or ev[1] == "inicio"
                 or (ev[0] - grupos[-1][-1][0]).total_seconds() > pausa_min * 60)
        if nueva:
            grupos.append([ev])
        else:
            grupos[-1].append(ev)
    return grupos


def minutos(grupo):
    return round((grupo[-1][0] - grupo[0][0]).total_seconds() / 60)


def horas_texto(m):
    return f"{m / 60:.1f}".replace(".", ",")


def duracion_texto(m):
    h, mm = divmod(m, 60)
    return f"{h} h {mm} min" if h else f"{mm} min"


def main(argv=None):
    p = argparse.ArgumentParser(description="Tiempo de trabajo de una tarea de Faro")
    p.add_argument("tarea", help="ID de la tarea, p. ej. T-042")
    p.add_argument("--pausa", type=int, default=30, help="minutos sin actividad que cortan una sesión (30)")
    p.add_argument("--archivo", help="archivo de la tarea (si no, se busca en proyecto/)")
    p.add_argument("--repo", default=".", help="carpeta del repositorio")
    p.add_argument("--fila", action="store_true", help="imprime además la fila para proyecto/HORAS.md")
    a = p.parse_args(argv)

    tarea = a.tarea.upper()
    if not re.fullmatch(r"T-\d+", tarea):
        print(f"ID inválido: {a.tarea} (se espera T-NNN)", file=sys.stderr)
        return 2
    repo = os.path.abspath(a.repo)
    raiz = subprocess.run(["git", "-C", repo, "rev-parse", "--show-toplevel"], capture_output=True, text=True)
    if raiz.returncode == 0:
        repo = raiz.stdout.strip()
    archivo = a.archivo or buscar_archivo(repo, tarea)
    texto = ""
    if archivo and os.path.exists(archivo):
        with open(archivo, encoding="utf-8") as f:
            texto = f.read()
    titulo = ""
    m = re.match(r"#\s*T-\d+\s*·\s*(.+)", texto)
    if m:
        titulo = m.group(1).strip()

    marcas = leer_marcas(texto)
    commits = leer_commits(repo, tarea, archivo)
    eventos = marcas + commits
    if not eventos:
        print(f"{tarea}: sin marcas ni commits; no hay tiempo que calcular.")
        return 1

    grupos = sesiones(eventos, a.pausa)
    total = sum(minutos(g) for g in grupos)
    n = len(grupos)
    print(f"{tarea} · {n} {'sesión' if n == 1 else 'sesiones'} · total {duracion_texto(total)} (≈{horas_texto(total)} h)")
    for g in grupos:
        nc = sum(1 for e in g if e[1] == "commit")
        tipos = {e[1] for e in g}
        notas = []
        if "fin" not in tipos:
            notas.append("sin «fin»: hasta el último momento")
        if len(g) == 1:
            notas.append("un solo momento: 0 min")
        nota = f" ({'; '.join(notas)})" if notas else ""
        print(f"  {g[0][0]:%Y-%m-%d %H:%M} → {g[-1][0]:%H:%M} UTC · {duracion_texto(minutos(g))}"
              f" · {nc} commit{'s' if nc != 1 else ''}{nota}")
    print(f"Fuentes: {len(marcas)} marcas, {len(commits)} commits · pausa de corte: {a.pausa} min")
    if a.fila:
        fecha = max(e[0] for e in eventos).strftime("%Y-%m-%d")
        ses = f"{n} sesión" if n == 1 else f"{n} sesiones"
        print(f"| {fecha} | ≈{horas_texto(total)} ({ses}; tiempo.py; Felipe corrige) | {tarea}: {titulo} |")
    return 0


if __name__ == "__main__":
    sys.exit(main())
