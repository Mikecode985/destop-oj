# -*- coding: utf-8 -*-
"""主题模块验收：皮肤/推衍/面板/氛围/分享码/记忆/无障碍，不改动题库与进度。"""
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"
JS = (WEB / "theme.js").read_text(encoding="utf-8")
CSS = (WEB / "theme.css").read_text(encoding="utf-8")
HTML = (WEB / "index.html").read_text(encoding="utf-8")

SKIN_IDS = ["lin", "jiaxiu", "shugu", "dong", "qingyan", "yangming", "jiubamen", "sanyu", "yinghua"]

checks = [
    ("theme.js 语法合法", subprocess.run(["node", "--check", str(WEB / "theme.js")], capture_output=True).returncode == 0),
    ("9 套贵阳皮肤齐全", all(("id: '%s'" % i) in JS or ('id: "%s"' % i) in JS for i in SKIN_IDS)),
    ("9 种氛围母题", JS.count("['") >= 9 and all(m in JS for m in ["mist", "moon", "data", "rain", "dust", "lightdust", "ember", "bubble", "petal"])),
    ("默认令牌=夜航原色（首屏不闪）", "'--studio-mint': '#8de2c1'" in JS and "'--th-header-top': '#0a1f18'" in JS and "'--g-green': '#0d7c64'" in JS),
    ("主色推衍色板函数", "function themeDerive" in JS and "thMix" in JS and "thRotate" in JS),
    ("自定义取色推衍", "function themeCustomSkin" in JS and "thColor" in JS),
    ("悬停试色不落盘", "function themePreview" in JS and "mouseover" in JS and "mouseleave" in JS and "themePreviewing" in JS),
    ("点击才记忆+localStorage", "function themeCommit" in JS and "oj.theme.v1" in JS and "themeSave" in JS),
    ("分享码生成与导入", "function themeShare" in JS and "function themeImport" in JS and "OJT1." in JS),
    ("对比度自检", "function themeContrast" in JS and "4.5" in JS and "th-contrast" in CSS),
    ("节令自动换肤", "themeSeasonalId" in JS and "data-th-seasonal" in JS),
    ("Alt+G / Alt+Shift+G 循环", "e.altKey" in JS and "themeCycle" in JS),
    ("面板三标签", "data-th-tab" in JS and "'skins'" in JS and "'ambient'" in JS and "'custom'" in JS),
    ("canvas 氛围 dpr 上限 2", "Math.min(2, devicePixelRatio" in JS),
    ("标签页隐藏暂停", "visibilitychange" in JS and "document.hidden" in JS),
    ("减少动态尊重", JS.count("prefers-reduced-motion") >= 2 and "prefers-reduced-motion" in CSS),
    ("切换过渡 startViewTransition", "startViewTransition" in JS),
    ("提示胶囊 1.6s", "1600" in JS and "themeToast" in CSS),
    ("覆写层接回硬编码表面", all(s in CSS for s in ["body > header", ".studio-nav-glider", ".arena-hero", ".arena-head-live", "::selection", "::-webkit-scrollbar-thumb", ":focus-visible"])),
    ("顶栏入口与脚本接线", 'id="themeBtn"' in HTML and "theme.css?v=" in HTML and "theme.js?v=" in HTML),
    ("控制台 API 对齐插件", "__ojTheme" in JS and all(k in JS for k in ["set:", "cycle:", "list:", "get:", "custom:", "share:", "importSkin:", "contrast:", "ambient:", "diag:"])),
    ("氛围画布不挡操作", "pointer-events: none" in CSS and "#themeAmbient" in CSS),
    ("硬编码色运行时令牌化", "function themeRetintCss" in JS and "themeInjectRetint" in JS
     and "themeRetint" in JS and ":root" in JS and "color-mix" in JS),
    ("默认令牌含琥珀/竞技场专色（默认零变化）", "'--th-amber-dim': '#d7bf8a'" in JS
     and "'--th-arena-pale': '#d9ecff'" in JS and "'--th-echo-soft': '#5ba4ff'" in JS),
]

ok = 0
for name, passed in checks:
    print("  [%s] %s" % ("通过" if passed else "失败", name))
    ok += 1 if passed else 0
print("主题模块：%d 套内置皮肤 + 自定义，检查 %d 项" % (len(SKIN_IDS), len(checks)))
print("结果：通过 %d，失败 %d" % (ok, len(checks) - ok))
sys.exit(0 if ok == len(checks) else 1)