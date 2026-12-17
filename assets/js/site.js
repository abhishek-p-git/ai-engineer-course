/* AI Engineer Course — small, dependency-free interactions.
   Progress is stored only in this browser (localStorage). */
(() => {
  const root = document.documentElement;
  root.classList.add("js");

  const KEY = (window.AEC && window.AEC.key) || "aec-progress-v1";
  const load = () => { try { return new Set(JSON.parse(localStorage.getItem(KEY) || "[]")); } catch { return new Set(); } };
  const save = (set) => { try { localStorage.setItem(KEY, JSON.stringify([...set])); } catch {} };
  let done = load();

  /* ---------- Mobile menu ---------- */
  const menuBtn = document.querySelector(".menu-btn");
  if (menuBtn) {
    const close = () => { document.body.classList.remove("nav-open"); menuBtn.setAttribute("aria-expanded", "false"); };
    menuBtn.addEventListener("click", () => {
      const open = document.body.classList.toggle("nav-open");
      menuBtn.setAttribute("aria-expanded", String(open));
    });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") close(); });
    document.querySelectorAll(".nav-links a").forEach((a) => a.addEventListener("click", close));
  }

  /* ---------- Progress ---------- */
  const modules = [...document.querySelectorAll("[data-module]")];
  const stageIds = [...new Set([...document.querySelectorAll("[data-stage]")].map((el) => el.dataset.stage))];
  const allModuleIds = (window.AEC && window.AEC.modules) || [];

  function stageState(stage) {
    const ids = allModuleIds.filter((m) => m.startsWith(stage + ":"));
    const n = ids.filter((m) => done.has(m)).length;
    return { n, total: ids.length, complete: ids.length > 0 && n === ids.length };
  }

  function paint() {
    modules.forEach((box) => { box.checked = done.has(box.dataset.module); });

    const total = allModuleIds.length;
    const n = allModuleIds.filter((m) => done.has(m)).length;
    document.querySelectorAll("[data-progress]").forEach((el) => el.style.setProperty("--p", total ? n / total : 0));
    document.querySelectorAll("[data-progress-label]").forEach((el) => {
      el.textContent = n === 0 ? `${total} modules. Tick them off as you go.` : `${n} of ${total} modules done`;
    });

    // Track nodes per stage
    let firstOpen = null, lastDone = -1;
    stageIds.forEach((s, i) => {
      const st = stageState(s);
      document.querySelectorAll(`[data-stage="${s}"]`).forEach((li) => {
        li.classList.toggle("is-done", st.complete);
        const count = li.querySelector("[data-stage-count]");
        if (count) count.textContent = st.n ? `${st.n}/${st.total} done` : `${st.total} modules`;
      });
      if (st.complete) lastDone = i; else if (firstOpen === null) firstOpen = i;
    });
    document.querySelectorAll(".track").forEach((track) => {
      const items = [...track.children];
      items.forEach((li, i) => li.classList.toggle("is-current", n > 0 && i === firstOpen));
      const fill = items.length > 1 ? Math.max(0, lastDone) / (items.length - 1) : 0;
      requestAnimationFrame(() => track.style.setProperty("--fill", lastDone >= 0 ? Math.min(1, fill + (lastDone < items.length - 1 ? 0.5 / (items.length - 1) : 0)) : 0));
    });

    // Topic "studied" marks
    document.querySelectorAll("[data-topic]").forEach((el) => el.classList.toggle("studied", done.has("topic:" + el.dataset.topic)));
    document.querySelectorAll(".mark-btn").forEach((b) => {
      const on = done.has("topic:" + b.dataset.mark);
      b.setAttribute("aria-pressed", String(on));
      b.textContent = on ? "Studied" : "Mark as studied";
    });
  }

  modules.forEach((box) => box.addEventListener("change", () => {
    box.checked ? done.add(box.dataset.module) : done.delete(box.dataset.module);
    save(done); paint();
  }));
  document.querySelectorAll(".mark-btn").forEach((b) => b.addEventListener("click", () => {
    const id = "topic:" + b.dataset.mark;
    done.has(id) ? done.delete(id) : done.add(id);
    save(done); paint();
  }));
  const reset = document.querySelector("[data-reset]");
  if (reset) reset.addEventListener("click", () => {
    if (!confirm("Clear all progress saved in this browser?")) return;
    done = new Set(); save(done); paint();
  });
  paint();

  /* ---------- Track chooser: progress per track ---------- */
  document.querySelectorAll("[data-track-card]").forEach((card) => {
    let ids = [], set = new Set();
    try { ids = JSON.parse(card.dataset.modules || "[]"); } catch {}
    try { set = new Set(JSON.parse(localStorage.getItem(card.dataset.key) || "[]")); } catch {}
    const n = ids.filter((m) => set.has(m)).length;
    const bar = card.querySelector("[data-progress]");
    const label = card.querySelector("[data-progress-label]");
    if (bar) bar.style.setProperty("--p", ids.length ? n / ids.length : 0);
    if (label) label.textContent = n ? `${n} of ${ids.length} modules done` : `${ids.length} modules. Not started yet.`;
  });

  /* ---------- Reading progress + table of contents ---------- */
  const bar = document.querySelector(".read-progress");
  const article = document.querySelector("[data-article]");
  if (bar && article) {
    let ticking = false;
    const update = () => {
      const r = article.getBoundingClientRect();
      const p = Math.min(1, Math.max(0, -r.top / Math.max(1, r.height - innerHeight)));
      bar.style.setProperty("--p", p);
      ticking = false;
    };
    addEventListener("scroll", () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }
  const tocLinks = [...document.querySelectorAll(".toc a")];
  if (tocLinks.length && "IntersectionObserver" in window) {
    const map = new Map(tocLinks.map((a) => [a.getAttribute("href").slice(1), a]));
    const io = new IntersectionObserver((entries) => {
      entries.forEach((e) => {
        if (e.isIntersecting) {
          tocLinks.forEach((a) => a.classList.remove("active"));
          const a = map.get(e.target.id); if (a) a.classList.add("active");
        }
      });
    }, { rootMargin: "-20% 0px -70% 0px" });
    map.forEach((_, id) => { const el = document.getElementById(id); if (el) io.observe(el); });
  }

  /* ---------- Copy buttons ---------- */
  document.querySelectorAll(".codeblock").forEach((block) => {
    const btn = block.querySelector(".copy");
    if (!btn || !navigator.clipboard) { if (btn) btn.remove(); return; }
    btn.addEventListener("click", async () => {
      try {
        await navigator.clipboard.writeText(block.querySelector("code").innerText);
        btn.textContent = "Copied";
        setTimeout(() => (btn.textContent = "Copy"), 1600);
      } catch { btn.textContent = "Press Ctrl+C"; }
    });
  });

  /* ---------- Question filters ---------- */
  const qaRoot = document.querySelector("[data-qa]");
  if (qaRoot) {
    const input = document.querySelector("#q-search");
    const chips = [...document.querySelectorAll("[data-filter-topic]")];
    const levels = [...document.querySelectorAll("[data-filter-level]")];
    const groups = [...qaRoot.querySelectorAll(".qa-group")];
    const empty = document.querySelector("[data-empty]");
    const count = document.querySelector("[data-count]");
    const expand = document.querySelector("[data-expand]");
    let topic = "all", level = "all";

    const params = new URLSearchParams(location.search);
    if (params.get("topic")) topic = params.get("topic");

    function apply() {
      const q = (input.value || "").trim().toLowerCase();
      let shown = 0;
      groups.forEach((g) => {
        let any = 0;
        g.querySelectorAll(".qa").forEach((item) => {
          const ok = (topic === "all" || g.dataset.group === topic)
            && (level === "all" || item.dataset.level === level)
            && (!q || item.textContent.toLowerCase().includes(q));
          item.hidden = !ok; if (ok) any++;
        });
        g.hidden = !any; shown += any;
      });
      chips.forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.filterTopic === topic)));
      levels.forEach((c) => c.setAttribute("aria-pressed", String(c.dataset.filterLevel === level)));
      empty.hidden = shown > 0;
      count.textContent = `${shown} question${shown === 1 ? "" : "s"}`;
    }
    input.addEventListener("input", apply);
    chips.forEach((c) => c.addEventListener("click", () => {
      topic = c.dataset.filterTopic; apply();
      const u = new URL(location); topic === "all" ? u.searchParams.delete("topic") : u.searchParams.set("topic", topic);
      history.replaceState(null, "", u);
    }));
    levels.forEach((c) => c.addEventListener("click", () => { level = c.dataset.filterLevel; apply(); }));
    if (expand) expand.addEventListener("click", () => {
      const items = [...qaRoot.querySelectorAll(".qa:not([hidden])")];
      const open = !items.every((d) => d.open);
      items.forEach((d) => (d.open = open));
      expand.textContent = open ? "Hide all answers" : "Show all answers";
    });
    document.addEventListener("keydown", (e) => {
      if (e.key === "/" && document.activeElement !== input) { e.preventDefault(); input.focus(); }
    });
    apply();
  }

  /* ---------- Video filters ---------- */
  const vRoot = document.querySelector("[data-videos]");
  if (vRoot) {
    const chips = [...document.querySelectorAll("[data-filter-stage]")];
    chips.forEach((c) => c.addEventListener("click", () => {
      const s = c.dataset.filterStage;
      chips.forEach((x) => x.setAttribute("aria-pressed", String(x === c)));
      vRoot.querySelectorAll("[data-vgroup]").forEach((g) => (g.hidden = !(s === "all" || g.dataset.vgroup === s)));
    }));
  }
})();
