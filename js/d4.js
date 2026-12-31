/* ============================================================
   CONFIGURACIÓN · lo único que necesitas editar
   ============================================================ */
const CONFIG = {
  // Compra con Polar: el pago se abre sobre el sitio.
  checkout: "https://buy.polar.sh/polar_cl_whcDHK2vUrVFwJDrdAdMXPNLgvHJ8XazWONUk0xSvaQ",
  // Instaladores (último release publicado en domingo-descargas)
  descargaMac: "https://github.com/emiliosalmen/domingo-descargas/releases/latest/download/Domingo-mac.dmg",
  descargaWin: "https://github.com/emiliosalmen/domingo-descargas/releases/latest/download/Domingo-windows.exe",
  descargaClassic: "https://github.com/emiliosalmen/domingo-descargas/releases/download/v3.1.3/Domingo-mac.dmg",
  descargaClassicWin: "https://github.com/emiliosalmen/domingo-descargas/releases/download/v3.1.3/Domingo-windows.exe",
  precio: 499
};

/* Domingo de escritura: una consigna por semana, cambia cada domingo a las 00:00 de Monterrey. Al terminar la lista vuelve a empezar. */
const RETOS = {
  inicio: "2026-12-27",
  lista: [
    "Escribe la primera línea de la historia que nunca terminaste.",
    "Describe tu lugar para escribir en una sola frase.",
    "Escribe el peor primer renglón posible.",
    "Una frase que empiece igual que termina, pero que diga otra cosa.",
    "Escribe la escena que tu libro favorito se saltó.",
    "Un nombre que escuchaste esta semana. ¿Quién es?",
    "Lo último que alguien te dijo, como primera línea de un cuento.",
    "Describe un olor de tu infancia sin decir qué es.",
    "Escribe lo que tu personaje nunca le dijo a nadie.",
    "Una carta de cinco palabras a quien eras hace diez años."
  ]
};

