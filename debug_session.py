# -*- coding: utf-8 -*-
"""本地 OJ 代码调试器：用 gdb/MI2 驱动断点、单步、变量、调用栈、监视。

仅在本机运行，单会话。编译使用 -g -O0，输入来自控制台 stdin 文本。
"""
import os
import re
import shutil
import subprocess
import tempfile
import threading
import time


def _srv():
    # 延迟导入，避免与 server.py 循环引用
    import server
    return server


# ---------------------------------------------------------------- MI 解析
class _P:
    def __init__(self, s):
        self.s = s
        self.i = 0

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t":
            self.i += 1

    def string(self):
        self.i += 1
        out = []
        while self.i < len(self.s):
            c = self.s[self.i]
            if c == "\\":
                self.i += 1
                if self.i >= len(self.s):
                    break
                e = self.s[self.i]
                out.append({"n": "\n", "t": "\t", "r": "\r", '"': '"', "\\": "\\"}.get(e, e))
                self.i += 1
            elif c == '"':
                self.i += 1
                return "".join(out)
            else:
                out.append(c)
                self.i += 1
        return "".join(out)

    def value(self):
        self.ws()
        if self.i >= len(self.s):
            return None
        c = self.s[self.i]
        if c == '"':
            return self.string()
        if c == "{":
            return self.container("}")
        if c == "[":
            return self.container("]")
        j = self.i
        while j < len(self.s) and self.s[j] not in ",}]":
            j += 1
        v = self.s[self.i:j].strip()
        self.i = j
        return v

    def container(self, close):
        self.i += 1
        self.ws()
        if self.i < len(self.s) and self.s[self.i] == close:
            self.i += 1
            return {} if close == "}" else []
        d = {}
        lst = []
        is_dict = None
        while self.i < len(self.s):
            self.ws()
            if self.i >= len(self.s):
                break
            if self.s[self.i] == close:
                self.i += 1
                break
            m = re.match(r"([A-Za-z_][A-Za-z0-9_-]*)=", self.s[self.i:])
            if m:
                key = m.group(1)
                self.i += m.end()
                val = self.value()
                if close == "}":
                    if is_dict is None:
                        is_dict = True
                    d[key] = val
                else:
                    # MI2 的列表元素可能是 frame={...} 这种键值包装
                    lst.append({key: val})
            else:
                val = self.value()
                if is_dict is None:
                    is_dict = False
                lst.append(val)
            self.ws()
            if self.i < len(self.s) and self.s[self.i] == ",":
                self.i += 1
            elif self.i < len(self.s) and self.s[self.i] == close:
                self.i += 1
                break
            else:
                break
        if close == "}":
            return d if is_dict else lst
        return lst


def _payload(text):
    p = _P(text or "")
    out = {}
    while p.i < len(p.s):
        p.ws()
        m = re.match(r"([A-Za-z_][A-Za-z0-9_-]*)=", p.s[p.i:])
        if not m:
            break
        key = m.group(1)
        p.i += m.end()
        out[key] = p.value()
        p.ws()
        if p.i < len(p.s) and p.s[p.i] == ",":
            p.i += 1
        else:
            break
    return out


def parse_record(line):
    line = line.rstrip("\r\n")
    if not line:
        return None
    m = re.match(r"^(\d*)\^(done|running|connected|error|exit)(?:,(.*))?$", line)
    if m:
        return {"kind": "result", "token": m.group(1), "cls": m.group(2),
                "payload": _payload(m.group(3))}
    m = re.match(r"^([*+=])([A-Za-z-]+)(?:,(.*))?$", line)
    if m:
        kind = {"*": "exec", "+": "status", "=": "notify"}[m.group(1)]
        return {"kind": kind, "cls": m.group(2), "payload": _payload(m.group(3))}
    if line[0] in "~@&":
        text = _P(line).string() if line[1:2] == '"' else line[1:]
        return {"kind": "stream", "stream": line[0], "text": text}
    if line.startswith("(gdb)"):
        return {"kind": "prompt"}
    return {"kind": "other", "text": line}


