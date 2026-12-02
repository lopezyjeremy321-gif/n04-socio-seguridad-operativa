"""Pruebas de N4: contraste de tokens, chequeo JS = Python, datos coherentes, palabras prohibidas y datos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from socio.datos import CALENDARIO, PLANES, PREGUNTAS, evaluar

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


# Pares texto/fondo de web/site.css (claro y oscuro), mínimo 4.5:1.
PARES = {"texto": ("#1b1f1d", "#f7f3ea"), "apagado": ("#4b514d", "#fffdf8"), "apagado en crema": ("#4b514d", "#f7f3ea"), "enlace": ("#2f5d54", "#f7f3ea"),
         "enlace en tarjeta": ("#2f5d54", "#fffdf8"), "acento": ("#a3412a", "#fffdf8"), "peligro": ("#a3201a", "#fffdf8"),
         "héroe": ("#f6f1e6", "#16302b"), "héroe apagado": ("#cfe3d8", "#16302b"), "registro": ("#f3dcb4", "#16302b"), "mes": ("#f3dcb4", "#1f423b"),
         "casilla": ("#f6f1e6", "#1f423b"), "botón": ("#0e201c", "#f3dcb4"),
         "oscuro texto": ("#f1ede4", "#0f1513"), "oscuro tarjeta": ("#f1ede4", "#161e1b"), "oscuro apagado": ("#c6cec9", "#161e1b"), "oscuro enlace": ("#9fd4c2", "#0f1513"),
         "oscuro enlace tarjeta": ("#9fd4c2", "#161e1b"), "oscuro acento": ("#f0a585", "#161e1b"), "oscuro peligro": ("#ff9e96", "#161e1b"),
         "oscuro héroe": ("#f6f1e6", "#0e201c"), "oscuro casilla": ("#f6f1e6", "#1f423b")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Chequeo(unittest.TestCase):
    CASOS = [({}, 1), ({q["id"]: "si" for q in PREGUNTAS}, 12), ({"mfa": "si", "copias": "nose", "pagos": "no", "dmarc": "si"}, 25),
             ({q["id"]: "no" for q in PREGUNTAS}, 40), ({q["id"]: "nose" for q in PREGUNTAS}, 80), ({"plan": "si", "seguro": "si"}, 0)]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        planes = [{k: p[k] for k in ("id", "max_usuarios", "precio", "nombre")} for p in PLANES]
        js = (f"const N4=require({json.dumps(str(ROOT / 'web' / 'chequeo.js'))});const P={json.dumps(PREGUNTAS)};const L={json.dumps(planes)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(([r,u])=>N4.evaluar(P,L,r,u))))")
        out = json.loads(subprocess.run([node, "-e", js], capture_output=True, text=True, check=True).stdout)
        self.assertEqual(out, [evaluar(r, u) for r, u in self.CASOS])

    def test_reglas(self):
        todo_si = evaluar({q["id"]: "si" for q in PREGUNTAS}, 12)
        self.assertEqual((todo_si["puntos"], todo_si["riesgos"], todo_si["plan"]), (100, [], "estandar"))
        nada = evaluar({}, 5)
        self.assertEqual(nada["puntos"], 0)
        self.assertEqual(nada["riesgos"], ["mfa", "copias", "pagos"])          # los de más peso, en orden
        self.assertEqual(evaluar({}, 60)["plan"], "hablar")
        self.assertEqual(evaluar({"mfa": "nose"}, 3)["no_se"], ["mfa"])


class Datos(unittest.TestCase):
    def test_coherencia(self):
        self.assertEqual(len(CALENDARIO), 12)
        self.assertEqual(len(PREGUNTAS), 10)
        self.assertEqual([p["precio"] for p in PLANES], [500, 900, 1500])
        for q in PREGUNTAS:
            self.assertTrue(q["en"] and q["es"] and q["riesgo"]["en"] and q["riesgo"]["es"])

    def archivos(self):
        for base in ("negocio", "web", "scripts", "socio"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".json", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)

    def test_sin_titulo_vciso_como_oferta(self):
        """Sin CISSP/CISM no se usa «vCISO» como título del servicio; solo aparece para decir que no lo es."""
        for p in self.archivos():
            for linea in p.read_text(encoding="utf-8").splitlines():
                if "vCISO" in linea and "test_" not in p.name:
                    self.assertRegex(linea, r"(?i)\bno\b|not|don't|isn't|sin |NO usar", f"{p.name}: {linea[:90]}")


if __name__ == "__main__":
    unittest.main()
