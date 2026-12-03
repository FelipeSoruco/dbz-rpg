#!/usr/bin/env python3
"""Pruebas de tiempo.py y de la forma de la skill. Uso: python3 test_tiempo.py (o -q)."""
import contextlib
import io
import os
import re
import subprocess
import sys
import tempfile
import unittest

AQUI = os.path.dirname(os.path.abspath(__file__))
SKILL = os.path.dirname(AQUI)
sys.path.insert(0, AQUI)
import tiempo  # noqa: E402


class RepoFalso:
    def __init__(self):
        self.dir = tempfile.mkdtemp(prefix="faro-tiempo-")
        self.git("init", "-q")
        self.git("config", "user.name", "Prueba")
        self.git("config", "user.email", "prueba@example.com")
        os.makedirs(os.path.join(self.dir, "proyecto/tareas"))

    def git(self, *args, fecha=None):
        env = dict(os.environ)
        if fecha:
            env["GIT_AUTHOR_DATE"] = env["GIT_COMMITTER_DATE"] = f"{fecha} +0000"
        subprocess.run(["git", "-C", self.dir, *args], check=True, env=env, capture_output=True)

    def tarea(self, tid, tiempo_lineas=(), nombre=None):
        ruta = os.path.join(self.dir, "proyecto/tareas", nombre or f"{tid}-prueba.md")
        texto = f"# {tid} · Tarea de prueba\n\n## Avance\n- algo\n"
        if tiempo_lineas:
            texto += "\n## Tiempo\n" + "".join(f"- {l}\n" for l in tiempo_lineas)
        with open(ruta, "w") as f:
            f.write(texto)
        return ruta

    def commit(self, mensaje, fecha, archivo="otro.txt"):
        ruta = os.path.join(self.dir, archivo)
        os.makedirs(os.path.dirname(ruta), exist_ok=True)
        with open(ruta, "a") as f:
            f.write(fecha + "\n")
        self.git("add", archivo)
        self.git("commit", "-q", "-m", mensaje, fecha=fecha)

    def correr(self, tid, *extra):
        salida = io.StringIO()
        with contextlib.redirect_stdout(salida):
            codigo = tiempo.main([tid, "--repo", self.dir, *extra])
        return codigo, salida.getvalue()


def total(texto):
    m = re.search(r"total (?:(\d+) h )?(\d+) min", texto)
    return int(m.group(1) or 0) * 60 + int(m.group(2))


def n_sesiones(texto):
    return int(re.search(r"· (\d+) sesi", texto).group(1))


