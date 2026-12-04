"""Verificación de N4: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro (también con el resultado del chequeo
visible); móvil sin scroll horizontal; el chequeo usado de verdad (se marcan respuestas y se lee el resultado); el calendario
de 12 meses; plantillas y PDF servidos. Salida: verificacion/sitio.json y verificacion/resultados.json"""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from socio.datos import PREGUNTAS, evaluar  # noqa: E402
TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/security-retainer/", "/es/socio-seguridad/", "/security-diagnostic/", "/es/diagnostico-seguridad/")
# Un caso: MFA no, copias no sé, pagos no, el resto sí; 18 usuarios → riesgos mfa, copias, pagos; plan Estándar
CASO = {"mfa": "no", "copias": "nose", "pagos": "no"}


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def responder(pg, usuarios=18):
    if not pg.locator("#chequeo").count():   # páginas sin el chequeo (p. ej. /security-diagnostic/)
        return
    for fs in pg.locator("fieldset").all():
        nombre = fs.locator("input").first.get_attribute("name")
        fs.locator(f'input[value="{CASO.get(nombre, "si")}"]').check()
    pg.fill("#usuarios", str(usuarios))
    pg.click("#chequeo button")
    pg.wait_for_selector("#chequeo-out h3")


def main():
    s = ThreadingHTTPServer(("127.0.0.1", 4470), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = "http://127.0.0.1:4470"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            pg.on("pageerror", lambda e: errores.append(str(e)))
            pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
            for path in PAGINAS:
                pg.goto(base + path)
                responder(pg)
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + "/es/socio-seguridad/")
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        chequeo = {}
        for lang, path in (("en", PAGINAS[0]), ("es", PAGINAS[1])):
            pg.goto(base + path)
            responder(pg)
            chequeo[lang] = {"titulo": pg.inner_text("#chequeo-out h3"), "riesgos": pg.locator("#chequeo-out li").count(), "texto": pg.inner_text("#chequeo-out")}
        pg.locator("#chequeo-out").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "chequeo.png"))
        meses = pg.locator(".anio li").count()
        etiquetas = pg.eval_on_selector_all(".opc label", "ls => ls.map(l => l.textContent.trim())")
        archivos = {}
        for f in ("/plantillas/INFORME-MENSUAL.md", "/plantillas/POLITICAS.md", "/plantillas/PLAN-INCIDENTES.md", "/plantillas/REGISTRO-RESTAURACION.csv", "/plantillas/GUIA-VERIFICACION-PAGOS.md", "/resumen-en.pdf", "/resumen-es.pdf"):
            r = pg.request.get(base + f)
            archivos[f] = r.status == 200 and len(r.body()) > 200
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            responder(pg)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out.update({"chequeo": chequeo, "meses_en_calendario": meses, "etiquetas": sorted(set(etiquetas)), "archivos": archivos, "errores_js": errores})
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")

    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    es = chequeo["es"]["texto"]
    esperado = evaluar({q["id"]: CASO.get(q["id"], "si") for q in PREGUNTAS}, 18)   # el mismo cálculo en Python
    res = {"fecha": "2026-12-02",
           "chequeo_caso": {"respuestas": "MFA no, copias no sé, pagos no, resto sí; 18 usuarios", "titulo_es": chequeo["es"]["titulo"], "riesgos_mostrados": chequeo["es"]["riesgos"]},
           "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": len(errores),
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "chequeo_puntua_y_ordena": chequeo["es"]["titulo"] == f'Su puntuación: {esperado["puntos"]} de 100' and chequeo["es"]["riesgos"] == len(esperado["riesgos"]) and "Hamilton" in es,
        "chequeo_sugiere_plan_correcto": "Estándar, US$900" in es and "Standard, US$900" in chequeo["en"]["texto"],
        "chequeo_avisa_no_se": "No lo sabía" in es,
        "calendario_12_meses": meses == 12, "etiquetas_si_no_nose": sorted(set(etiquetas)) == ["No", "No sé", "Sí"], "plantillas_y_pdf_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"],
    }
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print(json.dumps(out["axe"], ensure_ascii=False))


if __name__ == "__main__":
    main()
