"""Write the course menu and knowledge-check questions into every page's HTML.

js/course-nav.js builds the interactive top bar, menu, progress and quizzes when the page loads.
This script writes a plain-HTML copy of the menu (and, on module pages, the questions with
"Show answer" boxes) between markers in each page, so they show even before or without JavaScript.
The script removes these copies (class "c604-static") and puts the interactive versions in their place.

Run after changing the MODULES list in js/course-nav.js or the questions in js/quiz-bank.js:
    python tools/build_nav.py
Needs Node.js (to read js/quiz-bank.js).
"""
import html
import json
import os
import re
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAV_START, NAV_END = "<!-- c604-nav:start -->", "<!-- c604-nav:end -->"
KC_START, KC_END = "<!-- c604-kc:start -->", "<!-- c604-kc:end -->"


def esc(s):
    return html.escape(s, quote=True)


def read_modules():
    src = open(os.path.join(ROOT, "js", "course-nav.js"), encoding="utf-8").read()
    mods = []
    for m in re.finditer(r'\{ id: "(m\d+)", file: "([^"]+)", label: "([^"]+)", title: "([^"]+)"([^}]*)\}', src):
        mods.append({"id": m.group(1), "file": m.group(2), "label": m.group(3), "title": m.group(4), "noQuiz": "noQuiz: true" in m.group(5)})
    secs = re.search(r"var SECTIONS = \[(.*?)\];", src, re.S).group(1)
    sections = re.findall(r'"([^"]+)"', secs)
    assert len(mods) == 15 and len(sections) == 8, (len(mods), len(sections))
    return mods, sections


def read_quiz():
    js = "global.window={};require(%s);process.stdout.write(JSON.stringify(window.C604_QUIZ));" % json.dumps(os.path.join(ROOT, "js", "quiz-bank.js"))
    return json.loads(subprocess.check_output(["node", "-e", js]).decode("utf-8"))


def nav_block(page, mods, sections, nl):
    sec_files = ["Module3_section%d.html" % (i + 1) for i in range(len(sections))]
    if page == "index.html":
        where = "<b>Course home</b>"
    elif page in sec_files:
        n = sec_files.index(page) + 1
        where = "<b>Module 2 · Section %d</b><i>: %s</i>" % (n, esc(sections[n - 1]))
    else:
        m = next(m for m in mods if m["file"] == page)
        where = "<b>%s</b><i>: %s</i>" % (esc(m["label"]), esc(m["title"]))

    def cur(f):
        return ' aria-current="page"' if f == page else ""

    items = ['<li><a href="index.html"%s>Course home</a></li>' % cur("index.html")]
    for m in mods:
        li = '<li><a href="%s"%s><b>%s</b> %s</a>' % (m["file"], cur(m["file"]), esc(m["label"]), esc(m["title"]))
        if m["id"] == "m02":
            li += '<ul>' + "".join('<li><a href="%s"%s>%d. %s</a></li>' % (f, cur(f), i + 1, esc(t)) for i, (f, t) in enumerate(zip(sec_files, sections))) + "</ul>"
        items.append(li + "</li>")
    lines = [
        NAV_START,
        '<div class="c604-top c604-static" aria-label="Course navigation">',
        '<details class="c604-smenu"><summary class="c604-menubtn"><span class="c604-burger" aria-hidden="true"></span><span>Menu</span></summary>',
        '<nav aria-label="All course pages"><ul>' + "".join(items) + "</ul></nav></details>",
        '<a class="c604-brand" href="index.html">IAF 604</a><span class="c604-where">%s</span>' % where,
        "</div>",
        '<div class="c604-spacer c604-static" aria-hidden="true"></div>',
        NAV_END,
    ]
    return nl.join(lines)


def kc_block(m, qs, nl):
    own = m["id"] in ("m08", "m09", "m10", "m13", "m14")
    out = [
        KC_START,
        '<div class="c604-quiz c604-static" id="knowledge-check" role="region" aria-labelledby="c604-kc-title">',
        '<details class="c604-kcwrap"><summary class="c604-kcsum"><h2 id="c604-kc-title">Check your knowledge: %s</h2><span class="c604-kcscore">%d questions</span><span class="c604-kchint" aria-hidden="true"></span></summary><div class="c604-kcbody">' % (esc(m["label"]), len(qs)),
        "<p>%d questions on %s. Work out your answer, then open Show answer to check it.%s</p>" % (len(qs), esc(m["title"]), " These add to the quiz earlier on this page." if own else ""),
        '<ol class="c604-qlist">',
    ]
    for i, q in enumerate(qs):
        body = '<p class="c604-qtext">Q%d. %s</p>' % (i + 1, esc(q["q"]))
        if "o" in q:
            body += '<ol class="c604-sopts">' + "".join("<li>%s) %s</li>" % (chr(65 + j), esc(o)) for j, o in enumerate(q["o"])) + "</ol>"
            ans = "%s) %s" % (chr(65 + q["a"]), q["o"][q["a"]])
        else:
            n = q["n"]
            ans = ("%g" % n) if isinstance(n, (int, float)) else str(n)
        body += "<details><summary>Show answer</summary><p><b>Answer: %s.</b> %s</p></details>" % (esc(ans), esc(q["e"]))
        out.append('<li class="c604-q">%s</li>' % body)
    out += ["</ol>", "</div></details>", "</div>", KC_END]
    return nl.join(out)


def put(raw, start, end, block, where_re, nl):
    if start in raw:
        return re.sub(re.escape(start) + ".*?" + re.escape(end), lambda _: block, raw, count=1, flags=re.S)
    m = re.search(where_re, raw, flags=re.S | re.I)
    assert m, where_re
    return raw[: m.end()] + nl + block + nl + raw[m.end():]


def main():
    mods, sections = read_modules()
    quiz = read_quiz()
    pages = ["index.html"] + [m["file"] for m in mods] + ["Module3_section%d.html" % (i + 1) for i in range(len(sections))]
    for page in pages:
        path = os.path.join(ROOT, page)
        raw = open(path, "rb").read().decode("utf-8")
        nl = "\r\n" if "\r\n" in raw else "\n"
        raw = put(raw, NAV_START, NAV_END, nav_block(page, mods, sections, nl), r"<body[^>]*>", nl)
        m = next((m for m in mods if m["file"] == page), None)
        if m and not m["noQuiz"] and quiz.get(m["id"]):
            block = kc_block(m, quiz[m["id"]], nl)
            if KC_START in raw:
                raw = put(raw, KC_START, KC_END, block, "", nl)
            else:
                i = raw.index("<!-- c604-lab:start -->")
                raw = raw[:i] + block + nl + raw[i:]
        open(path, "wb").write(raw.encode("utf-8"))
        print("updated", page)


if __name__ == "__main__":
    main()
