"""Build the Python Lab samples and the module assignments for the IAF 604 site.

Each page has a key: m01 ... m14 for one-page modules, m08a / m08b etc. for the two parts of a module,
and m15 for the final project.

Sources (edit these):
  labs/src/<key>/*.py         code samples shown in the page's Python Lab
                              (first line: "# title: Sample title")
  assignments/src/<key>.py    the assignment for that page (a SPEC dictionary: num = module number,
                              part = "A"/"B" for two-part modules)

Outputs (generated, do not edit by hand):
  labs/<key>.json                          samples for the Python Lab on the page
  assignments/ModuleNN[A|B]_Assignment.ipynb  starter notebook for students (no solutions)
  the Python Lab + Assignment block inside each page, between
  <!-- c604-lab:start --> and <!-- c604-lab:end -->

Run from the repository root:   python tools/build_labs.py [keys, e.g. m07 m08a]   (no arguments = all)
"""
import html
import importlib.util
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "ali2449/604_ML"
BASE_URL = "https://raw.githubusercontent.com/%s/main/" % REPO
START, END = "<!-- c604-lab:start -->", "<!-- c604-lab:end -->"
SCRIPT_TAG = '<script src="js/pylab.js?v=3" defer></script>'


def load_spec(key):
    path = os.path.join(ROOT, "assignments", "src", "%s.py" % key)
    spec = importlib.util.spec_from_file_location("spec_" + key, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    s = mod.SPEC
    s["key"] = key
    s["label"] = "Module %d%s" % (s["num"], s.get("part") or "")   # e.g. "Module 8A"
    s["code"] = "%02d%s" % (s["num"], s.get("part") or "")          # e.g. "08A"
    return s


def load_samples(key):
    d = os.path.join(ROOT, "labs", "src", key)
    out = []
    for name in sorted(os.listdir(d)):
        if not name.endswith(".py"):
            continue
        code = open(os.path.join(d, name), encoding="utf-8").read()
        first, _, rest = code.partition("\n")
        m = re.match(r"#\s*title:\s*(.+)", first)
        title = m.group(1).strip() if m else name
        if m:
            code = rest
        sid = re.sub(r"^\d+_", "", name[:-3])
        out.append({"id": sid, "title": title, "file": name, "code": code.strip("\n") + "\n"})
    return out


def starter_code(spec):
    parts = ['# Starter code for the %s assignment.' % spec["label"],
             '# Fill in every TODO, run it, then copy your work into the assignment notebook.',
             '# (Edits are saved in this browser only. Your submission is the notebook.)', '']
    parts.append(spec["setup_code"].strip("\n"))
    for i, t in enumerate(spec["tasks"], 1):
        if t.get("code"):
            parts += ["", "", "# " + "=" * 60, "# Task %d: %s (%d pts)" % (i, t["title"], t["points"]),
                      "# " + "=" * 60, t["code"].strip("\n")]
    return "\n".join(parts) + "\n"


SCRATCH = """# Write any Python here and press Run.
# Course data files you can load with pd.read_csv(BASE_URL + "<file name>"):
#   housing_sample_dataset.csv, breast_cancer_wisconsin.csv, movie_reviews.csv,
#   data/m02_ab_test_ecommerce.csv, data/m04_messy_customers.csv,
#   data/m07_customers.csv, data/m09_trips.csv
BASE_URL = "https://raw.githubusercontent.com/ali2449/604_ML/main/"

print("Hello from Python in the browser!")
"""


# ---------------------------------------------------------------- notebook
def md_cell(text):
    lines = text.strip("\n").split("\n")
    return {"cell_type": "markdown", "metadata": {}, "source": [l + "\n" for l in lines[:-1]] + [lines[-1]]}


def code_cell(text):
    lines = text.strip("\n").split("\n")
    return {"cell_type": "code", "execution_count": None, "metadata": {}, "outputs": [],
            "source": [l + "\n" for l in lines[:-1]] + [lines[-1]]}


def html_to_md(s):
    """Small converter for the limited HTML used in specs."""
    s = re.sub(r"<code>(.*?)</code>", r"`\1`", s, flags=re.S)
    s = re.sub(r"<(b|strong)>(.*?)</\1>", r"**\2**", s, flags=re.S)
    s = re.sub(r"<(i|em)>(.*?)</\1>", r"*\2*", s, flags=re.S)
    s = re.sub(r'<a href="([^"]+)"[^>]*>(.*?)</a>', r"[\2](\1)", s, flags=re.S)
    s = re.sub(r"<br\s*/?>", "  \n", s)
    s = re.sub(r"<[^>]+>", "", s)
    return html.unescape(s)


def build_notebook(spec):
    cells = []
    colab = "https://colab.research.google.com/github/%s/blob/main/assignments/%s" % (REPO, spec["nb_name"])
    head = ["# IAF 604 · %s Assignment: %s" % (spec["label"], spec["title"]), "",
            "[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](%s)" % colab, "",
            "| | |", "|---|---|",
            "| **Points** | %d%s |" % (spec["points"], part_note(spec)),
            "| **Due** | %s |" % spec.get("due", "[Instructor: add the due date]"),
            "| **Estimated time** | %s |" % spec["est_time"],
            "| **Dataset** | %s |" % "; ".join("`%s`" % d[0] for d in spec["datasets"]),
            "", "**Your name:** ", "", "## Overview", "", html_to_md(spec["overview"]), "",
            "### Learning objectives", ""]
    head += ["- " + html_to_md(o) for o in spec["objectives"]]
    head += ["", "### Dataset", ""]
    head += ["- `%s`: %s" % (d[0], html_to_md(d[1])) for d in spec["datasets"]]
    head += ["", "### How to work", "",
             "1. Run the **Setup** cell first. It loads the data straight from the course repository.",
             "2. Work through the tasks in order. Replace every `TODO` (and every `None` placeholder) with your own code.",
             "3. Answer the written questions in the markdown cells marked **Your answer**, in full sentences.",
             "4. Before you submit: *Runtime → Restart and run all* (Colab) or *Kernel → Restart & Run All* (Jupyter), and check that every cell runs without errors and shows its output.",
             "5. Submit on Canvas: download the notebook as .ipynb, rename it `%s` and upload it to the %s assignment in Canvas." % (canvas_name(spec), spec["label"])]
    cells.append(md_cell("\n".join(head)))
    cells.append(md_cell("## Grading rubric (%d points)\n\n| Task | Points | Full credit looks like |\n|---|---|---|\n" % spec["points"] +
                         "\n".join("| %s | %d | %s |" % (html_to_md(r[0]), r[1], html_to_md(r[2])) for r in spec["rubric"])))
    cells.append(md_cell("## Setup"))
    cells.append(code_cell(spec["setup_code"]))
    for i, t in enumerate(spec["tasks"], 1):
        body = ["## Task %d: %s (%d points)" % (i, t["title"], t["points"]), "", html_to_md(t["text"])]
        if t.get("items"):
            body.append("")
            body += ["%d. %s" % (j, html_to_md(it)) for j, it in enumerate(t["items"], 1)]
        if t.get("deliverable"):
            body += ["", "**Deliverable:** " + html_to_md(t["deliverable"])]
        cells.append(md_cell("\n".join(body)))
        if t.get("code"):
            cells.append(code_cell(t["code"]))
        for q in t.get("questions", []):
            cells.append(md_cell("**Question:** %s\n\n**Your answer:** " % html_to_md(q)))
    sub = ["## Submit on Canvas", "", html_to_md(canvas_line(spec)), "", "Checklist:", ""] + ["- [ ] " + html_to_md(d) for d in deliverables(spec)]
    sub += ["", "*Academic integrity: write your own code and your own explanations. If you use an AI assistant or any outside source, say where and how in a short note at the end of the notebook.*"]
    cells.append(md_cell("\n".join(sub)))
    for i, c in enumerate(cells):
        c["id"] = "a%s-%02d" % (spec["code"].lower(), i)
    return {"cells": cells, "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
                                         "language_info": {"name": "python"}, "colab": {"provenance": []}},
            "nbformat": 4, "nbformat_minor": 5}


