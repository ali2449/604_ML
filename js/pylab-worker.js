/* IAF 604 Python Lab: runs Python in the browser with Pyodide (inside a module Web Worker,
   so the page stays responsive and Stop can end a long run). */
var PYODIDE_VERSION = "314.0.8";
var INDEX_URL = "https://cdn.jsdelivr.net/pyodide/v" + PYODIDE_VERSION + "/full/";
var BASE = "";          // site root, sent by the page (where the course CSV files live)
var pyodide = null;
var ready = null;

self.c604_fig = function (b64) { post("fig", { png: b64 }); };
function post(type, data) { data = data || {}; data.type = type; self.postMessage(data); }

var SETUP = [
  "import sys, io, os, base64, builtins, traceback",
  "os.environ['MPLBACKEND'] = 'AGG'",
  "_c604_base = ''",
  "def _c604_local_path(p):",
  "    # Map links to this course repo onto the copy served with the site.",
  "    s = str(p)",
  "    for pre in ('https://raw.githubusercontent.com/ali2449/604_ML/main/',",
  "                'https://github.com/ali2449/604_ML/raw/main/',",
  "                'https://ali2449.github.io/604_ML/'):",
  "        if s.startswith(pre):",
  "            return s[len(pre):]",
  "    return None",
  "def _c604_fetch(rel):",
  "    # Download a course file once and keep it in the browser's virtual disk.",
  "    if os.path.exists(rel):",
  "        return rel",
  "    from pyodide.http import open_url",
  "    txt = open_url(_c604_base + rel).getvalue()",
  "    d = os.path.dirname(rel)",
  "    if d:",
  "        os.makedirs(d, exist_ok=True)",
  "    with open(rel, 'w', encoding='utf-8') as fh:",
  "        fh.write(txt)",
  "    return rel",
  "def _c604_open_any(p):",
  "    s = str(p)",
  "    loc = _c604_local_path(s)",
  "    if loc is not None:",
  "        return _c604_fetch(loc)",
  "    if s.startswith('http://') or s.startswith('https://'):",
  "        from pyodide.http import open_url",
  "        return open_url(s)",
  "    if not os.path.exists(s) and not os.path.isabs(s):",
  "        try:",
  "            return _c604_fetch(s)",
  "        except Exception:",
  "            pass",
  "    return p",
  "def _c604_patch_pandas():",
  "    import pandas as pd",
  "    if getattr(pd, '_c604_patched', False):",
  "        return",
  "    orig = pd.read_csv",
  "    def read_csv(filepath_or_buffer, *a, **k):",
  "        if isinstance(filepath_or_buffer, (str, os.PathLike)):",
  "            filepath_or_buffer = _c604_open_any(filepath_or_buffer)",
  "        return orig(filepath_or_buffer, *a, **k)",
  "    read_csv.__doc__ = orig.__doc__",
  "    pd.read_csv = read_csv",
  "    pd._c604_patched = True",
  "def _c604_input(prompt=''):",
  "    raise RuntimeError('input() is not available in the browser Python Lab. Put the value in a variable instead, for example: name = \"Ada\"')",
  "builtins.input = _c604_input",
  "def _c604_emit_figs():",
  "    if 'matplotlib.pyplot' not in sys.modules:",
  "        return",
  "    import matplotlib.pyplot as plt, js",
  "    sys.stdout.flush(); sys.stderr.flush()",
  "    import warnings",
  "    for n in plt.get_fignums():",
  "        fig = plt.figure(n)",
  "        buf = io.BytesIO()",
  "        with warnings.catch_warnings():",
  "            warnings.simplefilter('ignore')",
  "            fig.savefig(buf, format='png', dpi=96, bbox_inches='tight')",
  "        js.c604_fig(base64.b64encode(buf.getvalue()).decode('ascii'))",
  "    plt.close('all')",
  "def _c604_prepare(code):",
  "    # Import and patch pandas / matplotlib before the student's code runs.",
  "    if 'pandas' in code:",
  "        try: _c604_patch_pandas()",
  "        except ImportError: pass",
  "    if 'matplotlib' in code or 'seaborn' in code:",
  "        try:",
  "            import matplotlib",
  "            matplotlib.use('AGG')",
  "            import matplotlib.pyplot as plt",
  "            plt.rcParams['figure.figsize'] = (6.4, 4.2)",
  "            plt.show = lambda *a, **k: _c604_emit_figs()",
  "        except ImportError: pass",
  "def _c604_format_exc(e):",
  "    tb = traceback.extract_tb(e.__traceback__)",
  "    user = [i for i, f in enumerate(tb) if f.filename == '<lab>']",
  "    out = ''",
  "    if user:",
  "        out = 'Traceback (most recent call last):\\n' + ''.join(traceback.format_list([f for f in tb[user[0]:] if f.filename == '<lab>']))",
  "    out += ''.join(traceback.format_exception_only(type(e), e))",
  "    return out",
  "async def _c604_run(code):",
  "    from pyodide.code import eval_code_async",
  "    ns = {'__name__': '__main__'}",
  "    ok = True",
  "    try:",
  "        _c604_prepare(code)",
  "        res = await eval_code_async(code, ns, filename='<lab>')",
  "        if res is not None:",
  "            print(repr(res))",
  "    except BaseException as e:",
  "        ok = False",
  "        sys.stdout.flush()",
  "        sys.stderr.write(_c604_format_exc(e))",
  "    finally:",
  "        try:",
  "            _c604_emit_figs()",
  "        except Exception as e:",
  "            sys.stderr.write('Could not draw a figure: %s\\n' % e)",
  "        sys.stdout.flush(); sys.stderr.flush()",
  "    return ok",
].join("\n");

