# -*- coding: utf-8 -*-
"""server.py：结果填空题防泄露与判分路径收口。

修复的逻辑问题：
1. /api/submit 对填空题照常判题：tests[0].out 就是答案，返回体里带 expected → 直接泄露答案，
   还会把填空题进度写成代码提交的 AC/WA，绕过填空计数。
2. /api/selfrun 对填空题无意义（编辑器已隐藏），且共用判题路径。
3. /api/solution/<pid> 对填空题返回「只输出答案」的参考程序 → 等于给答案。
4. problem_detail 对填空题仍下发 code_files（书中验算程序）与 solution_name。
"""
import io, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, 'server.py')
s = io.open(P, encoding='utf-8').read()

# 1) detail：填空题不下发验算程序与参考解文件名
old = '''def problem_detail(p):
    detail = {k: v for k, v in p.items() if k not in ("tests", "answer")}
    detail["test_count"] = len(p.get("tests") or [])
    detail["has_solution"] = os.path.isfile(os.path.join(SOL_DIR, p["id"] + ".cpp"))
    return detail'''
new = '''def problem_detail(p):
    detail = {k: v for k, v in p.items() if k not in ("tests", "answer")}
    detail["test_count"] = len(p.get("tests") or [])
    detail["has_solution"] = os.path.isfile(os.path.join(SOL_DIR, p["id"] + ".cpp"))
    if p.get("mode") == "fill":
        # 结果填空：验算程序与参考解文件名都会直接给出答案，不下发
        detail.pop("code_files", None)
        detail.pop("solution_name", None)
        detail["has_solution"] = False
        detail["test_count"] = 0
    return detail'''
assert old in s, 'detail'
s = s.replace(old, new, 1)

# 2) /api/solution：填空题拒绝
old = '''            fn = os.path.join(SOL_DIR, pid + ".cpp")
            if not os.path.isfile(fn):
                return self._json({"error": "本题暂无参考答案"}, 404)'''
new = '''            if p.get("mode") == "fill":
                return self._json({"error": "结果填空题不提供参考程序，请直接提交答案"}, 403)
            fn = os.path.join(SOL_DIR, pid + ".cpp")
            if not os.path.isfile(fn):
                return self._json({"error": "本题暂无参考答案"}, 404)'''
assert old in s, 'solution'
s = s.replace(old, new, 1)

# 3) /api/submit：填空题拒绝
old = '''            if not code.strip():
                return self._json({"error": "代码为空"}, 400)
            with LOCK:
                result = judge(p, code)'''
new = '''            if p.get("mode") == "fill":
                return self._json({"error": "本题是结果填空题，请直接提交答案，不要提交代码"}, 400)
            if not code.strip():
                return self._json({"error": "代码为空"}, 400)
            with LOCK:
                result = judge(p, code)'''
assert old in s, 'submit'
s = s.replace(old, new, 1)

# 4) /api/selfrun：填空题拒绝
old = '''            p = STATE["by_id"].get(pid) or {"time_limit": 1.0}
            if not code.strip():
                return self._json({"error": "代码为空"}, 400)'''
new = '''            p = STATE["by_id"].get(pid) or {"time_limit": 1.0}
            if p.get("mode") == "fill":
                return self._json({"error": "本题是结果填空题，不需要运行代码"}, 400)
            if not code.strip():
                return self._json({"error": "代码为空"}, 400)'''
assert old in s, 'selfrun'
s = s.replace(old, new, 1)

io.open(P, 'w', encoding='utf-8').write(s)
print('server guarded')