# ---------------------------------------------------------------- page block
def canvas_name(spec):
    return "LastName_FirstName_Module%s.ipynb" % spec["code"]


def part_note(spec):
    if not spec.get("part"):
        return ""
    return " (Part %s; Parts A and B count equally toward the Module %d assignment grade)" % (spec["part"], spec["num"])


def deliverables(spec):
    # The notebook is submitted on Canvas under a consistent file name.
    nb = "<code>%s</code>" % spec["nb_name"]
    return [d.replace("completed " + nb, "completed notebook, renamed <code>%s</code>" % canvas_name(spec)) for d in spec["deliverables"]]


def canvas_line(spec):
    return ("Submit online on <b>Canvas</b>: open the %s assignment in the IAF 604 Canvas course and upload your files before the due date. "
            "In Colab, use <i>File &rarr; Download &rarr; Download .ipynb</i> to get the notebook file. "
            "Name it <code>%s</code> (for example <code>Smith_Jordan_Module%s.ipynb</code>) and keep any other file names given below." % (spec["label"], canvas_name(spec), spec["code"]))


def esc(s):
    return html.escape(s, quote=True)


def lab_only_block(spec, nl):
    return nl.join([START,
        '<section class="c604-lab" id="python-lab" data-lab="labs/%s.json" aria-labelledby="python-lab-title">' % spec["key"],
        '  <h2 id="python-lab-title">%s</h2>' % spec["lab_title"],
        '  <p>%s</p>' % spec["lab_intro"],
        '  <noscript><p class="c604-note">The Python Lab needs JavaScript. You can run the same code in the starter notebook in Colab.</p></noscript>',
        '</section>', SCRIPT_TAG, END])