// Packages the lab can load from Pyodide when a sample imports them.
var IMPORT_RE = /^\s*(?:from\s+([A-Za-z_][\w]*)|import\s+([A-Za-z_][\w]*(?:\s*,\s*[A-Za-z_][\w]*)*))/gm;

function wantedModules(code) {
  var mods = {}, m;
  IMPORT_RE.lastIndex = 0;
  while ((m = IMPORT_RE.exec(code))) {
    if (m[1]) mods[m[1]] = 1;
    if (m[2]) m[2].split(",").forEach(function (s) { mods[s.trim().split(/\s+/)[0]] = 1; });
  }
  return Object.keys(mods);
}

function init() {
  if (ready) return ready;
  ready = (async function () {
    post("status", { text: "Loading Python (first time takes 10 to 30 seconds)…" });
    // Pyodide 314+ only runs in module workers, so load its ES module build.
    var mod = await import(INDEX_URL + "pyodide.mjs");
    pyodide = await mod.loadPyodide({ indexURL: INDEX_URL });
    pyodide.setStdout({ batched: function (s) { post("out", { text: s + "\n" }); } });
    pyodide.setStderr({ batched: function (s) { post("err", { text: s + "\n" }); } });
    pyodide.runPython(SETUP);
    pyodide.globals.set("_c604_base", BASE);
    post("ready", { version: pyodide.version });
  })();
  return ready;
}

var NOT_IN_BROWSER = {
  torch: "PyTorch",
  torchvision: "PyTorch",
  tensorflow: "TensorFlow",
  keras: "Keras",
  gensim: "gensim",
  umap: "umap-learn",
  google: "Google Colab tools"
};

async function run(code) {
  await init();
  var mods = wantedModules(code);
  for (var i = 0; i < mods.length; i++) {
    if (NOT_IN_BROWSER[mods[i]]) {
      post("err", { text: NOT_IN_BROWSER[mods[i]] + " does not run in the browser Python Lab. Use this module's Colab notebook for that part (link at the top of the page).\n" });
      post("done", { ok: false });
      return;
    }
  }
  try {
    post("status", { text: "Loading packages…" });
    await pyodide.loadPackagesFromImports(code, {
      messageCallback: function (msg) { if (/^Loading /.test(msg)) post("status", { text: msg }); },
      errorCallback: function (msg) { post("err", { text: msg + "\n" }); }
    });
  } catch (e) {
    post("err", { text: "Could not load a package: " + e.message + "\n" });
  }
  post("status", { text: "Running…" });
  var ok = false;
  try {
    var runner = pyodide.globals.get("_c604_run");
    ok = await runner(code);
    runner.destroy();
  } catch (e) {
    post("err", { text: String(e.message || e) + "\n" });
  }
  post("done", { ok: ok });
}

self.onmessage = function (ev) {
  var d = ev.data || {};
  if (d.type === "init") {
    BASE = d.base || "";
    init().catch(function (e) { post("fatal", { text: String(e && e.message || e) }); });
  } else if (d.type === "run") {
    run(d.code).catch(function (e) {
      post("err", { text: String(e && e.message || e) + "\n" });
      post("done", { ok: false });
    });
  }
};
