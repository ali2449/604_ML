/* IAF 604 course navigation: adds a top bar and previous/next links to every page. */
(function () {
  var MODULES = [
    { file: "Module1.html", label: "Module 1", title: "Foundations: AI, ML, Tools, Python & Cloud" },
    { file: "Module3.html", label: "Module 2", title: "Statistics & Sampling for ML" },
    { file: "LR.html", label: "Module 3", title: "Linear Algebra & Linear Regression" },
    { file: "Module4.html", label: "Module 4", title: "Data Cleaning & Preprocessing" },
    { file: "Module5.html", label: "Module 5", title: "Supervised Learning: Regression" },
    { file: "Module6.html", label: "Module 6", title: "Supervised Learning: Classification" },
    { file: "Module7.html", label: "Module 7", title: "Unsupervised Learning: Clustering" },
    { file: "Module8.html", label: "Module 8", title: "Feature Selection" },
    { file: "Module12.html", label: "Module 9", title: "Feature Engineering" },
    { file: "Module9.html", label: "Module 10", title: "Dimensionality Reduction" },
    { file: "Module10.html", label: "Module 11", title: "Simple Neural Network" },
    { file: "PyTorch.html", label: "Module 12", title: "PyTorch: Regression to Neural Networks" },
    { file: "NLP1.html", label: "Module 13", title: "Classic NLP I: Text Preprocessing & Representation" },
    { file: "NLP2.html", label: "Module 14", title: "Classic NLP II: Classification, Topics & Embeddings" },
    { file: "Project01.html", label: "Final Project", title: "Random Forest & XGBoost" }
  ];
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

  var file = (location.pathname.split("/").pop() || "index.html");
  if (file === "index.html") return;

  var cur = null, prev = null, next = null, crumb = "";
  var sec = file.match(/^Module3_section(\d+)\.html$/);
  if (sec) {
    var n = parseInt(sec[1], 10);
    crumb = "Module 2 · Section " + n + ": " + SECTIONS[n - 1];
    prev = n > 1
      ? { file: "Module3_section" + (n - 1) + ".html", text: "Section " + (n - 1) + ": " + SECTIONS[n - 2] }
      : { file: "Module3.html", text: "Module 2 overview" };
    next = n < SECTIONS.length
      ? { file: "Module3_section" + (n + 1) + ".html", text: "Section " + (n + 1) + ": " + SECTIONS[n] }
      : { file: "Module3.html", text: "Module 2 overview" };
  } else {
    for (var i = 0; i < MODULES.length; i++) {
      if (MODULES[i].file === file) { cur = i; break; }
    }
    if (cur === null) return;
    crumb = MODULES[cur].label + ": " + MODULES[cur].title;
    if (cur > 0) prev = { file: MODULES[cur - 1].file, text: MODULES[cur - 1].label + ": " + MODULES[cur - 1].title };
    if (cur < MODULES.length - 1) next = { file: MODULES[cur + 1].file, text: MODULES[cur + 1].label + ": " + MODULES[cur + 1].title };
  }

  var css = document.createElement("style");
  css.textContent =
    ".c604-bar{display:flex;flex-wrap:wrap;gap:8px 18px;align-items:center;padding:10px 200px 10px 20px;" +
    "font:500 14px/1.4 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;background:rgba(127,127,127,.12);" +
    "border-bottom:1px solid rgba(127,127,127,.3);color:inherit;position:relative;z-index:5}" +
    ".c604-bar a,.c604-foot a{color:inherit;text-decoration:none;border-radius:8px}" +
    ".c604-bar a:hover,.c604-foot a:hover{text-decoration:underline}" +
    ".c604-bar a:focus-visible,.c604-foot a:focus-visible{outline:3px solid #60A5FA;outline-offset:2px}" +
    ".c604-home{font-weight:700}.c604-crumb{opacity:.85}" +
    ".c604-foot{display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;max-width:1100px;margin:40px auto 24px;padding:0 20px;" +
    "font:500 15px/1.4 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:inherit}" +
    ".c604-foot a{flex:1 1 260px;padding:14px 16px;border:1px solid rgba(127,127,127,.35);background:rgba(127,127,127,.08)}" +
    ".c604-foot small{display:block;opacity:.75;font-weight:400;margin-bottom:2px}" +
    ".c604-foot .c604-next{text-align:right}" +
    "@media (max-width:700px){.c604-bar{padding-right:20px;padding-top:64px}}";
  document.head.appendChild(css);

  function link(href, html, cls) {
    var a = document.createElement("a");
    a.href = href; a.innerHTML = html; if (cls) a.className = cls;
    return a;
  }
  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;"); }

  var bar = document.createElement("nav");
  bar.className = "c604-bar";
  bar.setAttribute("aria-label", "Course navigation");
  bar.appendChild(link("index.html", "IAF 604 · All modules", "c604-home"));
  var c = document.createElement("span");
  c.className = "c604-crumb"; c.textContent = crumb;
  bar.appendChild(c);
  document.body.insertBefore(bar, document.body.firstChild);

  var foot = document.createElement("nav");
  foot.className = "c604-foot";
  foot.setAttribute("aria-label", "Previous and next");
  if (prev) foot.appendChild(link(prev.file, "<small>&larr; Previous</small>" + esc(prev.text), "c604-prev"));
  foot.appendChild(link("index.html", "<small>Course home</small>All modules", "c604-mid"));
  if (next) foot.appendChild(link(next.file, "<small>Next &rarr;</small>" + esc(next.text), "c604-next"));
  document.body.appendChild(foot);
})();