def page_block(spec, nl):
    if spec.get("lab_only"):
        return lab_only_block(spec, nl)
    nb = spec["nb_name"]
    colab = "https://colab.research.google.com/github/%s/blob/main/assignments/%s" % (REPO, nb)
    gh = "https://github.com/%s/blob/main/assignments/%s" % (REPO, nb)
    L = [START,
         '<section class="c604-lab" id="python-lab" data-lab="labs/%s.json" aria-labelledby="python-lab-title">' % spec["key"],
         '  <h2 id="python-lab-title">Python Lab: run this module\'s code in your browser</h2>',
         '  <p>Pick a sample, edit it and press <b>Run</b> (or Ctrl+Enter). Python, NumPy, pandas, scikit-learn and matplotlib run right here in the page; nothing to install. The first run downloads Python, which takes 10 to 30 seconds. The last sample in the list is the starter code for this module\'s assignment.</p>']
    if spec.get("lab_note"):
        L.append('  <p class="c604-note">%s</p>' % spec["lab_note"])
    L += ['  <noscript><p class="c604-note">The Python Lab needs JavaScript. You can run the same code in this module\'s Colab notebook.</p></noscript>',
          '</section>',
          '<section class="c604-asg" id="assignment" aria-labelledby="assignment-title">',
          '  <h2 id="assignment-title">%s Assignment: %s</h2>' % (spec["label"], esc(spec["title"])),
          '  <div class="c604-meta"><span><b>Points:</b> %d%s</span><span><b>Due:</b> %s</span><span><b>Estimated time:</b> %s</span><span><b>Dataset:</b> %s</span></div>' % (
              spec["points"], esc(part_note(spec)), esc(spec.get("due", "[Instructor: add the due date]")), esc(spec["est_time"]),
              ", ".join("<code>%s</code>" % esc(d[0]) for d in spec["datasets"])),
          '  <p>%s</p>' % spec["overview"],
          '  <div class="c604-links"><b>Starter notebook:</b> <a href="%s" target="_blank" rel="noopener"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open the assignment in Colab"></a> <a href="assignments/%s" download="%s">Download .ipynb</a> <a href="%s" target="_blank" rel="noopener">View on GitHub</a> <a href="#python-lab">Try the starter code in the Python Lab</a></div>' % (colab, nb, nb, gh),
          '  <h3>Learning objectives</h3>', '  <ul>']
    L += ['    <li>%s</li>' % o for o in spec["objectives"]]
    L += ['  </ul>', '  <h3>Dataset</h3>', '  <ul>']
    L += [('    <li><a href="%s"><code>%s</code></a>: %s</li>' % (esc(d[0]), esc(d[0]), d[1])) if d[0].endswith(".csv")
          else '    <li><b>%s</b>: %s</li>' % (esc(d[0]), d[1]) for d in spec["datasets"]]
    L += ['  </ul>', '  <h3>Tasks</h3>']
    for i, t in enumerate(spec["tasks"], 1):
        L.append('  <div class="c604-task">')
        L.append('    <h4><span>Task %d: %s</span><span class="c604-pts">%d pts</span></h4>' % (i, esc(t["title"]), t["points"]))
        L.append('    <p>%s</p>' % t["text"])
        if t.get("items"):
            L.append('    <ol>' + "".join("<li>%s</li>" % it for it in t["items"]) + '</ol>')
        if t.get("questions"):
            L.append('    <p><b>Answer in writing:</b></p><ul>' + "".join("<li>%s</li>" % q for q in t["questions"]) + '</ul>')
        if t.get("deliverable"):
            L.append('    <p><b>Deliverable:</b> %s</p>' % t["deliverable"])
        L.append('  </div>')
    L += ['  <h3>How to submit: Canvas</h3>', '  <p>%s</p>' % canvas_line(spec), '  <p><b>Upload:</b></p>', '  <ul>']
    L += ['    <li>%s</li>' % d for d in deliverables(spec)]
    L += ['  </ul>', '  <h3>Grading rubric</h3>',
          '  <div class="c604-tblwrap"><table><thead><tr><th>Task</th><th>Points</th><th>Full credit looks like</th></tr></thead><tbody>']
    L += ['    <tr><td>%s</td><td>%d</td><td>%s</td></tr>' % r for r in spec["rubric"]]
    L += ['    <tr><th>Total</th><th>%d</th><th></th></tr>' % spec["points"], '  </tbody></table></div>',
          '  <p><i>Write your own code and explanations. If you use an AI assistant or any outside source, say where and how in a short note at the end of your notebook.</i></p>',
          '</section>', SCRIPT_TAG, END]
    return nl.join(L)


