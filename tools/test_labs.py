"""Run every Python Lab sample (labs/<key>.json, e.g. m04, m08a) with local Python to check it works.
Usage: python tools/test_labs.py [keys or numbers, e.g. m07 8a 15].  Data loads from the local repo copy."""
import contextlib, io, json, os, sys, time, traceback
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"
def key(a):
    a = a.lower().lstrip("m")
    return "m%02d%s" % (int(a.rstrip("ab")), a[-1] if a[-1] in "ab" else "")
nums = [key(a) for a in sys.argv[1:]] or sorted(f[:-5] for f in os.listdir(os.path.join(ROOT, "labs")) if f.endswith(".json"))
bad = 0
os.chdir(ROOT)
for n in nums:
    data = json.load(open(os.path.join(ROOT, "labs", n + ".json")))
    for s in data["samples"]:
        code = s["code"].replace(URL, ROOT + "/")
        if "import torch" in code:      # PyTorch cannot run in the browser lab: syntax check only
            compile(code, "<lab>", "exec")
            print("SYN %-4s %-45s (PyTorch: syntax checked only)" % (n, s["title"][:45]))
            continue
        buf = io.StringIO(); t = time.time(); ok = True
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                exec(compile(code, "<lab>", "exec"), {"__name__": "__main__"})
        except Exception:
            ok = False; bad += 1; err = traceback.format_exc()
        figs = len(plt.get_fignums()); plt.close("all")
        print("%s %-4s %-45s %5.1fs figs=%d out=%d lines" % ("OK " if ok else "BAD", n, s["title"][:45], time.time() - t, figs, buf.getvalue().count("\n")))
        if not ok: print(err[-1500:])
        if os.environ.get("SHOW"): print(buf.getvalue()[:3000])
sys.exit(1 if bad else 0)