class Tiempo(unittest.TestCase):
    def test_pausa_de_31_min_corta(self):
        r = RepoFalso()
        r.commit("T-001 paso 1/3: a", "2026-11-21T10:00:00")
        r.commit("T-001 paso 2/3: b", "2026-11-21T10:20:00")
        r.commit("T-001 paso 3/3: c", "2026-11-21T10:51:00")  # 31 min después
        _, out = r.correr("T-001")
        self.assertEqual(n_sesiones(out), 2)
        self.assertEqual(total(out), 20)

    def test_pausa_de_30_min_no_corta(self):
        r = RepoFalso()
        r.commit("T-001 paso 1/2: a", "2026-11-21T10:00:00")
        r.commit("T-001 paso 2/2: b", "2026-11-21T10:30:00")
        _, out = r.correr("T-001")
        self.assertEqual(n_sesiones(out), 1)
        self.assertEqual(total(out), 30)

    def test_sesion_sin_commits_cuenta_de_inicio_a_fin(self):
        r = RepoFalso()
        r.tarea("T-002", ["inicio 2026-11-21 09:00 UTC", "fin 2026-11-21 09:25 UTC"], )
        _, out = r.correr("T-002")
        self.assertEqual(total(out), 25)

    def test_sin_fin_cuenta_hasta_el_ultimo_commit(self):
        r = RepoFalso()
        r.tarea("T-003", ["inicio 2026-11-21 09:00 UTC"])
        r.commit("T-003 paso 1/2: a", "2026-11-21T09:20:00")
        r.commit("T-003 paso 2/2: b", "2026-11-21T09:45:00")
        _, out = r.correr("T-003")
        self.assertEqual(total(out), 45)
        self.assertIn("sin «fin»", out)

    def test_sesion_sin_commits_con_pausa_larga_no_cuenta_el_hueco(self):
        r = RepoFalso()
        r.tarea("T-010", ["inicio 2026-11-21 09:00 UTC", "fin 2026-11-21 10:30 UTC"])
        _, out = r.correr("T-010")
        self.assertEqual(n_sesiones(out), 2)
        self.assertEqual(total(out), 0)
        self.assertIn("un solo momento", out)

    def test_inicio_abre_sesion_nueva_sin_contar_el_hueco(self):
        r = RepoFalso()
        r.tarea("T-004", ["inicio 2026-11-21 09:00 UTC", "fin 2026-11-21 09:10 UTC",
                          "inicio 2026-11-21 09:15 UTC", "fin 2026-11-21 09:35 UTC"])
        _, out = r.correr("T-004")
        self.assertEqual(n_sesiones(out), 2)
        self.assertEqual(total(out), 30)

    def test_commit_de_cierre_tras_el_fin_cuenta(self):
        r = RepoFalso()
        ruta = r.tarea("T-005", ["inicio 2026-11-21 09:00 UTC", "fin 2026-11-21 09:30 UTC"])
        r.commit("faro cerrar", "2026-11-21T09:32:00", archivo=os.path.relpath(ruta, r.dir))
        _, out = r.correr("T-005")
        self.assertEqual(total(out), 32)

    def test_no_confunde_ids_parecidos(self):
        r = RepoFalso()
        r.commit("T-0060 otra tarea", "2026-11-21T08:00:00")
        r.commit("T-006 paso 1/1: a", "2026-11-21T10:00:00")
        r.commit("T-006: cierre", "2026-11-21T10:10:00")
        _, out = r.correr("T-006")
        self.assertIn("2 commits", out)
        self.assertEqual(total(out), 10)

    def test_marcas_fuera_de_la_seccion_tiempo_no_cuentan(self):
        r = RepoFalso()
        ruta = r.tarea("T-007", ["inicio 2026-11-21 09:00 UTC", "fin 2026-11-21 09:10 UTC"])
        with open(ruta) as f:
            texto = f.read()
        texto = texto.replace("## Avance\n- algo\n", "## Avance\n- inicio 2026-11-20 01:00 UTC\n")
        with open(ruta, "w") as f:
            f.write(texto)
        _, out = r.correr("T-007")
        self.assertEqual(n_sesiones(out), 1)
        self.assertEqual(total(out), 10)

    def test_tarea_archivada_y_fila_para_horas(self):
        r = RepoFalso()
        os.makedirs(os.path.join(r.dir, "proyecto/archivo/tareas"))
        ruta = os.path.join(r.dir, "proyecto/archivo/tareas/T-008-x.md")
        with open(ruta, "w") as f:
            f.write("# T-008 · Algo archivado\n\n## Tiempo\n- inicio 2026-11-21 09:00 UTC\n- fin 2026-11-21 09:30 UTC\n")
        _, out = r.correr("T-008", "--fila")
        self.assertIn("| 2026-11-21 | ≈0,5 (1 sesión; tiempo.py; Felipe corrige) | T-008: Algo archivado |", out)

    def test_sin_datos_y_id_invalido(self):
        r = RepoFalso()
        codigo, out = r.correr("T-009")
        self.assertEqual(codigo, 1)
        self.assertIn("sin marcas ni commits", out)
        with contextlib.redirect_stderr(io.StringIO()):
            self.assertEqual(tiempo.main(["hola", "--repo", r.dir]), 2)


class FormaDeLaSkill(unittest.TestCase):
    def setUp(self):
        with open(os.path.join(SKILL, "SKILL.md"), encoding="utf-8") as f:
            self.skill = f.read()

    def test_skill_bajo_20000_bytes(self):
        self.assertLessEqual(len(self.skill.encode("utf-8")), 20000)

    def test_referencias_existen_y_estan_en_la_tabla(self):
        tabla = self.skill.split("## 1. Principios")[0]
        for nombre in os.listdir(os.path.join(SKILL, "references")):
            self.assertIn(f"references/{nombre}", tabla, f"{nombre} no está en la tabla")
        for ref in set(re.findall(r"references/[a-z]+\.md", self.skill)):
            self.assertTrue(os.path.exists(os.path.join(SKILL, ref)), ref)

    def test_version_igual_al_changelog(self):
        v = re.search(r"^# Faro · v(\d+\.\d+\.\d+)", self.skill, re.M).group(1)
        with open(os.path.join(SKILL, "CHANGELOG.md"), encoding="utf-8") as f:
            ultima = re.search(r"^## v(\d+\.\d+\.\d+)", f.read(), re.M).group(1)
        self.assertEqual(v, ultima)


if __name__ == "__main__":
    unittest.main()
