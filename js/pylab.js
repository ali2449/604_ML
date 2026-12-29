/* IAF 604 Python Lab
   A VS Code style editor (Monaco) with Python that runs in the browser (Pyodide).
   Usage on a page:
     <section class="c604-lab" id="python-lab" data-lab="labs/m01.json"> ...intro... </section>
     <script src="js/pylab.js" defer></script>
   The JSON file lists the module's code samples. Python loads on the first Run. */
(function () {
  "use strict";
  var MONACO = "https://cdn.jsdelivr.net/npm/monaco-editor@0.52.2/min/vs";
  var SCRIPT_BASE = (function () {
    var s = document.currentScript && document.currentScript.src;
    return s ? s.replace(/js\/pylab\.js.*$/, "") : "";
  })();

  var CSS = [
    ".c604-lab,.c604-asg{max-width:1100px;margin:32px auto;padding:22px 22px 18px;border:1px solid rgba(127,127,127,.35);border-radius:16px;",
    "background:rgba(127,127,127,.07);color:inherit;font:400 15px/1.55 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;box-sizing:border-box;position:relative;z-index:2}",
    ".c604-lab *,.c604-asg *{box-sizing:border-box}",
    ".c604-lab h2,.c604-asg h2{margin:0 0 6px;font:700 24px/1.25 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:inherit}",
    ".c604-lab>p,.c604-lab .c604-note{margin:6px 0;opacity:.9}",
    ".c604-lab .c604-note{padding:10px 12px;border-left:4px solid #F59E0B;background:rgba(245,158,11,.10);border-radius:8px}",
    ".c604-ide{margin-top:14px;border-radius:10px;overflow:hidden;border:1px solid #2b2b2b;background:#1e1e1e;color:#cccccc;",
    "font:13px/1.45 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;box-shadow:0 10px 30px rgba(0,0,0,.25)}",
    ".c604-tb{display:flex;flex-wrap:wrap;gap:6px;align-items:center;padding:8px 10px;background:#252526;border-bottom:1px solid #2b2b2b}",
    ".c604-tb select{flex:1 1 220px;min-width:0;max-width:100%;background:#3c3c3c;color:#f0f0f0;border:1px solid #555;border-radius:4px;padding:6px 8px;font:inherit}",
    ".c604-tb button{background:#3a3d41;color:#f0f0f0;border:1px solid #4a4a4a;border-radius:4px;padding:6px 11px;font:inherit;cursor:pointer;white-space:nowrap}",
    ".c604-tb button:hover:not(:disabled){background:#45494e}",
    ".c604-tb button:disabled{opacity:.45;cursor:default}",
    ".c604-tb button.c604-run{background:#0e639c;border-color:#1177bb;font-weight:600}",
    ".c604-tb button.c604-run:hover:not(:disabled){background:#1177bb}",
    ".c604-tb button:focus-visible,.c604-tb select:focus-visible,.c604-outhead button:focus-visible{outline:2px solid #60A5FA;outline-offset:1px}",
    ".c604-tb .c604-hint{margin-left:auto;color:#9d9d9d;font-size:12px}",
    ".c604-tabs{display:flex;background:#252526;border-bottom:1px solid #2b2b2b;overflow:hidden}",
    ".c604-tab{padding:7px 14px;background:#1e1e1e;color:#ffffff;border-top:2px solid #0e639c;font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;max-width:100%}",
    ".c604-tab .c604-dot{display:inline-block;width:8px;height:8px;border-radius:50%;background:#e2c08d;margin-left:8px;vertical-align:middle;visibility:hidden}",
    ".c604-tab.c604-dirty .c604-dot{visibility:visible}",
    ".c604-ed{height:380px;position:relative;background:#1e1e1e}",
    ".c604-ed textarea{width:100%;height:100%;border:0;resize:none;padding:10px 12px;background:#1e1e1e;color:#d4d4d4;tab-size:4;",
    "font:14px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;outline:none}",
    ".c604-outhead{display:flex;align-items:center;gap:10px;padding:5px 10px;background:#252526;border-top:1px solid #2b2b2b;color:#bbbbbb;",
    "font-size:11px;letter-spacing:.06em;text-transform:uppercase}",
    ".c604-outhead span{border-bottom:1px solid #e7e7e7;padding:2px 0;color:#e7e7e7}",
    ".c604-outhead button{margin-left:auto;background:none;border:0;color:#bbbbbb;cursor:pointer;font:inherit;text-transform:none;letter-spacing:0;font-size:12px;padding:2px 6px;border-radius:4px}",
    ".c604-outhead button:hover{background:#3a3d41;color:#fff}",
    ".c604-ide .c604-out{margin:0;border:0;border-radius:0;min-height:90px;max-height:420px;overflow:auto;padding:10px 12px;background:#181818;color:#d4d4d4;white-space:pre-wrap;word-break:break-word;",
    "font:13px/1.5 ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace}",
    ".c604-ide .c604-out span{color:#d4d4d4;opacity:1;background:none;font:inherit;animation:none}",
    ".c604-ide .c604-out span.c604-err{color:#f48771}.c604-ide .c604-out span.c604-info{color:#8a8a8a;font-style:italic}.c604-ide .c604-out span.c604-ok{color:#89d185}",
    ".c604-ide .c604-out img{display:block;max-width:100%;height:auto;margin:8px 0;background:#fff;border-radius:4px}",
    ".c604-sb{display:flex;flex-wrap:wrap;gap:4px 14px;padding:3px 10px;background:#007acc;color:#fff;font-size:12px}",
    ".c604-sb.c604-busy{background:#c27c0e}.c604-sb.c604-bad{background:#a1260d}",
    ".c604-sb .c604-pos{margin-left:auto}",
    ".c604-sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}",
    /* Assignment block */
    ".c604-asg .c604-meta{display:flex;flex-wrap:wrap;gap:8px 18px;margin:8px 0 14px;padding:10px 14px;border-radius:10px;background:rgba(127,127,127,.10);font-size:14px}",
    ".c604-asg .c604-meta b{font-weight:700}",
    ".c604-asg h3{margin:18px 0 6px;font:700 18px/1.3 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:inherit}",
    ".c604-asg ol,.c604-asg ul{margin:6px 0 6px 22px;padding:0}.c604-asg li{margin:4px 0}",
    ".c604-asg .c604-task{margin:10px 0;padding:12px 14px;border:1px solid rgba(127,127,127,.3);border-radius:10px}",
    ".c604-asg .c604-task h4{margin:0 0 4px;font:700 16px/1.35 system-ui,-apple-system,'Segoe UI',Roboto,sans-serif;color:inherit;display:flex;gap:10px;justify-content:space-between}",
    ".c604-asg .c604-pts{white-space:nowrap;font-weight:600;opacity:.85}",
    ".c604-asg table{width:100%;border-collapse:collapse;margin:8px 0;font-size:14px}",
    ".c604-asg th,.c604-asg td{border:1px solid rgba(127,127,127,.35);padding:7px 9px;text-align:left;vertical-align:top}",
    ".c604-asg th{background:rgba(127,127,127,.12)}",
    ".c604-asg .c604-links{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;margin:10px 0}",
    ".c604-asg .c604-links a{color:inherit}",
    ".c604-asg .c604-links img{display:block;height:20px}",
    ".c604-asg code,.c604-lab code{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-size:.92em;background:rgba(127,127,127,.15);padding:1px 5px;border-radius:4px}",
    ".c604-asg .c604-tblwrap{overflow-x:auto}",
    "@media (max-width:1140px){.c604-lab,.c604-asg{margin:28px 16px}}",
    "@media (max-width:640px){.c604-lab,.c604-asg{padding:16px 12px;margin:24px 8px}.c604-ed{height:300px}.c604-tb .c604-hint{display:none}",
    ".c604-tb button{padding:6px 9px}.c604-lab h2,.c604-asg h2{font-size:21px}}"
  ].join("");

  function el(tag, attrs, text) {
    var e = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === "class") e.className = attrs[k];
      else if (k.indexOf("on") === 0) e.addEventListener(k.slice(2), attrs[k]);
      else e.setAttribute(k, attrs[k]);
    }
    if (text != null) e.textContent = text;
    return e;
  }

  // ---------- Monaco (loaded once, on demand) ----------
  var monacoPromise = null;
  function loadMonaco() {
    if (monacoPromise) return monacoPromise;
    monacoPromise = new Promise(function (resolve, reject) {
      if (window.monaco && window.monaco.editor) return resolve(window.monaco);
      var css = el("link", { rel: "stylesheet", href: MONACO + "/editor/editor.main.css" });
      document.head.appendChild(css);
      window.MonacoEnvironment = {
        getWorkerUrl: function () {
          return "data:text/javascript;charset=utf-8," + encodeURIComponent(
            "self.MonacoEnvironment={baseUrl:'" + MONACO.replace(/vs$/, "") + "'};" +
            "importScripts('" + MONACO + "/base/worker/workerMain.js');");
        }
      };
      var s = el("script", { src: MONACO + "/loader.js" });
      s.onload = function () {
        var amdRequire = window.require;
        amdRequire.config({ paths: { vs: MONACO } });
        amdRequire(["vs/editor/editor.main"], function () {
          // Keep other libraries on the page from treating the page as an AMD loader.
          try { if (window.define && window.define.amd) delete window.define.amd; } catch (e) {}
          resolve(window.monaco);
        }, reject);
      };
      s.onerror = reject;
      document.head.appendChild(s);
      setTimeout(function () { reject(new Error("editor timeout")); }, 25000);
    });
    return monacoPromise;
  }

  // ---------- One shared Python worker per page ----------
  var worker = null, workerReady = false, listeners = [];
  function startWorker() {
    if (worker) return worker;
    worker = new Worker(SCRIPT_BASE + "js/pylab-worker.js?v=3", { type: "module" });
    worker.onmessage = function (ev) {
      if (ev.data.type === "ready") workerReady = true;
      listeners.forEach(function (fn) { fn(ev.data); });
    };
    worker.onerror = function (e) {
      listeners.forEach(function (fn) { fn({ type: "fatal", text: e.message || "Python worker failed to start." }); });
    };
    var base = new URL(SCRIPT_BASE || "./", location.href).href;
    worker.postMessage({ type: "init", base: base });
    return worker;
  }
  function stopWorker() {
    if (worker) worker.terminate();
    worker = null; workerReady = false;
  }

  // ---------- A lab instance ----------
  function Lab(root, data) {
    var self = this;
    var page = location.pathname.split("/").pop() || "index.html";
    var samples = data.samples || [];
    var cur = 0, editor = null, textarea = null, running = false, t0 = 0;
    var storeKey = function (i) { return "c604lab:" + page + ":" + (samples[i].id || i); };

    var ide = el("div", { class: "c604-ide" });
    var tb = el("div", { class: "c604-tb", role: "toolbar", "aria-label": "Python Lab tools" });
    var selId = "c604-sel-" + Math.random().toString(36).slice(2, 8);
    var lab = el("label", { for: selId, class: "c604-sr" }, "Choose a code sample");
    var sel = el("select", { id: selId });
    samples.forEach(function (s, i) { sel.appendChild(el("option", { value: String(i) }, s.title)); });
    var runB = el("button", { type: "button", class: "c604-run", title: "Run (Ctrl+Enter)" }, "▶ Run");
    var stopB = el("button", { type: "button", title: "Stop the running code", disabled: "" }, "■ Stop");
    var resetB = el("button", { type: "button", title: "Put the original sample back" }, "↺ Reset");
    var copyB = el("button", { type: "button", title: "Copy the code" }, "Copy");
    var dlB = el("button", { type: "button", title: "Download the code as a .py file" }, "⬇ .py");
    var hint = el("span", { class: "c604-hint" }, "Ctrl+Enter runs · edits are saved in this browser");
    [lab, sel, runB, stopB, resetB, copyB, dlB, hint].forEach(function (n) { tb.appendChild(n); });

    var tabs = el("div", { class: "c604-tabs" });
    var tab = el("div", { class: "c604-tab" });
    var tabName = el("span"); tab.appendChild(tabName); tab.appendChild(el("span", { class: "c604-dot", title: "Edited" }));
    tabs.appendChild(tab);
    var ed = el("div", { class: "c604-ed" });
    var outHead = el("div", { class: "c604-outhead" });
    outHead.appendChild(el("span", null, "Output"));
    var clearB = el("button", { type: "button" }, "Clear output");
    outHead.appendChild(clearB);
    var out = el("div", { class: "c604-out", role: "log", "aria-live": "polite", tabindex: "0" });
    var sb = el("div", { class: "c604-sb" });
    var sbState = el("span", null, "Python loads when you press Run");
    var sbPos = el("span", { class: "c604-pos" }, "Python 3 · Pyodide");
    sb.appendChild(sbState); sb.appendChild(sbPos);
    [tb, tabs, ed, outHead, out, sb].forEach(function (n) { ide.appendChild(n); });
    root.appendChild(ide);

    function fileName(i) {
      var s = samples[i];
      return (s.file || (s.id || ("sample" + (i + 1)))).replace(/[^\w.-]+/g, "_").replace(/(\.py)?$/, ".py");
    }
    function getCode() { return editor ? editor.getValue() : textarea.value; }
    function setCode(c) {
      if (editor) { editor.setValue(c); editor.setScrollTop(0); }
      else textarea.value = c;
    }
    function markDirty() {
      var c = getCode();
      var orig = samples[cur].code;
      tab.classList.toggle("c604-dirty", c !== orig);
      try { if (c !== orig) localStorage.setItem(storeKey(cur), c); else localStorage.removeItem(storeKey(cur)); } catch (e) {}
    }
    function load(i) {
      cur = i;
      sel.value = String(i);
      tabName.textContent = fileName(i);
      var saved = null;
      try { saved = localStorage.getItem(storeKey(i)); } catch (e) {}
      setCode(saved != null ? saved : samples[i].code);
      markDirty();
    }
    function write(text, cls) {
      var span = el("span", cls ? { class: cls } : null, text);
      out.appendChild(span);
      out.scrollTop = out.scrollHeight;
    }
    function state(text, kind) {
      sbState.textContent = text;
      sb.classList.toggle("c604-busy", kind === "busy");
      sb.classList.toggle("c604-bad", kind === "bad");
    }
    function setRunning(r) {
      running = r;
      runB.disabled = r; stopB.disabled = !r;
    }

    function onMsg(m) {
      if (!running && m.type !== "ready" && m.type !== "fatal" && m.type !== "status") return;
      if (m.type === "status") { if (running) state(m.text, "busy"); }
      else if (m.type === "ready") { state("Python " + (m.version || "") + " ready", null); }
      else if (m.type === "out") write(m.text);
      else if (m.type === "err") write(m.text, "c604-err");
      else if (m.type === "fig") {
        var img = el("img", { alt: "Figure from your code", src: "data:image/png;base64," + m.png });
        out.appendChild(img); out.scrollTop = out.scrollHeight;
      } else if (m.type === "done") {
        var secs = ((performance.now() - t0) / 1000).toFixed(1);
        write((m.ok ? "✓ Finished" : "✗ Stopped with an error") + " in " + secs + " s\n", m.ok ? "c604-ok" : "c604-info");
        state(m.ok ? "Ready" : "Error: see the output", m.ok ? null : "bad");
        setRunning(false);
      } else if (m.type === "fatal") {
        write("Python could not start in this browser: " + m.text + "\nYou can still run this code in the module's Colab notebook (link at the top of the page).\n", "c604-err");
        state("Python unavailable", "bad");
        setRunning(false);
        stopWorker();
      }
    }

    function run() {
      if (running) return;
      setRunning(true);
      t0 = performance.now();
      if (out.childNodes.length) write("\n");
      write("$ python " + fileName(cur) + "\n", "c604-info");
      if (!workerReady) state("Loading Python (first time takes 10 to 30 seconds)…", "busy");
      startWorker();
      listeners = [onMsg];
      worker.postMessage({ type: "run", code: getCode() });
    }
    function stop() {
      if (!running) return;
      stopWorker();
      write("■ Stopped. Python will restart on the next run.\n", "c604-err");
      state("Stopped", "bad");
      setRunning(false);
    }

    runB.addEventListener("click", run);
    stopB.addEventListener("click", stop);
    resetB.addEventListener("click", function () {
      if (getCode() !== samples[cur].code && !confirm("Put the original sample back? Your edits to this sample will be lost.")) return;
      try { localStorage.removeItem(storeKey(cur)); } catch (e) {}
      load(cur);
    });
    copyB.addEventListener("click", function () {
      var c = getCode();
      var done = function () { copyB.textContent = "Copied ✓"; setTimeout(function () { copyB.textContent = "Copy"; }, 1500); };
      if (navigator.clipboard) navigator.clipboard.writeText(c).then(done, function () {});
    });
    dlB.addEventListener("click", function () {
      var a = el("a", { href: URL.createObjectURL(new Blob([getCode()], { type: "text/x-python" })), download: fileName(cur) });
      document.body.appendChild(a); a.click(); a.remove();
    });
    clearB.addEventListener("click", function () { out.textContent = ""; });
    sel.addEventListener("change", function () { load(parseInt(sel.value, 10)); });

    function useTextarea() {
      ed.textContent = "";
      textarea = el("textarea", { spellcheck: "false", "aria-label": "Python code editor", autocapitalize: "off", autocomplete: "off" });
      textarea.addEventListener("keydown", function (e) {
        if (e.key === "Tab") {
          e.preventDefault();
          var s = textarea.selectionStart, en = textarea.selectionEnd;
          textarea.value = textarea.value.slice(0, s) + "    " + textarea.value.slice(en);
          textarea.selectionStart = textarea.selectionEnd = s + 4;
          markDirty();
        } else if ((e.ctrlKey || e.metaKey) && e.key === "Enter") { e.preventDefault(); run(); }
      });
      textarea.addEventListener("input", markDirty);
      ed.appendChild(textarea);
      load(cur);
    }

    // Start with a plain editor right away, then swap in Monaco when it arrives.
    useTextarea();
    loadMonaco().then(function (monaco) {
      var code = textarea.value;
      ed.textContent = ""; textarea = null;
      editor = monaco.editor.create(ed, {
        value: code, language: "python", theme: "vs-dark", automaticLayout: true,
        fontSize: window.innerWidth < 640 ? 13 : 14, minimap: { enabled: false }, scrollBeyondLastLine: false,
        tabSize: 4, insertSpaces: true, wordWrap: "on", renderWhitespace: "none", fixedOverflowWidgets: true,
        scrollbar: { alwaysConsumeMouseWheel: false }, ariaLabel: "Python code editor"
      });
      editor.addCommand(monaco.KeyMod.CtrlCmd | monaco.KeyCode.Enter, run);
      editor.onDidChangeModelContent(markDirty);
      editor.onDidChangeCursorPosition(function (e) {
        sbPos.textContent = "Ln " + e.position.lineNumber + ", Col " + e.position.column + " · Python 3 · Pyodide";
      });
    }).catch(function () { /* the plain editor stays; everything still works */ });
  }

  function init() {
    var labs = document.querySelectorAll(".c604-lab[data-lab]");
    if (!labs.length && !document.querySelector(".c604-asg")) return;
    var st = el("style"); st.textContent = CSS; document.head.appendChild(st);
    Array.prototype.forEach.call(labs, function (root) {
      var src = root.getAttribute("data-lab");
      var go = function () {
        fetch(new URL(src, SCRIPT_BASE || location.href).href, { cache: "no-cache" })
          .then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); })
          .then(function (data) { new Lab(root, data); })
          .catch(function (e) { root.appendChild(el("p", { class: "c604-note" }, "The Python Lab could not load its samples (" + e.message + "). Please reload the page.")); });
      };
      // Build the lab when it is close to the screen, so the rest of the page loads first.
      if ("IntersectionObserver" in window) {
        var io = new IntersectionObserver(function (ents) {
          if (ents.some(function (x) { return x.isIntersecting; })) { io.disconnect(); go(); }
        }, { rootMargin: "800px 0px" });
        io.observe(root);
      } else go();
    });
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
