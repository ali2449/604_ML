/* IAF 604 course navigation, progress and knowledge checks.
   - A fixed top bar with a Menu button that opens the course menu (all modules, Module 2 sections, progress).
   - Progress: students mark pages complete and answer knowledge-check questions. Saved only in this
     browser (localStorage key "iaf604-progress-v1"); nothing is sent anywhere.
   - Knowledge checks: questions come from js/quiz-bank.js.
   - Previous/next links at the bottom of each page.
   Styles live in css/course.css. Add a new page by adding it to MODULES (or SECTIONS) below,
   then run tools/build_nav.py. */
(function () {
  "use strict";
  if (window.__c604nav) return;
  window.__c604nav = true;

  // One entry per page. Two-part modules (8, 10, 12, 13) have one entry per part, with the same "mod" number.
  var MODULES = [
    { id: "m01", file: "Module1.html", label: "Module 1", title: "Foundations: AI, ML, Tools, Python & Cloud", mod: 1, nb: "Module01_Foundations_AI_ML_Python.ipynb" },
    { id: "m02", file: "Module3.html", label: "Module 2", title: "Statistics & Sampling for ML", mod: 2, nb: "Module02_Statistics_Sampling.ipynb" },
    { id: "m03", file: "LR.html", label: "Module 3", title: "Linear Algebra & Linear Regression", mod: 3, nb: "Module03_Linear_Algebra_Regression.ipynb" },
    { id: "m04", file: "Module4.html", label: "Module 4", title: "Data Wrangling: SQL, Cleaning & Preprocessing", mod: 4, nb: "Module04_Data_Cleaning_Preprocessing.ipynb" },
    { id: "m05", file: "Module5.html", label: "Module 5", title: "Supervised Learning: Regression", mod: 5, nb: "Module05_Regression.ipynb" },
    { id: "m06", file: "Module6.html", label: "Module 6", title: "Supervised Learning: Classification", mod: 6, nb: "Module06_Classification.ipynb" },
    { id: "m07", file: "Evaluation.html", label: "Module 7", title: "Model Evaluation, Validation & Tuning", mod: 7, nb: "Module07_Model_Evaluation_Tuning.ipynb" },
    { id: "m08a", file: "Module12.html", label: "Module 8A", title: "Feature Engineering", mod: 8, part: "A", nb: "Module08A_Feature_Engineering.ipynb" },
    { id: "m08b", file: "Module8.html", label: "Module 8B", title: "Feature Selection", mod: 8, part: "B", nb: "Module08B_Feature_Selection.ipynb" },
    { id: "m09", file: "ResponsibleAI.html", label: "Module 9", title: "Interpretability, Fairness & Responsible AI", mod: 9, nb: "Module09_Interpretability_Fairness.ipynb" },
    { id: "m10a", file: "Module7.html", label: "Module 10A", title: "Clustering", mod: 10, part: "A", nb: "Module10A_Clustering.ipynb" },
    { id: "m10b", file: "Module9.html", label: "Module 10B", title: "Dimensionality Reduction", mod: 10, part: "B", nb: "Module10B_Dimensionality_Reduction.ipynb" },
    { id: "m11", file: "TimeSeries.html", label: "Module 11", title: "Time Series & Forecasting", mod: 11, nb: "Module11_Time_Series_Forecasting.ipynb" },
    { id: "m12a", file: "Module10.html", label: "Module 12A", title: "A Simple Neural Network", mod: 12, part: "A", nb: "Module12A_Simple_Neural_Network.ipynb" },
    { id: "m12b", file: "PyTorch.html", label: "Module 12B", title: "PyTorch: Regression to Neural Networks", mod: 12, part: "B", nb: "Module12B_PyTorch.ipynb" },
    { id: "m13a", file: "NLP1.html", label: "Module 13A", title: "Text Preprocessing & Representation", mod: 13, part: "A", nb: "Module13A_NLP_Text_Preprocessing.ipynb" },
    { id: "m13b", file: "NLP2.html", label: "Module 13B", title: "Text Classification, Topics & Embeddings", mod: 13, part: "B", nb: "Module13B_NLP_Classification_Topics_Embeddings.ipynb" },
    { id: "m14", file: "MLOps.html", label: "Module 14", title: "Deployment, MLOps & Communicating Results", mod: 14, nb: "Module14_Deployment_MLOps_Communication.ipynb" },
    { id: "m15", file: "Project01.html", label: "Final Project", title: "End-to-End Clinical Prediction: Random Forest & XGBoost", mod: 15, nb: "Final_Project_RF_XGBoost_Starter.ipynb", noQuiz: true }
  ];
  // Titles of the two-part modules (one-page modules use their page title).
  var GROUP_TITLES = { 8: "Feature Engineering & Selection", 10: "Unsupervised Learning: Clustering & Dimensionality Reduction",
    12: "Neural Networks & PyTorch", 13: "Text Analytics with Classic NLP" };
  var GROUPS = [];
  MODULES.forEach(function (m) {
    var g = GROUPS.length ? GROUPS[GROUPS.length - 1] : null;
    if (!g || g.mod !== m.mod) {
      g = { mod: m.mod, label: m.mod === 15 ? "Final Project" : "Module " + m.mod, title: GROUP_TITLES[m.mod] || m.title, pages: [], first: m };
      GROUPS.push(g);
    }
    g.pages.push(m);
    m.group = g;
  });
  var SECTIONS = [
    "Statistics as ML Foundation",
    "Descriptive Statistics",
    "A/B Testing",
    "Outlier Detection",
    "Sampling Techniques",
    "Interactive Python Notebook",
    "Sampling & A/B Testing in Python",
    "Case Study: E-commerce"
  ];
  var SEC_FILES = SECTIONS.map(function (_, i) { return "Module3_section" + (i + 1) + ".html"; });
  var KEY = "iaf604-progress-v1";
  var HAS_OWN_QUIZ = { m08a: 1, m08b: 1, m10b: 1, m13a: 1, m13b: 1 };

  /* ---------- where are we ---------- */
  var me = document.currentScript;
  var src = (me && me.src) || "";
  var ver = src.indexOf("?") >= 0 ? src.split("?")[1] : "";
  var base = src ? src.replace(/js\/course-nav\.js.*$/, "") : "";
  var file = decodeURIComponent(location.pathname.split("/").pop() || "") || "index.html";
  var isHome = file === "index.html";
  var cur = null, secNo = 0;
  var sm = file.match(/^Module3_section(\d+)\.html$/);
  if (sm) { secNo = parseInt(sm[1], 10); cur = MODULES[1]; }
  else MODULES.forEach(function (m) { if (m.file === file) cur = m; });
  if (!cur && !isHome) return;

  /* ---------- progress store ---------- */
  var canSave = true;
  function load() {
    try {
      var o = JSON.parse(localStorage.getItem(KEY) || "null");
      if (o && o.v === 1) { o.done = o.done || {}; o.quiz = o.quiz || {}; return o; }
    } catch (e) { /* storage blocked or bad data */ }
    return { v: 1, done: {}, quiz: {} };
  }
  try { localStorage.setItem(KEY + "-test", "1"); localStorage.removeItem(KEY + "-test"); } catch (e) { canSave = false; }
  var store = load();
  function save() {
    try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) { canSave = false; }
    refresh();
  }
  function quizOk(id) {
    var q = store.quiz[id], ok = 0;
    if (!q || !q.a) return 0;
    for (var k in q.a) if (q.a[k] && q.a[k].ok) ok++;
    return ok;
  }
  function pagesOf(g) {
    var out = [];
    g.pages.forEach(function (m) { out.push(m.file); if (m.id === "m02") out = out.concat(SEC_FILES); });
    return out;
  }
  // Progress of a module (a group of one or two pages): half pages marked complete, half knowledge-check answers.
  function modPct(g) {
    var pages = pagesOf(g), d = 0;
    pages.forEach(function (f) { if (store.done[f]) d++; });
    var pagePart = d / pages.length;
    if (g.first.noQuiz) return pagePart;
    var qs = 0;
    g.pages.forEach(function (m) { var q = store.quiz[m.id]; qs += q && q.n ? Math.min(1, quizOk(m.id) / q.n) : 0; });
    return pagePart * 0.5 + (qs / g.pages.length) * 0.5;
  }
  function pagePct(m) {
    var pages = m.id === "m02" ? [m.file].concat(SEC_FILES) : [m.file], d = 0;
    pages.forEach(function (f) { if (store.done[f]) d++; });
    if (m.noQuiz) return d / pages.length;
    var q = store.quiz[m.id];
    return (d / pages.length) * 0.5 + (q && q.n ? Math.min(1, quizOk(m.id) / q.n) : 0) * 0.5;
  }
  function overall() {
    var s = 0, full = 0;
    GROUPS.forEach(function (g) { var p = modPct(g); s += p; if (p >= 0.999) full++; });
    return { pct: s / GROUPS.length, full: full };
  }
  function pc(x) { return Math.round(x * 100) + "%"; }

  /* ---------- small DOM helpers ---------- */
  function el(tag, attrs, kids) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === "text") n.textContent = attrs[k];
      else if (k === "cls") n.className = attrs[k];
      else n.setAttribute(k, attrs[k]);
    }
    (kids || []).forEach(function (c) { if (c) n.appendChild(typeof c === "string" ? document.createTextNode(c) : c); });
    return n;
  }
  function bar(big) {
    var f = el("span", { cls: "c604-fill" });
    var t = el("span", { cls: "c604-track" + (big ? " c604-big" : ""), "aria-hidden": "true" }, [f]);
    t._fill = f;
    return t;
  }
  function setBar(t, x) { t._fill.style.width = Math.round(x * 100) + "%"; }

  var updaters = [];
  function refresh() { updaters.forEach(function (fn) { try { fn(); } catch (e) { /* keep going */ } }); }

  /* ---------- top bar ---------- */
  document.documentElement.classList.add("c604-has-top");
  var body = document.body;
  // Plain-HTML copies of the bar and menu written by tools/build_nav.py: replace them with the interactive versions.
  Array.prototype.forEach.call(document.querySelectorAll(".c604-top.c604-static, .c604-spacer.c604-static"), function (n) { n.parentNode.removeChild(n); });
  var top = el("div", { cls: "c604-top", id: "c604-top" });
  var menuBtn = el("button", { cls: "c604-menubtn", type: "button", "aria-expanded": "false", "aria-controls": "c604-drawer", "aria-haspopup": "dialog" },
    [el("span", { cls: "c604-burger", "aria-hidden": "true" }), el("span", { text: "Menu" })]);
  top.appendChild(menuBtn);
  top.appendChild(el("a", { cls: "c604-brand", href: "index.html", text: "IAF 604" }));
  var where = el("span", { cls: "c604-where" });
  if (isHome) where.appendChild(el("b", { text: "Course home" }));
  else if (secNo) { where.appendChild(el("b", { text: "Module 2 · Section " + secNo })); where.appendChild(el("i", { text: ": " + SECTIONS[secNo - 1] })); }
  else { where.appendChild(el("b", { text: cur.label })); where.appendChild(el("i", { text: ": " + cur.title })); }
  top.appendChild(where);
  var topBar = bar();
  var topPct = el("span", { cls: "c604-pct" });
  var pBtn = el("button", { cls: "c604-pbar", type: "button", "aria-controls": "c604-drawer" }, [topBar, topPct]);
  top.appendChild(pBtn);
  var tslot = el("span", { cls: "c604-tslot" });
  top.appendChild(tslot);
  updaters.push(function () {
    var o = overall();
    setBar(topBar, o.pct);
    topPct.textContent = pc(o.pct);
    pBtn.setAttribute("aria-label", "Course progress " + pc(o.pct) + ". Open the course menu");
    pBtn.title = "Your course progress: " + pc(o.pct);
  });

  var spacer = el("div", { cls: "c604-spacer", "aria-hidden": "true" });
  var first = body.firstElementChild;
  var insertAt = (first && first.tagName === "A" && /skip/i.test(first.className + " " + first.textContent)) ? first.nextSibling : body.firstChild;
  body.insertBefore(top, insertAt);
  body.insertBefore(spacer, top.nextSibling);

  // Move the page's own floating theme button into the bar so it no longer covers the page.
  var tt = document.querySelector(".theme-toggle-container") || document.querySelector(".theme-toggle");
  if (tt && window.getComputedStyle(tt).position === "fixed") tslot.appendChild(tt);

  /* ---------- course menu ---------- */
  var overlay = el("div", { cls: "c604-overlay" });
  var drawer = el("div", { cls: "c604-drawer", id: "c604-drawer", role: "dialog", "aria-modal": "true", "aria-labelledby": "c604-dtitle" });
  var closeBtn = el("button", { cls: "c604-close", type: "button", "aria-label": "Close menu", text: "×" });
  drawer.appendChild(el("div", { cls: "c604-dhead" }, [el("h2", { cls: "c604-dtitle", id: "c604-dtitle", text: "IAF 604 course menu" }), closeBtn]));
  var dbody = el("div", { cls: "c604-dbody" });
  drawer.appendChild(dbody);

  var dBar = bar(true), dPctTxt = el("b"), dSub = el("p");
  dbody.appendChild(el("div", { cls: "c604-dprog" }, [el("div", { cls: "c604-row" }, [el("span", { text: "Your progress" }), dPctTxt]), dBar, dSub]));
  updaters.push(function () {
    var o = overall();
    setBar(dBar, o.pct);
    dPctTxt.textContent = pc(o.pct);
    dSub.textContent = o.full + " of " + GROUPS.length + " modules complete (14 modules and the final project). A module is complete when its pages are marked done and every knowledge-check question is answered correctly.";
  });

  var nav = el("nav", { "aria-label": "All course pages" });
  var list = el("ul", { cls: "c604-mlist" });
  var homeA = el("a", { href: "index.html" }, [el("span", { cls: "c604-ml" }, [el("b", { text: "Start here" }), el("span", { text: "Course home" })])]);
  if (isHome) homeA.setAttribute("aria-current", "page");
  list.appendChild(el("li", null, [homeA]));
  GROUPS.forEach(function (g) {
    var m = g.first;
    var st = el("span", { cls: "c604-st" });
    var a = el("a", { href: m.file }, [el("span", { cls: "c604-ml" }, [el("b", { text: g.label }), el("span", { text: g.title })]), st]);
    if (g.pages.length === 1 && m.file === file) a.setAttribute("aria-current", "page");
    var li = el("li", null, [a]);
    var mb = bar();
    updaters.push(function () {
      var p = modPct(g);
      st.textContent = "";
      if (p >= 0.999) st.appendChild(el("span", { cls: "c604-ok", text: "✓ Done" }));
      else { setBar(mb, p); st.appendChild(mb); st.appendChild(el("span", { text: pc(p) })); }
      a.setAttribute("aria-label", g.label + ": " + g.title + ", " + (p >= 0.999 ? "complete" : pc(p) + " complete"));
    });
    if (g.pages.length > 1) {
      var psub = el("ul", { cls: "c604-sub", "aria-label": g.label + " parts" });
      g.pages.forEach(function (pg) {
        var mark = el("span", { cls: "c604-st" });
        var pa = el("a", { href: pg.file }, [el("span", { cls: "c604-ml" }, [el("span", { text: "Part " + pg.part + ": " + pg.title })]), mark]);
        if (pg.file === file) pa.setAttribute("aria-current", "page");
        updaters.push(function () {
          var p = pagePct(pg);
          mark.textContent = "";
          if (p >= 0.999) mark.appendChild(el("span", { cls: "c604-ok", text: "✓" }));
          else if (p > 0) mark.appendChild(el("span", { text: pc(p) }));
          pa.setAttribute("aria-label", pg.label + ": " + pg.title + ", " + (p >= 0.999 ? "complete" : pc(p) + " complete"));
        });
        psub.appendChild(el("li", null, [pa]));
      });
      li.appendChild(psub);
    }
    if (m.id === "m02") {
      var sub = el("ul", { cls: "c604-sub", "aria-label": "Module 2 sections" });
      SECTIONS.forEach(function (t, i) {
        var f = SEC_FILES[i], mark = el("span", { cls: "c604-st" });
        var sa = el("a", { href: f }, [el("span", { cls: "c604-ml" }, [el("span", { text: (i + 1) + ". " + t })]), mark]);
        if (f === file) sa.setAttribute("aria-current", "page");
        updaters.push(function () {
          mark.textContent = "";
          if (store.done[f]) mark.appendChild(el("span", { cls: "c604-ok", text: "✓" }));
          sa.setAttribute("aria-label", "Section " + (i + 1) + ": " + t + (store.done[f] ? ", complete" : ""));
        });
        sub.appendChild(el("li", null, [sa]));
      });
      li.appendChild(sub);
    }
    list.appendChild(li);
  });
  nav.appendChild(list);
  dbody.appendChild(nav);

  var resetBtn = el("button", { cls: "c604-btn c604-alt", type: "button", text: "Reset my progress" });
  var saveNote = el("p");
  drawer.appendChild(el("div", { cls: "c604-dfoot" }, [saveNote, resetBtn]));
  function noteText() {
    return canSave
      ? "Your progress is saved only in this browser on this device. It is not sent anywhere, and clearing your browser data erases it."
      : "This browser is blocking site storage (for example in a private window), so your progress will be lost when you close the page.";
  }
  updaters.push(function () { saveNote.textContent = noteText(); });

  function resetAll() {
    if (!window.confirm("Reset all your IAF 604 progress and knowledge-check answers in this browser? This can't be undone.")) return;
    store = { v: 1, done: {}, quiz: {} };
    try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ }
    refresh();
  }
  resetBtn.addEventListener("click", resetAll);

  body.appendChild(overlay);
  body.appendChild(drawer);

  var lastFocus = null;
  function focusables() {
    return Array.prototype.filter.call(drawer.querySelectorAll("a[href],button:not([disabled])"), function (n) { return n.offsetParent !== null; });
  }
  function openMenu() {
    lastFocus = document.activeElement;
    drawer.classList.add("c604-open");
    overlay.classList.add("c604-open");
    menuBtn.setAttribute("aria-expanded", "true");
    document.documentElement.style.overflow = "hidden";
    var c = drawer.querySelector('.c604-mlist [aria-current="page"]');
    if (c && c.scrollIntoView) c.scrollIntoView({ block: "center" });
    setTimeout(function () { closeBtn.focus(); }, 30);
  }
  function closeMenu() {
    if (!drawer.classList.contains("c604-open")) return;
    drawer.classList.remove("c604-open");
    overlay.classList.remove("c604-open");
    menuBtn.setAttribute("aria-expanded", "false");
    document.documentElement.style.overflow = "";
    (lastFocus && lastFocus.focus ? lastFocus : menuBtn).focus();
  }
  menuBtn.addEventListener("click", function () { if (drawer.classList.contains("c604-open")) closeMenu(); else openMenu(); });
  pBtn.addEventListener("click", openMenu);
  closeBtn.addEventListener("click", closeMenu);
  overlay.addEventListener("click", closeMenu);
  drawer.addEventListener("keydown", function (e) {
    if (e.key === "Escape") { e.preventDefault(); closeMenu(); return; }
    if (e.key !== "Tab") return;
    var f = focusables();
    if (!f.length) return;
    if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
    else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
  });
  drawer.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (a && a.getAttribute("href").split("#")[0] === file) closeMenu();
  });

  window.addEventListener("storage", function (e) { if (e.key === KEY || e.key === null) { store = load(); refresh(); } });

  /* ---------- home page ---------- */
  if (isHome) {
    var main = document.getElementById("main") || body;
    var hBar = bar(true), hTxt = el("span"), hNote = el("p", { cls: "c604-small" });
    var hReset = el("button", { cls: "c604-btn c604-alt", type: "button", text: "Reset my progress" });
    hReset.addEventListener("click", resetAll);
    var hOpen = el("button", { cls: "c604-btn", type: "button", text: "Open the course menu" });
    hOpen.addEventListener("click", openMenu);
    var panel = el("div", { cls: "c604-home", role: "region", "aria-labelledby": "c604-hp-title" }, [
      el("h2", { id: "c604-hp-title", text: "Your progress" }),
      el("p", { text: "Mark each page complete when you finish it, and answer the knowledge-check questions near the end of each module. Your progress shows here and in the menu on every page." }),
      el("div", { cls: "c604-row" }, [hBar, hTxt]),
      hNote,
      el("div", { cls: "c604-qfoot" }, [hOpen, hReset])
    ]);
    main.insertBefore(panel, main.firstChild);
    updaters.push(function () {
      var o = overall();
      setBar(hBar, o.pct);
      hTxt.textContent = pc(o.pct) + " · " + o.full + " of " + GROUPS.length + " modules complete";
      hNote.textContent = noteText();
    });
    GROUPS.forEach(function (g) {
      var card = document.querySelector('ol.modules a.c604-card[href="' + g.first.file + '"]') || document.querySelector('ol.modules a[href="' + g.first.file + '"]');
      if (!card) return;
      var cb = bar(), ct = el("span");
      card.appendChild(el("span", { cls: "c604-cardprog" }, [cb, ct]));
      updaters.push(function () {
        var p = modPct(g);
        setBar(cb, p);
        ct.textContent = p >= 0.999 ? "✓ Complete" : (p > 0 ? pc(p) + " done" : "Not started");
      });
    });
    refresh();
    return;
  }

  /* ---------- notebook bar (static in each page's HTML; built here only if missing) ---------- */
  var nbBox = document.querySelector(".c604-nb");
  var nb = secNo ? { file: MODULES[1].nb, label: "Module 2" } : { file: cur.nb, label: cur.label + (cur.id === "m15" ? " starter" : "") };
  if (nbBox) body.insertBefore(nbBox, spacer.nextSibling);
  else if (nb.file) {
    var gh = "ali2449/604_ML/blob/main/notebooks/" + nb.file;
    nbBox = el("aside", { cls: "c604-nb", "aria-label": "Notebook for this module" }, [el("span", { cls: "c604-nbtxt", text: nb.label + " notebook:" })]);
    var colab = el("a", { href: "https://colab.research.google.com/github/" + gh, target: "_blank", rel: "noopener" });
    colab.appendChild(el("img", { src: "https://colab.research.google.com/assets/colab-badge.svg", alt: "Open in Colab" }));
    nbBox.appendChild(colab);
    nbBox.appendChild(el("a", { href: "notebooks/" + nb.file, download: nb.file, text: "Download .ipynb" }));
    nbBox.appendChild(el("a", { href: "https://github.com/" + gh, target: "_blank", rel: "noopener", text: "View on GitHub" }));
    body.insertBefore(nbBox, spacer.nextSibling);
  }

  /* ---------- previous / next ---------- */
  var prev = null, next = null;
  if (secNo) {
    prev = secNo > 1 ? { file: SEC_FILES[secNo - 2], text: "Section " + (secNo - 1) + ": " + SECTIONS[secNo - 2] } : { file: "Module3.html", text: "Module 2 overview" };
    next = secNo < SECTIONS.length ? { file: SEC_FILES[secNo], text: "Section " + (secNo + 1) + ": " + SECTIONS[secNo] } : { file: "Module3.html", text: "Module 2 overview and knowledge check" };
  } else {
    var ix = MODULES.indexOf(cur);
    if (ix > 0) prev = { file: MODULES[ix - 1].file, text: MODULES[ix - 1].label + ": " + MODULES[ix - 1].title };
    if (ix < MODULES.length - 1) next = { file: MODULES[ix + 1].file, text: MODULES[ix + 1].label + ": " + MODULES[ix + 1].title };
  }
  var foot = el("nav", { cls: "c604-foot", "aria-label": "Previous and next" });
  function footLink(href, small, text, cls) { return el("a", { href: href, cls: cls }, [el("small", { text: small }), text]); }
  if (prev) foot.appendChild(footLink(prev.file, "← Previous", prev.text, "c604-prev"));
  foot.appendChild(footLink("index.html", "Course home", "All modules", "c604-mid"));
  if (next) foot.appendChild(footLink(next.file, "Next →", next.text, "c604-next"));
  body.appendChild(foot);

  /* ---------- "mark this page complete" card ---------- */
  var anchor = document.getElementById("python-lab");
  var doneBtn = el("button", { cls: "c604-btn", type: "button", "aria-pressed": "false" });
  var mpBar = bar(), mpTxt = el("span");
  var pageName = secNo ? "Section " + secNo : (cur.noQuiz ? "the final project page" : "this page");
  var doneCard = el("div", { cls: "c604-done", role: "region", "aria-label": "Your progress on this page" }, [
    el("div", { cls: "c604-dtext" }, [
      el("strong", { text: "Finished " + pageName + "?" }),
      el("span", { cls: "c604-small", text: cur.noQuiz ? "Mark it complete to update your course progress." : (secNo ? "Mark it complete to update your Module 2 progress. The Module 2 knowledge check is on the overview page." : "Mark it complete, then check what you learned with the questions below.") })
    ]),
    doneBtn,
    el("div", { cls: "c604-mp" }, [el("span", { text: cur.group.label + " progress" }), mpBar, mpTxt])
  ]);
  doneBtn.addEventListener("click", function () {
    if (store.done[file]) delete store.done[file]; else store.done[file] = Date.now();
    save();
  });
  updaters.push(function () {
    var d = !!store.done[file];
    doneBtn.textContent = d ? "✓ Completed (tap to undo)" : "Mark as complete";
    doneBtn.setAttribute("aria-pressed", d ? "true" : "false");
    doneBtn.classList.toggle("c604-on", d);
    var p = modPct(cur.group);
    setBar(mpBar, p);
    mpTxt.textContent = pc(p);
  });
  if (anchor && anchor.parentNode) anchor.parentNode.insertBefore(doneCard, anchor); else body.insertBefore(doneCard, foot);

  /* ---------- knowledge check ---------- */
  function fmt(x) { return String(Math.round(x * 100000) / 100000); }
  function parseNum(s) {
    s = String(s).trim().replace(/[\s,$]/g, "").replace(/[\u2212\u2013]/g, "-");
    var pct = /%$/.test(s);
    if (pct) s = s.slice(0, -1);
    var v, fr = s.match(/^(-?\d+(?:\.\d+)?)\/(\d+(?:\.\d+)?)$/);
    if (fr) v = parseFloat(fr[1]) / parseFloat(fr[2]);
    else if (/^-?(\d+\.?\d*|\.\d+)(e-?\d+)?$/i.test(s)) v = parseFloat(s);
    else return NaN;
    return pct ? v / 100 : v;
  }

  function buildQuiz(qs) {
    var id = cur.id, n = qs.length;
    function sync() {
      var s = store.quiz[id];
      if (!s || s.n !== n || !s.a) { s = { n: n, a: (s && s.n === n && s.a) || {} }; store.quiz[id] = s; }
      return s;
    }
    var saved = sync();

    var oldBox = document.querySelector(".c604-quiz.c604-static");
    if (oldBox) oldBox.parentNode.removeChild(oldBox);
    var box = el("div", { cls: "c604-quiz", id: "knowledge-check", role: "region", "aria-labelledby": "c604-kc-title" });
    var sumScore = el("span", { cls: "c604-kcscore" });
    var det = el("details", { cls: "c604-kcwrap" }, [
      el("summary", { cls: "c604-kcsum" }, [el("h2", { id: "c604-kc-title", text: "Check your knowledge: " + cur.label }), sumScore, el("span", { cls: "c604-kchint", "aria-hidden": "true" })])
    ]);
    box.appendChild(det);
    var kbody = el("div", { cls: "c604-kcbody" });
    det.appendChild(kbody);
    function openKc() { det.open = true; }
    if (location.hash === "#knowledge-check") openKc();
    window.addEventListener("hashchange", function () { if (location.hash === "#knowledge-check") openKc(); });
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest('a[href="#knowledge-check"]');
      if (a) openKc();
    });
    kbody.appendChild(el("p", { text: n + " questions on " + cur.title + ". Pick an answer, or type a number and press Check, to see right away whether you are right and why." + (HAS_OWN_QUIZ[id] ? " These add to the quiz earlier on this page." : "") + " Your first answer to each question counts toward your progress; Clear my answers lets you start over." }));
    var sBar = bar(), sTxt = el("span", { "aria-live": "polite" });
    kbody.appendChild(el("div", { cls: "c604-score" }, [sTxt, sBar]));
    var ol = el("ol", { cls: "c604-qlist" });
    kbody.appendChild(ol);

    var items = [];
    function renderAll() { items.forEach(function (it) { it.show(); }); }
    function score() {
      var ok = quizOk(id), answered = Object.keys(saved.a).length;
      sTxt.textContent = "Score: " + ok + " of " + n + " correct" + (answered < n ? " (" + (n - answered) + " still to answer)" : "");
      setBar(sBar, ok / n);
      sumScore.textContent = n + " questions · " + ok + " correct";
    }
    updaters.push(function () {
      // Reset or another tab may have replaced the saved answers.
      if (store.quiz[id] !== saved) { saved = sync(); renderAll(); }
      score();
    });

    qs.forEach(function (q, qi) {
      var li = el("li", { cls: "c604-q" });
      var fb = el("div", { cls: "c604-fb", "aria-live": "polite" });
      var label = "Q" + (qi + 1) + ". " + q.q;
      var it = {}, opts = null, inp = null, chk = null;

      function show() {
        var a = saved.a[qi];
        fb.textContent = "";
        li.classList.toggle("c604-locked", !!a);
        if (opts) {
          opts.forEach(function (o, oi) {
            o.inp.checked = !!a && a.v === oi;
            o.inp.disabled = !!a;
            o.lab.classList.toggle("c604-right", !!a && oi === q.a);
            o.lab.classList.toggle("c604-wrong", !!a && a.v === oi && oi !== q.a);
          });
        } else {
          inp.disabled = !!a; chk.disabled = !!a;
          inp.value = a ? fmt(a.v) : "";
        }
        if (!a) return;
        var right = q.o ? "The answer is " + String.fromCharCode(65 + q.a) + ") " + q.o[q.a] + ". " : "The answer is " + fmt(q.n) + ". ";
        fb.appendChild(el("div", { cls: a.ok ? "c604-yes" : "c604-no" }, [
          el("b", { text: a.ok ? "✓ Correct. " : "✗ Not quite. " }),
          a.ok ? "" : right,
          q.e
        ]));
      }
      it.show = show;

      if (q.o) {
        var fs = el("fieldset", null, [el("legend", { text: label })]);
        opts = q.o.map(function (t, oi) {
          var r = el("input", { type: "radio", name: "c604-" + id + "-q" + qi, value: String(oi) });
          var lab = el("label", { cls: "c604-opt" }, [r, el("span", { text: String.fromCharCode(65 + oi) + ") " + t })]);
          r.addEventListener("change", function () {
            if (saved.a[qi]) return;
            saved.a[qi] = { v: oi, ok: oi === q.a ? 1 : 0 };
            save(); show();
          });
          fs.appendChild(lab);
          return { inp: r, lab: lab };
        });
        li.appendChild(fs);
      } else {
        var inId = "c604-" + id + "-n" + qi;
        inp = el("input", { id: inId, type: "text", inputmode: "decimal", autocomplete: "off", spellcheck: "false", "aria-describedby": inId + "-fb" });
        fb.id = inId + "-fb";
        chk = el("button", { cls: "c604-btn", type: "button", text: "Check" });
        var check = function () {
          if (saved.a[qi]) return;
          var v = parseNum(inp.value);
          if (isNaN(v)) { fb.textContent = ""; fb.appendChild(el("div", { cls: "c604-no", text: "Type a number, for example 0.75 or 12." })); return; }
          saved.a[qi] = { v: v, ok: Math.abs(v - q.n) <= (q.tol || 0) + 1e-9 ? 1 : 0 };
          save(); show();
        };
        chk.addEventListener("click", check);
        inp.addEventListener("keydown", function (e) { if (e.key === "Enter") { e.preventDefault(); check(); } });
        li.appendChild(el("label", { cls: "c604-qtext", "for": inId, text: label }));
        li.appendChild(el("div", { cls: "c604-num" }, [inp, chk]));
      }
      li.appendChild(fb);
      ol.appendChild(li);
      items.push(it);
    });

    var clear = el("button", { cls: "c604-btn c604-alt", type: "button", text: "Clear my answers" });
    clear.addEventListener("click", function () {
      if (!window.confirm("Clear your answers to these " + n + " questions and start over?")) return;
      saved.a = {};
      save(); renderAll();
    });
    kbody.appendChild(el("div", { cls: "c604-qfoot" }, [clear, el("span", { cls: "c604-small", text: "Answers are saved in this browser only." })]));

    doneCard.parentNode.insertBefore(box, doneCard.nextSibling);
    renderAll();
    save(); // records the question count so the menu can show this module's progress

    if (nbBox && !nbBox.querySelector('a[href="#knowledge-check"]')) {
      var kc = el("a", { href: "#knowledge-check", text: "Knowledge check ↓" });
      nbBox.insertBefore(kc, nbBox.querySelector('a[href="#python-lab"]'));
    }
  }

  if (!secNo && !cur.noQuiz) {
    var bankReady = function () { var all = window.C604_QUIZ || {}; if (all[cur.id] && all[cur.id].length) buildQuiz(all[cur.id]); };
    if (window.C604_QUIZ) bankReady();
    else {
      var s = document.createElement("script");
      s.src = base + "js/quiz-bank.js" + (ver ? "?" + ver : "");
      s.onload = bankReady;
      document.head.appendChild(s);
    }
  }

  refresh();
})();
