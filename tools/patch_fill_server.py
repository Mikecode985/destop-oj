# -*- coding: utf-8 -*-
"""server.py 补丁：填空题答案判定接口 + 摘要带 mode + 详情不泄露答案。"""
import io, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'server.py')
s = io.open(P, encoding='utf-8').read()

# 1) 摘要带 mode
old = '''        "tags": p.get("tags", []), "has_judge": bool(p.get("tests")),
        "ai_generated": bool(p.get("ai_generated")),'''
new = '''        "tags": p.get("tags", []), "has_judge": bool(p.get("tests")),
        "mode": p.get("mode", ""),
        "ai_generated": bool(p.get("ai_generated")),'''
assert old in s, 'summary anchor'
s = s.replace(old, new)

# 2) 详情不返回 answer
old = '''def problem_detail(p):
    detail = {k: v for k, v in p.items() if k != "tests"}'''
new = '''def problem_detail(p):
    detail = {k: v for k, v in p.items() if k not in ("tests", "answer")}'''
assert old in s, 'detail anchor'
s = s.replace(old, new)

# 3) 归一化工具
anchor = 'def problem_summary(p):'
helper = '''def fill_norm(text):
    """填空题答案归一化：全角转半角、去空白/千分位、统一小写。"""
    t = unicodedata.normalize("NFKC", str(text or "")).lower()
    t = t.replace(",", "").replace("，", "").replace("_", "")
    t = re.sub(r"\\s+", "", t)
    return t.strip(".。")


'''
assert anchor in s
s = s.replace(anchor, helper + anchor, 1)

# 4) /api/fill 接口
old = '''        if parsed.path == "/api/problems/generated":'''
new = '''        if parsed.path == "/api/fill":
            pid = body.get("id")
            raw = body.get("answer", "")
            reveal = bool(body.get("reveal"))
            p = STATE["by_id"].get(pid)
            if not p:
                return self._json({"error": "题目不存在"}, 404)
            if p.get("mode") != "fill":
                return self._json({"error": "本题不是结果填空题"}, 400)
            expected = p.get("answer") or ""
            ok = fill_norm(raw) != "" and fill_norm(raw) == fill_norm(expected)
            progress = load_progress()
            rec = progress.get(pid, {"attempts": 0})
            rec["attempts"] = rec.get("attempts", 0) + 1
            rec["last"] = "AC" if ok else "WA"
            if ok and rec.get("status") != "AC":
                rec["status"] = "AC"
                rec["ac_time"] = time.strftime("%Y-%m-%d %H:%M")
            elif rec.get("status") != "AC":
                rec["status"] = "WA"
            progress[pid] = rec
            save_progress(progress)
            result = {
                "verdict": "AC" if ok else "WA",
                "attempts": rec["attempts"],
                "status": rec.get("status", ""),
                "answer_len": len(fill_norm(expected)),
            }
            if ok or reveal:
                result["expected"] = expected
            return self._json(result)

        if parsed.path == "/api/problems/generated":'''
assert old in s, 'post anchor'
s = s.replace(old, new, 1)

if 'import unicodedata' not in s:
    s = s.replace('import json\n', 'import json\nimport unicodedata\n', 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('server patched')
