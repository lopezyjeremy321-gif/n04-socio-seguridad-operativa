// Chequeo de 10 preguntas. Se calcula en el navegador: no se envía nada. Misma lógica que socio/datos.py (evaluar).
"use strict";
const N4 = {
  evaluar(preguntas, planes, respuestas, usuarios) {
    const total = preguntas.reduce((a, q) => a + q.peso, 0);
    const bien = preguntas.filter((q) => respuestas[q.id] === "si").reduce((a, q) => a + q.peso, 0);
    const fallos = preguntas.map((q, i) => [q, i]).filter(([q]) => respuestas[q.id] !== "si")
      .sort((a, b) => b[0].peso - a[0].peso || a[1] - b[1]).map(([q]) => q);
    const u = Math.max(1, Math.floor(Number(usuarios) || 1));
    const plan = (planes.find((p) => u <= p.max_usuarios) || { id: "hablar" }).id;
    return { puntos: Math.round((100 * bien) / total), riesgos: fallos.slice(0, 3).map((q) => q.id),
             no_se: preguntas.filter((q) => respuestas[q.id] === "nose").map((q) => q.id), plan };
  },
};
if (typeof module !== "undefined") module.exports = N4;

if (typeof document !== "undefined") {
  const f = document.getElementById("chequeo");
  if (f) {
    const lang = document.documentElement.lang === "es" ? "es" : "en";
    const datos = JSON.parse(document.getElementById("datos-chequeo").textContent);
    const out = document.getElementById("chequeo-out");
    const tx = datos.textos;
    f.addEventListener("submit", (ev) => {
      ev.preventDefault();
      const fd = new FormData(f);
      const resp = {};
      datos.preguntas.forEach((q) => { resp[q.id] = fd.get(q.id) || "nose"; });
      const r = N4.evaluar(datos.preguntas, datos.planes, resp, fd.get("usuarios"));
      out.textContent = "";
      const h = document.createElement("h3");
      h.textContent = tx.puntos.replace("{n}", r.puntos);
      out.appendChild(h);
      if (r.riesgos.length) {
        const p = document.createElement("p");
        p.textContent = tx.primero;
        out.appendChild(p);
        const ol = document.createElement("ol");
        r.riesgos.forEach((id) => {
          const q = datos.preguntas.find((x) => x.id === id);
          const li = document.createElement("li");
          li.textContent = q.riesgo[lang] + (r.no_se.includes(id) ? " " + tx.nose : "");
          ol.appendChild(li);
        });
        out.appendChild(ol);
      }
      const plan = datos.planes.find((p) => p.id === r.plan);
      const p2 = document.createElement("p");
      p2.textContent = plan ? tx.plan.replace("{plan}", plan.nombre[lang]).replace("{precio}", plan.precio.toLocaleString(lang === "es" ? "es-ES" : "en-US", { useGrouping: "always" })) : tx.hablar;
      out.appendChild(p2);
      const p3 = document.createElement("p");
      p3.textContent = tx.diag;
      out.appendChild(p3);
      out.focus();
    });
  }
}
