#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把「测评卷」模块挂进本地 OJ 前端（index.html + app.js）。

可重复执行：已经插入过的标记不会重复插入。
"""
import io
import os
import sys

WEB = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "web")
HTML = os.path.join(WEB, "index.html")
APP = os.path.join(WEB, "app.js")


def read(p):
    with io.open(p, encoding="utf-8") as f:
        return f.read()


def write(p, s):
    with io.open(p, "w", encoding="utf-8", newline="") as f:
        f.write(s)


def patch_html():
    s = read(HTML)
    changed = []

    if "exam.css" not in s:
        anchor = '<link rel="stylesheet" href="/static/theme.css?v=20261119th1">'
        if anchor not in s:
            sys.exit("找不到 theme.css 引入位置")
        s = s.replace(anchor, anchor + '\n<link rel="stylesheet" href="/static/exam.css?v=20261203e1">')
        changed.append("css")

    if 'data-view="exam"' not in s:
        anchor = '<button class="view-tab grammar-tab" data-view="grammar"><span class="view-spark">✎</span>语法</button>'
        if anchor not in s:
            sys.exit("找不到语法标签按钮")
        s = s.replace(anchor, anchor + '\n    <button class="view-tab exam-tab" data-view="exam"><span class="view-spark">◇</span>测评卷</button>')
        changed.append("nav")

    if 'id="examWorkspace"' not in s:
        anchor = '<main class="grammar-workspace hide" id="grammarWorkspace"></main>'
        if anchor not in s:
            sys.exit("找不到 grammarWorkspace")
        s = s.replace(anchor, anchor + '\n<main class="exam-workspace hide" id="examWorkspace"></main>')
        changed.append("main")

    if "exam.js" not in s:
        anchor = '<script src="/static/theme.js?v=20261119th4"></script>'
        if anchor not in s:
            sys.exit("找不到 theme.js 脚本位")
        s = s.replace(anchor, anchor + '\n<script src="/static/exam.js?v=20261203e1"></script>')
        changed.append("script")

    if changed:
        write(HTML, s)
    print("index.html:", ",".join(changed) if changed else "已是最新")


def patch_app():
    s = read(APP)
    changed = []

    old = "currentView = (view === 'book' || view === 'stats' || view === 'arena' || view === 'grammar' || view === 'map') ? view : 'oj';"
    new = "currentView = (view === 'book' || view === 'stats' || view === 'arena' || view === 'grammar' || view === 'map' || view === 'exam') ? view : 'oj';"
    if old in s:
        s = s.replace(old, new)
        changed.append("allow")

    old2 = "  document.body.classList.toggle('map-mode', currentView === 'map');"
    new2 = old2 + "\n  document.body.classList.toggle('exam-mode', currentView === 'exam');"
    if "exam-mode" not in s and old2 in s:
        s = s.replace(old2, new2)
        changed.append("mode-class")

    old3 = "  const grammarWorkspace = $('grammarWorkspace');\n  if (grammarWorkspace) grammarWorkspace.classList.toggle('hide', currentView !== 'grammar');"
    new3 = old3 + "\n  const examWorkspace = $('examWorkspace');\n  if (examWorkspace) examWorkspace.classList.toggle('hide', currentView !== 'exam');"
    if "examWorkspace" not in s and old3 in s:
        s = s.replace(old3, new3)
        changed.append("workspace")

    old4 = "  if (currentView === 'grammar' && typeof grammarRender === 'function') grammarRender();"
    new4 = old4 + "\n  if (currentView === 'exam' && typeof examRender === 'function') examRender();"
    if "examRender()" not in s and old4 in s:
        s = s.replace(old4, new4)
        changed.append("render-call")

    old5 = "    else if (b.dataset.view === 'grammar') setView('grammar');"
    new5 = old5 + "\n    else if (b.dataset.view === 'exam') setView('exam');"
    if "dataset.view === 'exam'" not in s and old5 in s:
        s = s.replace(old5, new5)
        changed.append("click")

    if changed:
        write(APP, s)
    print("app.js:", ",".join(changed) if changed else "已是最新")


if __name__ == "__main__":
    patch_html()
    patch_app()
