/* Polenist · Açık API Kataloğu — istemci mantığı (framework yok) */
(function () {
  "use strict";

  const DATA = window.__APIS__ || { categories: [], apiCount: 0, categoryCount: 0 };
  const EXAMPLES = (window.__EXAMPLES__ && window.__EXAMPLES__.tryable) || [];
  const MAX_RENDER = 300; // ev/filtre modunda DOM'u hafif tutmak icin

  // ---- Veri hazirligi: tum API'leri duzlestir + denenebilir bilgisini ekle ----
  const norm = (s) => (s || "").toLowerCase().replace(/[^a-z0-9]/g, "");

  // 1) Tum API'leri duzlestir (denenebilir bilgisi sonra eklenecek)
  const allApis = [];
  DATA.categories.forEach((cat) => {
    cat.apis.forEach((api) => {
      allApis.push({
        name: api.name,
        url: api.url,
        description: api.description,
        auth: api.auth,
        authRequired: api.authRequired,
        https: api.https,
        cors: api.cors,
        category: cat.name,
        categorySlug: cat.slug,
        tryable: null, // {endpoint, example, ...} ya da null
      });
    });
  });

  // 2) Her denenebilir ornegi EN FAZLA BIR katalog satirina bagla (yinelenme yok).
  //    Eslesme yoksa "Denenebilir" bolumunde gozuksun diye sentetik kayit ekle.
  EXAMPLES.forEach((t) => {
    const tn = norm(t.name);
    // once ayni kategoride birebir isim, sonra onek eslesmesi; ilk uygun satira ata
    let target =
      allApis.find((a) => !a.tryable && a.category === t.category && norm(a.name) === tn) ||
      allApis.find((a) => {
        if (a.tryable || a.category !== t.category) return false;
        const an = norm(a.name);
        return an && tn && (an.startsWith(tn) || tn.startsWith(an));
      });
    if (target) {
      target.tryable = t;
    } else {
      allApis.push({
        name: t.name, url: t.endpoint, description: t.description,
        auth: "Yok", authRequired: false, https: t.endpoint.startsWith("https"),
        cors: "yes", category: t.category, categorySlug: norm(t.category),
        tryable: t,
      });
    }
  });

  // ---- DOM referanslari ----
  const $ = (id) => document.getElementById(id);
  const cardsEl = $("cards");
  const navEl = $("categoryNav");
  const metaEl = $("resultMeta");
  const emptyEl = $("emptyState");
  const searchEl = $("search");
  const clearBtn = $("clearSearch");

  // ---- Durum ----
  const state = { q: "", filter: "all", category: null };

  // ---- Header istatistikleri ----
  $("headerStats").innerHTML = [
    ["apiCount", DATA.apiCount, "API"],
    ["catCount", DATA.categoryCount, "kategori"],
  ].map(([, n, label]) => `<div class="stat"><b>${n}</b><span>${label}</span></div>`).join("");

  // ---- Kategori navigasyonu ----
  function buildNav() {
    const items = DATA.categories.map((c) => {
      const active = state.category === c.slug ? " is-active" : "";
      return `<button class="cat-item${active}" data-slug="${c.slug}">
        <span>${esc(c.name)}</span><span class="cat-count">${c.count}</span></button>`;
    });
    navEl.innerHTML = items.join("");
    navEl.querySelectorAll(".cat-item").forEach((btn) => {
      btn.addEventListener("click", () => {
        state.category = state.category === btn.dataset.slug ? null : btn.dataset.slug;
        state.q = ""; searchEl.value = ""; clearBtn.hidden = true;
        render();
      });
    });
  }

  // ---- Filtreleme ----
  function matchesFilter(api) {
    switch (state.filter) {
      case "tryable": return !!api.tryable;
      case "noauth": return !api.authRequired;
      case "https": return api.https;
      case "cors": return api.cors === "yes";
      default: return true;
    }
  }
  function matchesSearch(api) {
    if (!state.q) return true;
    const q = state.q.toLocaleLowerCase("tr");
    return (
      api.name.toLocaleLowerCase("tr").includes(q) ||
      (api.description || "").toLocaleLowerCase("tr").includes(q) ||
      api.category.toLocaleLowerCase("tr").includes(q)
    );
  }

  // ---- Render ----
  function render() {
    buildNav();
    // chip aktiflik
    document.querySelectorAll(".chip").forEach((c) =>
      c.classList.toggle("is-active", c.dataset.filter === state.filter));
    // "Tümünü göster" aktif kategori yokken vurgusu — yok, basit tutuyoruz

    cardsEl.innerHTML = "";
    emptyEl.hidden = true;

    const searching = state.q.trim().length > 0;
    const homeAll = !searching && !state.category && state.filter === "all";

    // Aday liste
    let list = allApis.filter(matchesFilter).filter(matchesSearch);
    if (state.category) list = list.filter((a) => a.categorySlug === state.category);

    if (list.length === 0) {
      metaEl.innerHTML = "";
      emptyEl.hidden = false;
      return;
    }

    // Meta satiri
    const catName = state.category
      ? (DATA.categories.find((c) => c.slug === state.category) || {}).name
      : null;
    let metaParts = [`<strong>${list.length}</strong> API`];
    if (homeAll) metaParts.push(`· soldan kategori seçin, yukarıdan arayın — her API için örnek format görebilirsiniz`);
    if (catName) metaParts.push(`· kategori: <strong>${esc(catName)}</strong>`);
    if (searching) metaParts.push(`· arama: <strong>“${esc(state.q.trim())}”</strong>`);
    if (state.filter !== "all") metaParts.push(`· filtre: <strong>${filterLabel(state.filter)}</strong>`);

    const capped = list.length > MAX_RENDER && !state.category;
    const shown = capped ? list.slice(0, MAX_RENDER) : list;
    if (capped) metaParts.push(`· ilk <strong>${MAX_RENDER}</strong> gösteriliyor (daraltmak için arayın)`);
    metaEl.innerHTML = metaParts.join(" ");

    const frag = document.createDocumentFragment();
    shown.forEach((api) => frag.appendChild(cardEl(api)));
    cardsEl.appendChild(frag);
  }

  // ---- Kart ----
  function cardEl(api) {
    const card = document.createElement("article");
    card.className = "card";

    const authBadge = api.authRequired
      ? `<span class="badge auth-yes">🔑 ${esc(api.auth)}</span>`
      : `<span class="badge auth-no">✓ Auth yok</span>`;
    const httpsBadge = api.https ? `<span class="badge https">HTTPS</span>` : "";
    let corsBadge = "";
    if (api.cors === "yes") corsBadge = `<span class="badge cors-yes">CORS ✓</span>`;
    else if (api.cors === "no") corsBadge = `<span class="badge cors-no">CORS ✗</span>`;
    else corsBadge = `<span class="badge cors-unknown">CORS ?</span>`;

    card.innerHTML = `
      <div class="card-head">
        <h3 class="card-title"><a href="${esc(api.url)}" target="_blank" rel="noopener">${esc(api.name)}</a></h3>
      </div>
      <div class="card-cat">${esc(api.category)}</div>
      <p class="card-desc">${esc(api.description) || "<span style='color:var(--muted-2)'>Açıklama yok</span>"}</p>
      <div class="badges">${authBadge}${httpsBadge}${corsBadge}</div>
    `;

    const actions = document.createElement("div");
    actions.className = "card-actions";

    const exBtn = btn("btn btn-primary", "{ } Örnek format");
    actions.appendChild(exBtn);

    const docA = document.createElement("a");
    docA.className = "doc-link"; docA.href = api.url; docA.target = "_blank"; docA.rel = "noopener";
    docA.textContent = "Dok ↗";
    actions.appendChild(docA);
    card.appendChild(actions);

    const respHost = document.createElement("div");
    card.appendChild(respHost);

    exBtn.addEventListener("click", () => {
      if (respHost.firstChild) {
        respHost.innerHTML = "";
        exBtn.classList.remove("is-open");
      } else {
        showExample(api, respHost);
        exBtn.classList.add("is-open");
      }
    });
    return card;
  }

  // ---- Statik örnek format (canlı istek yok; backend gerektirmez) ----
  function showExample(api, host) {
    const endpoint = (api.tryable && api.tryable.endpoint) || api.url;
    const authNote = api.authRequired ? `Auth: ${api.auth || "gerekli"}` : "Auth: gerekmez";
    const meta = `# ${authNote} · ${api.https ? "HTTPS" : "HTTP"} · ` +
      (api.cors === "yes" ? "CORS ✓" : api.cors === "no" ? "CORS ✗" : "CORS ?");

    let body =
      `<span class="tok-null">Accept: application/json</span>\n\n` +
      `<span class="tok-null">${esc(meta)}</span>`;
    if (api.tryable && api.tryable.example) {
      body += `\n\n<span class="tok-null">// örnek yanıt:</span>\n` + syntaxHighlight(api.tryable.example);
    } else {
      body += `\n\n<span class="tok-null">// yanıt formatı API'ye göre değişir — Dok ↗ bağlantısına bakın</span>`;
    }

    host.innerHTML = `
      <div class="response">
        <div class="response-bar">
          <span class="method">GET</span>
          <span class="endpoint" title="${esc(endpoint)}">${esc(endpoint)}</span>
          <button class="copy">kopyala</button>
        </div>
        <pre class="json">${body}</pre>
      </div>`;
    const pre = host.querySelector("pre.json");
    host.querySelector(".copy").addEventListener("click", (ev) => {
      navigator.clipboard.writeText(`GET ${endpoint}\n` + pre.textContent).then(() => {
        ev.target.textContent = "kopyalandı ✓";
        setTimeout(() => (ev.target.textContent = "kopyala"), 1400);
      });
    });
  }

  // ---- Yardimcilar ----
  function btn(cls, label) {
    const b = document.createElement("button");
    b.className = cls; b.innerHTML = label;
    return b;
  }
  function filterLabel(f) {
    return { tryable: "Denenebilir", noauth: "Auth gerektirmez", https: "HTTPS", cors: "CORS ✓" }[f] || f;
  }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }
  function syntaxHighlight(obj) {
    let json = JSON.stringify(obj, null, 2);
    if (json === undefined) json = String(obj);
    json = json.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
    return json.replace(
      /("(\\u[a-zA-Z0-9]{4}|\\[^u]|[^\\"])*"(\s*:)?|\b(true|false)\b|\bnull\b|-?\d+(?:\.\d*)?(?:[eE][+\-]?\d+)?)/g,
      (m) => {
        let cls = "tok-num";
        if (/^"/.test(m)) cls = /:$/.test(m) ? "tok-key" : "tok-str";
        else if (/true|false/.test(m)) cls = "tok-bool";
        else if (/null/.test(m)) cls = "tok-null";
        return `<span class="${cls}">${m}</span>`;
      }
    );
  }

  // ---- Olaylar ----
  let searchTimer = null;
  searchEl.addEventListener("input", () => {
    clearBtn.hidden = !searchEl.value;
    clearTimeout(searchTimer);
    searchTimer = setTimeout(() => {
      state.q = searchEl.value;
      if (state.q.trim()) state.category = null;
      render();
    }, 120);
  });
  clearBtn.addEventListener("click", () => {
    searchEl.value = ""; state.q = ""; clearBtn.hidden = true; render(); searchEl.focus();
  });
  document.querySelectorAll(".chip").forEach((chip) => {
    chip.addEventListener("click", () => { state.filter = chip.dataset.filter; render(); });
  });
  $("allCategoriesBtn").addEventListener("click", () => {
    state.category = null; state.q = ""; searchEl.value = ""; clearBtn.hidden = true;
    state.filter = "all"; render();
    window.scrollTo({ top: 0, behavior: "smooth" });
  });
  $("resetFromEmpty").addEventListener("click", () => {
    state.filter = "all"; state.q = ""; searchEl.value = ""; clearBtn.hidden = true;
    state.category = null; render();
  });

  // ---- Baslat ----
  render();
})();