def _ascii_tmp_root():
    # gdb 的 console 命令在 Windows 上按 ANSI 码页解析路径，
    # 中文用户名会导致 run < 输入文件 重定向失败，故用纯 ASCII 目录。
    pub = os.environ.get("PUBLIC")
    if pub and pub.isascii() and os.path.isdir(pub):
        try:
            probe = os.path.join(pub, ".oj_write_probe")
            with open(probe, "w") as f:
                f.write("ok")
            os.remove(probe)
            return pub
        except Exception:
            pass
    return None


def find_gdb():
    w = shutil.which("gdb")
    if w:
        return w
    roots = [os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles")]
    candidates = [
        os.path.join(root, "Embarcadero", "Dev-Cpp", "TDM-GCC-64", "bin", "gdb.exe")
        for root in roots if root
    ]
    system_drive = os.environ.get("SystemDrive")
    if system_drive:
        candidates.extend(
            os.path.join(system_drive + os.sep, name, "bin", "gdb.exe")
            for name in ("TDM-GCC-64", "mingw64")
        )
    for cand in candidates:
        if os.path.isfile(cand):
            return cand
    return None


def _clip(v, n=240):
    s = str(v)
    s = s.replace("\n", "\\n")
    return s if len(s) <= n else s[:n] + "…"


# ---------------------------------------------------------------- 会话
class DebugSession:
    def __init__(self):
        self.lock = threading.RLock()
        self.proc = None
        self.reader = None
        self.pending = {}
        self.token = 0
        self.stop_rec = None
        self.stop_evt = threading.Event()
        self.out = []
        self.log = []
        self.running = False
        self.alive = False
        self.tmp = None
        self.bps = {}          # line -> gdb breakpoint number
        self.exit_code = None
        self.note = ""
        self.out_path = None

    # ---- 底层 IO
    def _read_loop(self):
        try:
            for raw in iter(self.proc.stdout.readline, b""):
                rec = parse_record(_srv().decode_output(raw))
                if not rec:
                    continue
                k = rec["kind"]
                if k == "result" and rec.get("token"):
                    fut = self.pending.pop(int(rec["token"]), None)
                    if fut:
                        fut["rec"] = rec
                        fut["evt"].set()
                elif k == "exec" and rec["cls"] == "stopped":
                    self.stop_rec = rec
                    self.running = False
                    self.stop_evt.set()
                elif k == "exec" and rec["cls"] == "running":
                    self.running = True
                elif k == "stream":
                    if rec["stream"] == "@":
                        self.out.append(rec["text"])
                    elif rec["stream"] == "~":
                        self.log.append(rec["text"])
        except Exception:
            pass
        finally:
            self.alive = False
            self.stop_evt.set()
            for fut in list(self.pending.values()):
                fut["rec"] = {"kind": "result", "cls": "error",
                              "payload": {"msg": "gdb 进程已退出"}}
                fut["evt"].set()
            self.pending.clear()

    def send(self, cmd, timeout=12):
        with self.lock:
            if not self.proc or self.proc.poll() is not None:
                raise RuntimeError("调试会话已结束")
            self.token += 1
            t = self.token
            fut = {"evt": threading.Event(), "rec": None}
            self.pending[t] = fut
            self.proc.stdin.write(("%d%s\n" % (t, cmd)).encode("utf-8"))
            self.proc.stdin.flush()
        if not fut["evt"].wait(timeout):
            self.pending.pop(t, None)
            raise RuntimeError("gdb 响应超时：%s" % cmd)
        return fut["rec"]

    def wait_stop(self, timeout):
        return self.stop_evt.wait(timeout)

    # ---- 生命周期
    def start(self, code, input_text, breakpoints):
        self.stop()
        gdb = find_gdb()
        if not gdb:
            return {"ok": False, "error": "未找到 gdb。请确认 TDM-GCC/MinGW 已安装并加入 PATH。"}
        gpp = _srv().find_gpp()
        if not gpp:
            return {"ok": False, "error": "未找到 g++。"}
        self.tmp = tempfile.mkdtemp(prefix="oj_dbg_", dir=_ascii_tmp_root())
        src = os.path.join(self.tmp, "main.cpp")
        exe = os.path.join(self.tmp, "main.exe")
        with open(src, "w", encoding="utf-8", newline="\n") as f:
            f.write(code)
        try:
            cp = subprocess.run([gpp, "-std=c++17", "-g", "-O0", "-pipe", "-o", exe, src],
                                capture_output=True, timeout=40,
                                creationflags=subprocess.CREATE_NO_WINDOW)
        except subprocess.TimeoutExpired:
            self.stop()
            return {"ok": False, "error": "编译超时（40 秒）。"}
        if cp.returncode != 0:
            msg = (_srv().decode_output(cp.stderr) or _srv().decode_output(cp.stdout) or "").strip()
            msg = msg.replace(src, "main.cpp")
            self.stop()
            return {"ok": False, "error": msg or "编译失败。", "ce": True}
        inp = os.path.join(self.tmp, "input.txt")
        with open(inp, "w", encoding="utf-8", newline="\n") as f:
            f.write(input_text or "")
        self.out_path = os.path.join(self.tmp, "output.txt")

        self.out = []
        self.log = []
        self.bps = {}
        self.stop_rec = None
        self.exit_code = None
        self.note = ""
        self.proc = subprocess.Popen(
            [gdb, "--interpreter=mi2", "--quiet", "--nx", exe],
            stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
            cwd=self.tmp, creationflags=subprocess.CREATE_NO_WINDOW)
        self.alive = True
        self.reader = threading.Thread(target=self._read_loop, daemon=True)
        self.reader.start()
        try:
            self.send("-gdb-set pagination off")
            self.send("-gdb-set confirm off")
            self.send("-gdb-set print elements 24")
            self.send("-gdb-set print pretty off")
            self.send("-break-insert -t main")
            for ln in sorted(set(int(x) for x in (breakpoints or []))):
                if ln >= 1:
                    self._insert_bp(ln)
            self.stop_evt.clear()
            # Windows 下子进程 stdout 不进 MI 流，重定向到文件再读取
            self.send('-interpreter-exec console "run < %s > %s 2>&1"'
                      % (inp.replace("\\", "/"), self.out_path.replace("\\", "/")), timeout=40)
            if not self.wait_stop(20):
                self._interrupt()
                self.wait_stop(5)
                self.note = "程序 20 秒内未暂停，已自动中断。"
        except Exception as e:
            err = str(e)
            self.stop()
            return {"ok": False, "error": "调试启动失败：%s" % err}
        return {"ok": True, "state": self.snapshot()}

    def _insert_bp(self, ln):
        rec = self.send("-break-insert %d" % ln)
        if rec["cls"] == "done":
            num = (rec["payload"].get("bkpt") or {}).get("number")
            if num:
                self.bps[ln] = int(num)

    def _interrupt(self):
        try:
            self.send("-exec-interrupt", timeout=5)
        except Exception:
            pass

    def stop(self):
        with self.lock:
            if self.proc:
                _srv().kill_tree(self.proc)
                try:
                    self.proc.stdin.close()
                except Exception:
                    pass
                self.proc = None
            self.alive = False
            self.running = False
            if self.tmp:
                shutil.rmtree(self.tmp, ignore_errors=True)
                self.tmp = None
            self.bps = {}
            self.stop_rec = None

    # ---- 动作
    def action(self, act, add=None, remove=None):
        if not self.alive:
            return {"ok": False, "error": "没有进行中的调试会话。"}
        try:
            for ln in (remove or []):
                num = self.bps.pop(int(ln), None)
                if num:
                    self.send("-break-delete %d" % num)
            for ln in (add or []):
                ln = int(ln)
                if ln not in self.bps:
                    self._insert_bp(ln)
            if act in ("continue", "next", "step", "finish"):
                cmd = {"continue": "-exec-continue", "next": "-exec-next",
                       "step": "-exec-step", "finish": "-exec-finish"}[act]
                self.note = ""
                self.stop_evt.clear()
                self.send(cmd, timeout=15)
                if not self.wait_stop(10):
                    self._interrupt()
                    if not self.wait_stop(5):
                        return {"ok": False, "error": "程序无响应，已停止。", "state": self.snapshot()}
                    self.note = "运行超过 10 秒未暂停，已自动中断（可能死循环）。可继续或停止。"
            elif act == "interrupt":
                self.stop_evt.clear()
                self._interrupt()
                self.wait_stop(5)
        except Exception as e:
            return {"ok": False, "error": str(e), "state": self.snapshot()}
        return {"ok": True, "state": self.snapshot()}

    def evaluate(self, expr):
        if not self.alive:
            return {"ok": False, "error": "没有进行中的调试会话。"}
        esc = expr.replace("\\", "\\\\").replace('"', '\\"')
        try:
            rec = self.send('-data-evaluate-expression "%s"' % esc)
        except Exception as e:
            return {"ok": False, "error": str(e)}
        if rec["cls"] == "done":
            return {"ok": True, "value": _clip(rec["payload"].get("value", ""), 400)}
        return {"ok": False, "error": _clip(rec["payload"].get("msg", "无法求值"), 200)}

    # ---- 状态
    def _read_output(self):
        path = getattr(self, "out_path", None)
        if not path:
            return "".join(self.out)[-8000:]
        try:
            with open(path, "rb") as f:
                raw = f.read()
            return _srv().decode_output(raw).replace("\r\n", "\n")[-8000:]
        except Exception:
            return "".join(self.out)[-8000:]

    def snapshot(self):
        st = {"status": "idle", "reason": "", "line": None, "func": "", "file": "",
              "exit_code": None, "note": self.note,
              "output": self._read_output(),
              "breakpoints": [{"line": l, "number": n} for l, n in sorted(self.bps.items())],
              "locals": [], "stack": []}
        rec = self.stop_rec
        if rec:
            p = rec.get("payload") or {}
            reason = p.get("reason", "")
            frame = p.get("frame") or {}
            st["reason"] = reason
            st["func"] = frame.get("func", "")
            st["file"] = os.path.basename(frame.get("file", "") or "")
            ln = frame.get("line")
            st["line"] = int(ln) if ln else None
            if reason.startswith("exited"):
                st["status"] = "exited"
                ec = p.get("exit-code")
                try:
                    st["exit_code"] = int(ec) if ec is not None else 0
                except Exception:
                    st["exit_code"] = ec
            elif reason == "signal-received":
                st["status"] = "stopped"
                st["note"] = "收到信号：%s（程序可能崩溃）" % p.get("signal-name", "")
            else:
                st["status"] = "stopped"
        elif self.alive:
            st["status"] = "running"
        if st["status"] == "stopped" and self.alive:
            try:
                r = self.send("-stack-list-locals --all-values", timeout=6)
                if r["cls"] == "done":
                    for v in (r["payload"].get("locals") or []):
                        if isinstance(v, dict):
                            st["locals"].append({"name": v.get("name", "?"),
                                                 "type": _clip(v.get("type", ""), 60),
                                                 "value": _clip(v.get("value", ""), 240)})
            except Exception:
                pass
            try:
                r = self.send("-stack-list-frames", timeout=6)
                if r["cls"] == "done":
                    for f in (r["payload"].get("stack") or []):
                        fr = f.get("frame", f) if isinstance(f, dict) else {}
                        st["stack"].append({"level": fr.get("level", ""),
                                            "func": fr.get("func", "?"),
                                            "line": fr.get("line", ""),
                                            "file": os.path.basename(fr.get("file", "") or "")})
            except Exception:
                pass
        return st


SESSION = DebugSession()


def api_start(body):
    code = body.get("code") or ""
    if not code.strip():
        return {"ok": False, "error": "编辑器里没有代码。"}
    return SESSION.start(code, body.get("input") or "", body.get("breakpoints") or [])


def api_action(body):
    return SESSION.action(body.get("action") or "continue",
                          body.get("add"), body.get("remove"))


def api_eval(body):
    expr = (body.get("expr") or "").strip()
    if not expr:
        return {"ok": False, "error": "表达式为空。"}
    return SESSION.evaluate(expr)


def api_stop():
    SESSION.stop()
    return {"ok": True, "state": {"status": "idle"}}