(function () {
  const $ = s => document.querySelector(s), $$ = s => document.querySelectorAll(s);
  const R = document.documentElement.dataset.raiz || "";
  const pon = (s, f) => { const e = $(s); if (e) f(e); };

  /* Enlaces viejos del inicio, que siguen circulando en redes y en el aviso de la app */
  if (!R) {
    const M = { "#descargas": "precio/#descargas", "#descargar": "precio/#descargas", "#precio": "precio/", "#probar": "lite/", "#lite": "lite/",
      "#novedades": "novedades/", "#funciones": "funciones/", "#para-quien": "funciones/", "#estilos": "estudios/", "#domingo": "historia/",
      "#creador": "historia/#emilio", "#convocatoria": "historia/#convocatoria", "#preguntas": "preguntas/", "#contacto": "preguntas/#contacto" };
    if (M[location.hash]) location.replace(M[location.hash]);
  }

  /* Compra, Lite y descargas */
  $$("[data-cta]").forEach(a => { a.href = CONFIG.checkout; a.setAttribute("data-polar-checkout", ""); a.setAttribute("data-polar-checkout-theme", "light"); });
  $$("[data-lite]").forEach(a => { a.href = R + "probar/"; });
  [["#descarga-mac", CONFIG.descargaMac], ["#descarga-win", CONFIG.descargaWin], ["#descarga-classic", CONFIG.descargaClassic], ["#descarga-classic-win", CONFIG.descargaClassicWin]].forEach(([s, u]) => pon(s, a => { a.href = u; }));
  $$("[data-precio]").forEach(e => { e.textContent = CONFIG.precio; });
  pon("#anio", e => { e.textContent = new Date().getFullYear(); });

  /* Menú en pantallas angostas */
  const barra = $(".barra"), mb = barra && barra.querySelector(".menu-btn");
  if (mb) {
    const cierra = () => { barra.classList.remove("abierta"); mb.setAttribute("aria-expanded", "false"); };
    mb.addEventListener("click", e => { e.stopPropagation(); const a = barra.classList.toggle("abierta"); mb.setAttribute("aria-expanded", a); });
    document.addEventListener("click", e => { if (!barra.contains(e.target)) cierra(); });
    document.addEventListener("keydown", e => { if (e.key === "Escape") cierra(); });
    barra.querySelectorAll(".pestanas a").forEach(a => a.addEventListener("click", cierra));
  }

  /* Recorrido por las seis secciones (inicio) */
  const rec = $("#recorrido");
  if (rec) {
    const S = JSON.parse(rec.dataset.s), seg = rec.querySelector(".seg"), img = rec.querySelector("img"), ul = rec.querySelector("ul"), guia = rec.querySelector(".ver a");
    seg.innerHTML = S.map(s => `<button type="button">${s.n}</button>`).join("");
    const pinta = i => {
      const s = S[i];
      img.style.opacity = .35;
      const nueva = new Image(); nueva.src = R + "img/d4/" + s.img + ".webp";
      nueva.onload = () => { img.src = nueva.src; img.alt = s.alt; img.style.opacity = 1; };
      ul.innerHTML = s.h.map(([t, d]) => `<li><b>${t}</b><span>${d}</span></li>`).join("");
      guia.href = R + "funciones/#" + s.id; guia.textContent = "Ver todo " + s.n;
      seg.querySelectorAll("button").forEach((b, k) => b.setAttribute("aria-pressed", k === i));
    };
    seg.querySelectorAll("button").forEach((b, i) => b.addEventListener("click", () => pinta(i)));
    pinta(0);
  }

  /* Estudios: la banda se viste con el estudio elegido */
  $$(".vestir[data-e]").forEach(v => {
    const E = JSON.parse(v.dataset.e), dial = v.querySelector(".dial"), img = v.querySelector(".pant img");
    dial.innerHTML = E.map(e => `<button type="button" style="font-family:${e.fh};font-weight:${e.fhw}">${e.n}</button>`).join("");
    const pinta = i => {
      const e = E[i], s = v.style;
      s.setProperty("--v-bg", e.bg); s.setProperty("--v-cd", e.cd); s.setProperty("--v-ink", e.ink); s.setProperty("--v-ac", e.ac);
      s.setProperty("--v-fh", e.fh); s.setProperty("--v-fhw", e.fhw);
      img.src = R + "img/d4/e-" + e.id + ".webp"; img.alt = "Domingo en el estudio " + e.n;
      v.querySelector(".quien").innerHTML = `<b>${e.n}</b>, el estudio ${e.de}`;
      v.querySelector(".fil").textContent = e.fil;
      const l = v.querySelector(".ver-estudio"); if (l) l.href = R + "estudios/#" + e.id;
      dial.querySelectorAll("button").forEach((b, k) => b.setAttribute("aria-pressed", k === i));
    };
    dial.querySelectorAll("button").forEach((b, i) => b.addEventListener("click", () => pinta(i)));
    pinta(0);
  });

  /* Domingo de escritura */
  const hoyMty = () => {
    const p = new Intl.DateTimeFormat("en-CA", { timeZone: "America/Monterrey", year: "numeric", month: "2-digit", day: "2-digit" }).formatToParts(new Date());
    const g = t => (p.find(x => x.type === t) || {}).value; return g("year") + "-" + g("month") + "-" + g("day");
  };
  pon("#reto-consigna", c => {
    const DIA = 864e5, base = Date.parse(RETOS.inicio + "T00:00:00Z");
    let hoy = Date.parse(hoyMty() + "T00:00:00Z");
    const m = location.hash.match(/prueba-reto-(\d{4}-\d{2}-\d{2})/); if (m) hoy = Date.parse(m[1] + "T00:00:00Z");
    const sem = Math.floor((hoy - base) / (7 * DIA)), i = Math.max(0, sem) % RETOS.lista.length;
    c.textContent = RETOS.lista[i];
    pon("#reto-semana", e => { e.textContent = sem < 0 ? "Primer reto" : "Reto " + (sem + 1); });
    pon("#reto-fecha", e => { e.textContent = new Date(base + Math.max(0, sem) * 7 * DIA).toLocaleDateString("es-MX", { weekday: "long", day: "numeric", month: "long", timeZone: "UTC" }); });
  });

  /* Ventana de la versión nueva: solo en el inicio, una vez por visita */
  const d = $("#pop-nov");
  if (d && !R && window.DOMINGO_NOVEDADES && DOMINGO_NOVEDADES.activa) {
    d.querySelectorAll("[data-cerrar]").forEach(b => b.addEventListener("click", () => d.close()));
    d.addEventListener("click", e => { if (e.target === d) d.close(); });
    let visto = false; try { visto = sessionStorage.getItem("pop-nov-43") === "1"; } catch (e) {}
    if (!visto || location.hash === "#prueba-novedades") setTimeout(() => {
      if (document.querySelector("dialog[open]")) return;
      d.showModal(); try { sessionStorage.setItem("pop-nov-43", "1"); } catch (e) {}
    }, 1600);
  }

  /* Índice de Funciones: marca la sección a la vista */
  const sub = $$(".subnav a[href^='#']");
  if (sub.length && "IntersectionObserver" in window) {
    const io = new IntersectionObserver(es => es.forEach(e => {
      if (e.isIntersecting) sub.forEach(a => a.toggleAttribute("aria-current", a.getAttribute("href") === "#" + e.target.id));
    }), { rootMargin: "-45% 0px -50% 0px" });
    sub.forEach(a => { const s = $(a.getAttribute("href")); if (s) io.observe(s); });
  }
})();