def update_page(spec):
    path = os.path.join(ROOT, spec["file"])
    raw = open(path, "rb").read().decode("utf-8")
    nl = "\r\n" if "\r\n" in raw else "\n"
    block = page_block(spec, nl)
    if START in raw:
        raw = re.sub(re.escape(START) + ".*?" + re.escape(END), lambda m: block, raw, flags=re.S)
    else:
        i = raw.lower().rfind("</body>")
        raw = raw[:i] + block + nl + raw[i:]
    # Links to the lab and assignment in the notebook bar at the top of the page.
    if 'href="#python-lab"' not in raw.split(START)[0]:
        raw = re.sub(r'(<aside class="c604-nb"[^>]*>.*?)(</aside>)',
                     lambda m: m.group(1) + ' <a href="#python-lab">Python Lab &darr;</a>' + ('' if spec.get("lab_only") else ' <a href="#assignment">Assignment &darr;</a>') + m.group(2),
                     raw, count=1, flags=re.S)
    open(path, "wb").write(raw.encode("utf-8"))


def build(key):
    spec = load_spec(key)
    samples = load_samples(key)
    samples.append({"id": "scratch", "title": "Blank scratch pad: write your own code", "file": "scratch.py", "code": SCRATCH})
    if not spec.get("lab_only"):
        samples.append({"id": "assignment", "title": "%s assignment starter code" % spec["label"],
                        "file": "assignment%s_starter.py" % spec["code"].lower(), "code": starter_code(spec)})
    data = {"module": key, "samples": samples}
    os.makedirs(os.path.join(ROOT, "labs"), exist_ok=True)
    with open(os.path.join(ROOT, "labs", "%s.json" % key), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=1)
        f.write("\n")
    if not spec.get("lab_only"):
        with open(os.path.join(ROOT, "assignments", spec["nb_name"]), "w", encoding="utf-8") as f:
            json.dump(build_notebook(spec), f, ensure_ascii=False, indent=1)
            f.write("\n")
    update_page(spec)
    print("built", key, "->", spec["file"], "(%d samples)" % len(samples))


if __name__ == "__main__":
    keys = [a if a.startswith("m") else "m%02d" % int(a) for a in sys.argv[1:]] or sorted(
        f[:-3] for f in os.listdir(os.path.join(ROOT, "assignments", "src")) if re.match(r"m\d\d[ab]?\.py$", f))
    for k in keys:
        build(k)
