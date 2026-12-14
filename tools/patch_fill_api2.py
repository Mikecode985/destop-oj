# -*- coding: utf-8 -*-
"""修正 /api/fill：看答案不计提交次数。"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'server.py')
s = io.open(P, encoding='utf-8').read()
start = s.index('        if parsed.path == "/api/fill":')
end = s.index('        if parsed.path == "/api/problems/generated":')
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
            if reveal and not ok:
                return self._json({"verdict": "WA", "revealed": True, "expected": expected, "attempts": 0})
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
            }
            if ok:
                result["expected"] = expected
            return self._json(result)

'''
s = s[:start] + new + s[end:]
io.open(P, 'w', encoding='utf-8').write(s)
print('fill api fixed')
