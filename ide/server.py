#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""黔灵 IDE 本地服务：文件管理 + g++ 编译运行 + AI 代理。

只监听 127.0.0.1，所有文件操作限制在工作区内。
"""
import base64
import json
import mimetypes
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
import uuid
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import unquote, urlparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WEB_DIR = os.path.join(BASE_DIR, "web")
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")
LOG_PATH = os.path.join(BASE_DIR, "ide.log")
BUILD_ROOT = os.path.join(BASE_DIR, ".build")
LOCK = threading.RLock()
DEFAULT_WORKSPACE = os.path.join(BASE_DIR, "workspace")
PORT = int(os.environ.get("IDE_PORT", "8878"))

TEXT_EXT = {".cpp", ".cc", ".cxx", ".c", ".h", ".hpp", ".hh", ".txt", ".md",
            ".json", ".py", ".js", ".ts", ".css", ".html", ".ini", ".log", ".in", ".out"}
GPP_CANDIDATES = [
    r"C:\Program Files (x86)\Embarcadero\Dev-Cpp\TDM-GCC-64\bin\g++.exe",
    r"C:\Program Files\Embarcadero\Dev-Cpp\TDM-GCC-64\bin\g++.exe",
    r"C:\TDM-GCC-64\bin\g++.exe",
    r"C:\mingw64\bin\g++.exe",
    r"C:\Program Files\mingw-w64\mingw64\bin\g++.exe",
    r"C:\Program Files (x86)\mingw-w64\mingw64\bin\g++.exe",
]

DEFAULT_CONFIG = {
    "workspace": DEFAULT_WORKSPACE,
    "theme": "lin",
    "font_size": 13,
    "tab_size": 4,
    "word_wrap": False,
    "compiler": "",
    "std": "c++17",
    "opt": "O2",
    "extra_flags": "",
    "timeout": 5.0,
    "ai": {"base_url": "https://api.openai.com/v1", "model": "gpt-4o-mini", "api_key": ""},
    "recent": [],
}


def log(msg):
    try:
        with open(LOG_PATH, "a", encoding="utf-8") as f:
            f.write("[%s] %s\n" % (time.strftime("%Y-%m-%d %H:%M:%S"), msg))
    except Exception:
        pass


def load_config():
    cfg = json.loads(json.dumps(DEFAULT_CONFIG))
    try:
        with open(CONFIG_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if isinstance(data, dict):
            cfg.update(data)
            if isinstance(data.get("ai"), dict):
                cfg["ai"] = dict(DEFAULT_CONFIG["ai"], **data["ai"])
    except Exception:
        pass
    ws = cfg.get("workspace") or DEFAULT_WORKSPACE
    if not os.path.isdir(ws):
        try:
            os.makedirs(ws, exist_ok=True)
        except Exception:
            ws = DEFAULT_WORKSPACE
            os.makedirs(ws, exist_ok=True)
    cfg["workspace"] = ws
    return cfg


def save_config(cfg):
    tmp = CONFIG_PATH + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(cfg, f, ensure_ascii=False, indent=2)
    os.replace(tmp, CONFIG_PATH)


def find_gpp(cfg=None):
    cfg = cfg or load_config()
    manual = (cfg.get("compiler") or "").strip()
    if manual and os.path.isfile(manual):
        return manual
    for c in GPP_CANDIDATES:
        if os.path.isfile(c):
            return c
    which = shutil.which("g++.exe") or shutil.which("g++")
    return which or ""


def gpp_version(path):
    if not path:
        return ""
    try:
        r = subprocess.run([path, "--version"], capture_output=True, text=True,
                           encoding="utf-8", errors="replace", timeout=10,
                           creationflags=subprocess.CREATE_NO_WINDOW)
        return (r.stdout or "").splitlines()[0].strip()
    except Exception as e:
        return "读取失败：%s" % e


def ensure_workspace(cfg):
    return os.path.realpath(cfg["workspace"])


def safe_path(cfg, rel, must_exist=False, allow_root=False, allow_abs=False):
    """解析路径。默认只允许工作区内的相对路径；allow_abs=True 时也接受本机绝对路径。"""
    root = ensure_workspace(cfg)
    raw = (rel or "").strip()
    if allow_abs and os.path.isabs(raw):
        target = os.path.realpath(raw)
        if must_exist and not os.path.exists(target):
            raise ValueError("文件或目录不存在")
        return target
    rel = raw.replace("\\", "/").strip().lstrip("/")
    if not rel and not allow_root:
        raise ValueError("路径为空")
    target = os.path.realpath(os.path.join(root, rel))
    if target != root:
        if not target.startswith(root + os.sep):
            raise ValueError("路径越出工作区")
    if must_exist and not os.path.exists(target):
        raise ValueError("文件或目录不存在")
    return target


def is_outside(cfg, full):
    """判断绝对路径是否在工作区之外。"""
    root = ensure_workspace(cfg)
    real = os.path.realpath(full)
    return not (real == root or real.startswith(root + os.sep))


def walk_tree(root, base=None, depth=0, out=None):
    base = base or root
    out = out if out is not None else []
    if depth > 4 or len(out) > 500:
        return out
    try:
        entries = sorted(os.scandir(root), key=lambda e: (not e.is_dir(), e.name.lower()))
    except Exception:
        return out
    for e in entries:
        if e.name.startswith("."):
            continue
        rel = os.path.relpath(e.path, base).replace("\\", "/")
        node = {"name": e.name, "path": rel, "dir": e.is_dir()}
        if e.is_dir():
            node["children"] = walk_tree(e.path, base, depth + 1, [])
        else:
            try:
                st = e.stat()
                node["size"] = st.st_size
                node["mtime"] = int(st.st_mtime)
            except Exception:
                node["size"] = 0
        out.append(node)
    return out


def read_text(path):
    ext = os.path.splitext(path)[1].lower()
    if ext not in TEXT_EXT:
        raise ValueError("只支持文本文件")
    if os.path.getsize(path) > 3 * 1024 * 1024:
        raise ValueError("文件超过 3MB")
    for enc in ("utf-8-sig", "utf-8", "gb18030"):
        try:
            with open(path, "r", encoding=enc) as f:
                return f.read()
        except UnicodeDecodeError:
            continue
    with open(path, "rb") as f:
        return f.read().decode("utf-8", "replace")


def kill_tree(pid):
    try:
        subprocess.run(["taskkill", "/F", "/T", "/PID", str(pid)],
                       capture_output=True, creationflags=subprocess.CREATE_NO_WINDOW)
    except Exception:
        pass


def run_process(cmd, cwd, stdin_text="", timeout=5.0, env=None):
    t0 = time.time()
    proc = subprocess.Popen(cmd, cwd=cwd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                            stderr=subprocess.PIPE, text=True, encoding="utf-8",
                            errors="replace", env=env,
                            creationflags=subprocess.CREATE_NO_WINDOW)
    timeout_hit = False
    try:
        out, err = proc.communicate(stdin_text, timeout=timeout)
    except subprocess.TimeoutExpired:
        timeout_hit = True
        kill_tree(proc.pid)
        try:
            out, err = proc.communicate(timeout=2)
        except Exception:
            out, err = "", ""
    ms = int((time.time() - t0) * 1000)
    return {
        "ok": (proc.returncode == 0) and not timeout_hit,
        "code": proc.returncode,
        "stdout": out or "",
        "stderr": err or "",
        "ms": ms,
        "timeout": timeout_hit,
    }


def compile_and_run(cfg, code, stdin_text="", filename="main.cpp", run=True, keep=False):
    ext = os.path.splitext(filename)[1].lower()
    job = uuid.uuid4().hex[:10]
    work = os.path.join(BUILD_ROOT, job)
    os.makedirs(work, exist_ok=True)
    src = os.path.join(work, os.path.basename(filename) if filename else "main.cpp")
    with open(src, "w", encoding="utf-8", newline="\n") as f:
        f.write(code)

    if ext == ".py":
        result = {
            "lang": "python", "compile": {"ok": True, "stderr": "", "cmd": "python", "ms": 0},
            "run": None, "src": src,
        }
        if run:
            pyexe = sys.executable
            env = dict(os.environ, PYTHONIOENCODING="utf-8")
            result["run"] = run_process([pyexe, "-X", "utf8", src], work, stdin_text,
                                        float(cfg.get("timeout") or 5.0), env)
        return result

    gpp = find_gpp(cfg)
    if not gpp:
        return {"lang": "cpp", "compile": {"ok": False, "stderr": "未找到 g++。请打开「编译器设置」指定 g++.exe 路径。", "cmd": "", "ms": 0},
                "run": None, "src": src}
    exe = os.path.join(work, "main.exe")
    std = cfg.get("std") or "c++17"
    opt = cfg.get("opt") or "O2"
    extra = (cfg.get("extra_flags") or "").split()
    # 用相对路径调用 g++：错误信息里就不会出现带中文的绝对路径
    src_rel = os.path.basename(src)
    cmd = [gpp, "-std=" + std, "-" + opt, "-Wall", "-Wextra"] + extra + [src_rel, "-o", "main.exe"]
    with LOCK:
        c = run_process(cmd, work, "", 60.0)
    c["cmd"] = " ".join([os.path.basename(gpp), "-std=" + std, "-" + opt] + extra)
    result = {"lang": "cpp", "compile": c, "run": None, "src": src, "exe": exe}
    if c["ok"] and run:
        result["run"] = run_process([exe], work, stdin_text, float(cfg.get("timeout") or 5.0))
    if not keep:
        shutil.rmtree(work, ignore_errors=True)
    return result


DIALOG_EXE = r'''Add-Type -AssemblyName System.Windows.Forms
$d = New-Object System.Windows.Forms.OpenFileDialog
$d.Title = "Select compiler executable"
$d.Filter = "Executable (*.exe)|*.exe|All files (*.*)|*.*"
$d.CheckFileExists = $true
$d.TopMost = $true
if ($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) { Write-Output $d.FileName }
'''

DIALOG_DIR = r'''Add-Type -AssemblyName System.Windows.Forms
$d = New-Object System.Windows.Forms.FolderBrowserDialog
$d.Description = "Select workspace folder"
$d.ShowNewFolderButton = $true
if ($d.ShowDialog() -eq [System.Windows.Forms.DialogResult]::OK) { Write-Output $d.SelectedPath }
'''


def pick_dialog(kind, current=""):
    """用 PowerShell + WinForms 弹系统选择框，返回用户选中的路径。"""
    script = DIALOG_EXE if kind == "file" else DIALOG_DIR
    if current:
        script = script.replace('$d.TopMost = $true', '$d.InitialDirectory = %r\n$d.TopMost = $true' % current) \
            if kind == "file" else script.replace('$d.ShowNewFolderButton = $true',
                                                  '$d.SelectedPath = %r\n$d.ShowNewFolderButton = $true' % current)
    tmp = os.path.join(BUILD_ROOT, "dialog_%s.ps1" % uuid.uuid4().hex[:8])
    os.makedirs(BUILD_ROOT, exist_ok=True)
    with open(tmp, "w", encoding="utf-8-sig") as f:
        f.write(script)
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-STA", "-ExecutionPolicy", "Bypass",
                            "-WindowStyle", "Hidden", "-File", tmp],
                           capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=180, creationflags=subprocess.CREATE_NO_WINDOW)
        lines = [x.strip() for x in (r.stdout or "").splitlines() if x.strip()]
        return lines[-1] if lines else ""
    finally:
        try:
            os.remove(tmp)
        except Exception:
            pass


def ai_chat(body):
    key = str(body.get("api_key") or "").strip()
    base = str(body.get("base_url") or "").strip().rstrip("/")
    model = str(body.get("model") or "").strip()
    msgs = body.get("messages") or []
    if not key:
        return 400, {"error": "还没有填 API Key。打开「设置 → AI 助教」填入后即可使用。"}
    if not model:
        return 400, {"error": "缺少模型名"}
    if not base.startswith(("http://", "https://")):
        return 400, {"error": "Base URL 需要以 http(s):// 开头"}
    if not isinstance(msgs, list) or not msgs:
        return 400, {"error": "消息为空"}
    url = base if base.endswith("/chat/completions") else base + "/chat/completions"
    payload = {
        "model": model,
        "messages": msgs[-12:],
        "temperature": body.get("temperature", 0.3),
        "stream": False,
    }
    data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(url, data=data, method="POST", headers={
        "Content-Type": "application/json; charset=utf-8",
        "Authorization": "Bearer " + key,
    })
    try:
        with urllib.request.urlopen(req, timeout=90) as resp:
            obj = json.loads(resp.read().decode("utf-8", "replace"))
        content = ""
        choices = obj.get("choices") or []
        if choices:
            content = (choices[0].get("message") or {}).get("content") or ""
        if not content:
            return 502, {"error": "模型返回为空", "raw": str(obj)[:2000]}
        return 200, {"ok": True, "content": content, "model": obj.get("model") or model,
                     "usage": obj.get("usage") or {}}
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")[:1500]
        return e.code, {"error": "接口返回 %s：%s" % (e.code, detail)}
    except urllib.error.URLError as e:
        return 502, {"error": "连接失败：%s" % e.reason}
    except Exception as e:
        return 500, {"error": "请求异常：%s" % e}


class Handler(BaseHTTPRequestHandler):
    server_version = "QianlingIDE/1.0"

    def log_message(self, fmt, *args):
        log("%s - %s" % (self.address_string(), fmt % args))

    def _json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _file(self, path, ctype="application/octet-stream"):
        with open(path, "rb") as f:
            data = f.read()
        self.send_response(200)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        path = urlparse(self.path).path
        cfg = load_config()
        if path == "/api/settings":
            cfg["compiler_detected"] = find_gpp(cfg)
            cfg["compiler_version"] = gpp_version(cfg["compiler_detected"])
            return self._json(cfg)
        if path == "/api/files":
            ws = ensure_workspace(cfg)
            return self._json({"workspace": ws, "tree": walk_tree(ws, ws), "recent": cfg.get("recent", [])})
        if path.startswith("/api/file/read"):
            qs = urlparse(self.path).query
            from urllib.parse import parse_qs
            rel = (parse_qs(qs).get("path") or [""])[0]
            try:
                full = safe_path(cfg, rel, must_exist=True, allow_abs=True)
                if os.path.isdir(full):
                    return self._json({"error": "是目录"}, 400)
                st = os.stat(full)
                return self._json({"path": rel.replace("\\", "/"), "content": read_text(full),
                                   "size": st.st_size, "mtime": int(st.st_mtime),
                                   "external": is_outside(cfg, full)})
            except Exception as e:
                return self._json({"error": str(e)}, 400)
        if path.startswith("/api/compiler/detect"):
            found = find_gpp(cfg)
            return self._json({"found": found, "version": gpp_version(found),
                               "candidates": GPP_CANDIDATES})
        if path.startswith("/static/"):
            name = unquote(path[len("/static/"):])
            full = os.path.realpath(os.path.join(WEB_DIR, name))
            if full.startswith(os.path.realpath(WEB_DIR) + os.sep) and os.path.isfile(full):
                ctype = mimetypes.guess_type(full)[0] or "application/octet-stream"
                if full.endswith((".js", ".css", ".html", ".json")):
                    ctype += "; charset=utf-8"
                return self._file(full, ctype)
        if path == "/" or path == "":
            return self._file(os.path.join(WEB_DIR, "index.html"), "text/html; charset=utf-8")
        return self._json({"error": "not found"}, 404)

    def do_POST(self):
        path = urlparse(self.path).path
        length = int(self.headers.get("Content-Length", 0))
        if length > 6_000_000:
            return self._json({"error": "请求体过大"}, 413)
        try:
            body = json.loads(self.rfile.read(length).decode("utf-8")) if length else {}
        except Exception:
            return self._json({"error": "JSON 解析失败"}, 400)
        cfg = load_config()

        if path == "/api/settings":
            patch = body.get("patch") or body
            for k in ("theme", "font_size", "tab_size", "word_wrap", "compiler",
                      "std", "opt", "extra_flags", "timeout", "workspace"):
                if k in patch:
                    cfg[k] = patch[k]
            if isinstance(patch.get("ai"), dict):
                cfg["ai"] = dict(cfg.get("ai") or {}, **patch["ai"])
            ws = cfg.get("workspace") or DEFAULT_WORKSPACE
            if not os.path.isdir(ws):
                try:
                    os.makedirs(ws, exist_ok=True)
                except Exception as e:
                    return self._json({"error": "工作区无法创建：%s" % e}, 400)
            try:
                save_config(cfg)
            except Exception as e:
                return self._json({"error": "保存失败：%s" % e}, 500)
            return self._json({"ok": True, "settings": cfg})

        if path == "/api/file/read":
            rel = body.get("path") or ""
            try:
                full = safe_path(cfg, rel, must_exist=True, allow_abs=True)
                if os.path.isdir(full):
                    return self._json({"error": "是目录"}, 400)
                st = os.stat(full)
                return self._json({"path": rel.replace("\\", "/"), "content": read_text(full),
                                   "size": st.st_size, "mtime": int(st.st_mtime),
                                   "external": is_outside(cfg, full)})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/compiler/detect":
            found = find_gpp(cfg)
            return self._json({"found": found, "version": gpp_version(found),
                               "candidates": GPP_CANDIDATES})

        if path == "/api/file/write":
            try:
                rel = body.get("path") or ""
                norm = rel.replace("\\", "/")
                full = safe_path(cfg, rel, allow_abs=True)
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "w", encoding="utf-8", newline="\n") as f:
                    f.write(body.get("content") or "")
                recent = [r for r in cfg.get("recent", []) if r != norm]
                cfg["recent"] = ([norm] + recent)[:12]
                save_config(cfg)
                return self._json({"ok": True, "path": norm, "external": is_outside(cfg, full)})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/file/create":
            rel = body.get("path") or ""
            try:
                full = safe_path(cfg, rel, allow_abs=True)
                if os.path.exists(full):
                    return self._json({"error": "已存在同名文件"}, 409)
                os.makedirs(os.path.dirname(full), exist_ok=True)
                with open(full, "w", encoding="utf-8", newline="\n") as f:
                    f.write(body.get("content") or "")
                return self._json({"ok": True, "path": rel})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/file/rename":
            try:
                src = safe_path(cfg, body.get("path") or "", must_exist=True)
                dst_rel = body.get("new_path") or ""
                dst = safe_path(cfg, dst_rel)
                if os.path.exists(dst):
                    return self._json({"error": "目标已存在"}, 409)
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                os.rename(src, dst)
                return self._json({"ok": True, "path": dst_rel})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/file/delete":
            try:
                full = safe_path(cfg, body.get("path") or "", must_exist=True)
                if os.path.isdir(full):
                    shutil.rmtree(full)
                else:
                    os.remove(full)
                return self._json({"ok": True})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/file/mkdir":
            try:
                full = safe_path(cfg, body.get("path") or "", allow_abs=True)
                os.makedirs(full, exist_ok=True)
                return self._json({"ok": True})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/file/upload":
            try:
                name = os.path.basename(body.get("name") or "file")
                raw = base64.b64decode(body.get("data") or "")
                if len(raw) > 3 * 1024 * 1024:
                    return self._json({"error": "文件超过 3 MB"}, 413)
                full = safe_path(cfg, name)
                if os.path.exists(full):
                    stem, ext = os.path.splitext(name)
                    full = safe_path(cfg, "%s-%s%s" % (stem, time.strftime("%H%M%S"), ext))
                with open(full, "wb") as f:
                    f.write(raw)
                rel = os.path.relpath(full, ensure_workspace(cfg)).replace("\\", "/")
                return self._json({"ok": True, "path": rel, "size": len(raw)})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/file/import":
            src = (body.get("src") or "").strip()
            try:
                if not os.path.isfile(src):
                    return self._json({"error": "源文件不存在"}, 400)
                name = os.path.basename(src)
                full = safe_path(cfg, name)
                if os.path.exists(full):
                    stem, ext = os.path.splitext(name)
                    full = safe_path(cfg, "%s-%s%s" % (stem, time.strftime("%H%M%S"), ext))
                shutil.copy2(src, full)
                return self._json({"ok": True, "path": os.path.relpath(full, ensure_workspace(cfg)).replace("\\", "/")})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/reveal":
            try:
                full = safe_path(cfg, body.get("path") or "", allow_root=True, allow_abs=True)
                if os.path.isdir(full):
                    os.startfile(full)
                else:
                    subprocess.Popen(["explorer", "/select,", full])
                return self._json({"ok": True})
            except Exception as e:
                return self._json({"error": str(e)}, 400)

        if path == "/api/compiler/test":
            gpp = (body.get("path") or "").strip() or find_gpp(cfg)
            if not os.path.isfile(gpp):
                return self._json({"ok": False, "error": "路径不存在"}, 400)
            code = '#include <cstdio>\nint main(){printf("IDE-OK\\n");return 0;}\n'
            res = compile_and_run(dict(cfg, compiler=gpp), code, "", "probe.cpp")
            ver = gpp_version(gpp)
            ok = bool(res["compile"]["ok"] and res.get("run") and res["run"]["stdout"].strip() == "IDE-OK")
            return self._json({"ok": ok, "version": ver, "detail": res["compile"].get("stderr", ""),
                               "stdout": (res.get("run") or {}).get("stdout", "")})

        if path == "/api/compiler/version":
            gpp = (body.get("path") or "").strip() or find_gpp(cfg)
            return self._json({"path": gpp, "version": gpp_version(gpp)})

        if path in ("/api/dialog/file", "/api/dialog/folder"):
            kind = "file" if path.endswith("file") else "folder"
            cur = cfg.get("compiler") if kind == "file" else cfg.get("workspace")
            cur = os.path.dirname(cur) if (kind == "file" and cur) else (cur or "")
            try:
                chosen = pick_dialog(kind, cur)
            except Exception as e:
                return self._json({"error": "打开选择框失败：%s" % e}, 500)
            return self._json({"path": chosen})

        if path in ("/api/build", "/api/run"):
            code = body.get("code") or ""
            name = body.get("filename") or "main.cpp"
            if not code.strip() and body.get("path"):
                try:
                    full = safe_path(cfg, body["path"], must_exist=True)
                    code = read_text(full)
                    name = os.path.basename(full)
                except Exception as e:
                    return self._json({"error": str(e)}, 400)
            if not code.strip():
                return self._json({"error": "代码为空"}, 400)
            with LOCK:
                result = compile_and_run(cfg, code, body.get("stdin") or "", name,
                                         run=(path == "/api/run"), keep=False)
            return self._json(result)

        if path == "/api/ai":
            code, obj = ai_chat(body)
            return self._json(obj, code)

        return self._json({"error": "not found"}, 404)


def main():
    os.makedirs(BUILD_ROOT, exist_ok=True)
    cfg = load_config()
    os.makedirs(cfg["workspace"], exist_ok=True)
    # 首次运行时放两个示例文件
    demo = os.path.join(cfg["workspace"], "hello.cpp")
    if not os.path.exists(demo):
        with open(demo, "w", encoding="utf-8", newline="\n") as f:
            f.write('#include <cstdio>\n#include <vector>\n\nint main() {\n    int n;\n'
                    '    if (scanf("%d", &n) != 1) return 0;\n'
                    '    std::vector<int> a(n);\n    for (int i = 0; i < n; i++) scanf("%d", &a[i]);\n'
                    '    int sum = 0;\n    for (int x : a) sum += x;\n'
                    '    printf("%d\\n", sum);\n    return 0;\n}\n')
    srv = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    print("黔灵 IDE 已启动：http://127.0.0.1:%d/" % PORT)
    log("server start on %d, workspace=%s" % (PORT, cfg["workspace"]))
    try:
        srv.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