/* Yoshi se asoma cuando te detienes: 45 segundos sin desplazar, mover el cursor, tocar ni teclear y su carro entra por la esquina.
   Al primer movimiento corre a esconderse. Cada vez tarda más en volver (45 s, 2 min, 5 min) y sale tres veces por visita como mucho.
   En el instructivo no sale, porque ahí se lee. Con movimiento reducido aparece sin animación. */
(function () {
  const R = document.documentElement.dataset.raiz || "", img = n => R + "img/d4/sp/" + n + ".png";
  const reducir = matchMedia("(prefers-reduced-motion: reduce)").matches, PAUSAS = [45000, 120000, 300000], DUERME = 30000, MAX = 3;
  if (/\/guia\//.test(location.pathname)) return;
  let salidas = 0; try { salidas = +sessionStorage.getItem("yoshi-salidas") || 0; } catch (e) {}
  const y = document.createElement("div");
  y.className = "yoshi-quieto"; y.setAttribute("aria-hidden", "true");
  y.innerHTML = `<img class="carro-y" src="${img("objetos-lugares-carro")}" alt=""><img class="gato" src="${img("yoshi-poses-sentado")}" alt=""><div class="nota-y">Yoshi solo sale cuando te detienes</div>`;
  document.body.appendChild(y);
  const gato = y.querySelector(".gato"), nota = y.querySelector(".nota-y");
  let t1 = 0, t2 = 0, t3 = 0, fuera = false, veces = 0;
  try { veces = +sessionStorage.getItem("yoshi-nota") || 0; } catch (e) {}
  function salir() {
    if (document.hidden || document.querySelector("dialog[open]")) return programar();
    fuera = true; salidas++; try { sessionStorage.setItem("yoshi-salidas", salidas); } catch (e) {}
    y.classList.remove("huye"); y.classList.add("llega");
    t2 = setTimeout(() => {
      y.classList.add("sale");
      if (veces < 2) { nota.classList.add("ver"); veces++; try { sessionStorage.setItem("yoshi-nota", veces); } catch (e) {} }
      t3 = setTimeout(() => { if (fuera) { gato.src = img("yoshi-poses-durmiendo"); gato.style.width = "56px"; nota.classList.remove("ver"); } }, DUERME);
    }, reducir ? 0 : 1100);
  }
  function esconder() {
    clearTimeout(t2); clearTimeout(t3); if (!fuera) return;
    fuera = false; gato.src = img("yoshi-poses-sentado"); gato.style.width = "";
    y.classList.add("huye"); y.classList.remove("sale"); nota.classList.remove("ver");
    setTimeout(() => { if (!fuera) y.classList.remove("llega", "huye"); }, reducir ? 0 : 700);
  }
  function programar() { clearTimeout(t1); if (salidas >= MAX) return; t1 = setTimeout(salir, PAUSAS[Math.min(salidas, PAUSAS.length - 1)]); }
  ["scroll", "pointermove", "pointerdown", "keydown", "touchstart", "wheel"].forEach(ev => addEventListener(ev, () => { esconder(); programar(); }, { passive: true }));
  programar();
  window.__yoshi = { salir, esconder };
})();

/* Domingo, Misi y Yoshi caminan en fila por el piso de la portada.
   Como en la app, los cuadros avanzan con la distancia: un ciclo de pasos cada 25 píxeles de arte.
   Escala de cada uno = zoom × escala de su animación (Misi 1.3, Domingo 0.9, Yoshi 0.7). */
(function () {
  const caja = document.querySelector(".caminan"); if (!caja) return;
  const R = document.documentElement.dataset.raiz || "";
  const A = { misi: { fw: 45, fh: 50, e: 1.3 }, domingo: { fw: 43, fh: 48, e: .9 }, yoshi: { fw: 44, fh: 51, e: .7 } };
  const cams = [...caja.querySelectorAll(".cam")];
  const quieto = matchMedia("(prefers-reduced-motion: reduce)").matches;
  let Z = 2, filas = [], largo = 0, x = 0, t0 = 0;
  function mide() {
    Z = innerWidth < 600 ? 1.4 : innerWidth < 1000 ? 1.8 : 2.2;
    let off = 0; filas = [];
    cams.forEach(c => {
      const a = A[c.dataset.c], w = a.fw * a.e * Z, h = a.fh * a.e * Z;
      c.style.width = w + "px"; c.style.height = h + "px";
      c.style.backgroundImage = `url(${R}img/d4/sp/${c.dataset.c}-animaciones-caminando.png)`;
      c.style.backgroundSize = `${w * 8}px ${h}px`;
      filas.push({ c, w, off, ciclo: 25 * Z * a.e });
      off += w + 22 * Z;          // separación entre ellos, como en la salita
    });
    largo = off;
  }
  function pinta(xx) {
    filas.forEach(f => {
      const pos = xx - f.off;                       // el primero va adelante
      const k = Math.floor((((pos / f.ciclo) % 1) + 1) % 1 * 8);
      f.c.style.transform = `translateX(${pos}px)`;
      f.c.style.backgroundPositionX = `${-k * f.w}px`;
    });
  }
  mide(); addEventListener("resize", mide);
  if (quieto) { pinta(innerWidth * .55); return; }
  x = -40;
  function paso(t) {
    if (!t0) t0 = t;
    const dt = Math.min(.05, (t - t0) / 1000); t0 = t;
    x += 39 * Z * dt;                                // 78 px/s a zoom 2, la velocidad de la app
    if (x - largo > innerWidth + 40) x = -40;        // al salir, la fila vuelve a entrar por la izquierda
    pinta(x);
    requestAnimationFrame(paso);
  }
  requestAnimationFrame(paso);
})();

/* Tráiler: el póster con su botón; al pulsar arranca con controles nativos. Un solo video suena a la vez. */
document.querySelectorAll(".trailer").forEach(t => {
  const v = t.querySelector("video"), b = t.querySelector(".play");
  if (!v || !b) return;
  b.addEventListener("click", () => { t.classList.add("va"); v.controls = true; v.play().catch(() => {}); v.focus(); });
  v.addEventListener("play", () => { t.classList.add("va"); v.controls = true; document.querySelectorAll(".trailer video").forEach(o => { if (o !== v) o.pause(); }); });
});
document.querySelectorAll("[data-cerrar-ir]").forEach(a => a.addEventListener("click", () => { const d = a.closest("dialog"); d && d.close(); }));
