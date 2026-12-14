# -*- coding: utf-8 -*-
"""黔灵 IDE 启动器：拉起本地服务 + 以独立应用窗口打开界面。

用法：双击「启动黔灵IDE.vbs」，或 python launcher.py
"""
import ctypes
import os
import subprocess
import sys
import time
import urllib.request

BASE = os.path.dirname(os.path.abspath(__file__))
PORT = int(os.environ.get("IDE_PORT", "8878"))
URL = "http://127.0.0.1:%d/" % PORT
LOG = os.path.join(BASE, "ide.log")
PROFILE = os.path.join(BASE, ".browser")
CREATE_NO_WINDOW = 0x08000000 if os.name == "nt" else 0


def log(msg):
    try:
        with open(LOG, "a", encoding="utf-8") as f:
            f.write("[launcher] %s\n" % msg)
    except Exception:
        pass


def _cim_query(ps):
    """在 PowerShell 里查 chrome 命令行，避开 subprocess 的窗口闪烁。"""
    try:
        r = subprocess.run(["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
                           capture_output=True, text=True, creationflags=CREATE_NO_WINDOW, timeout=20)
        return (r.stdout or "").strip()
    except Exception:
        return ""


def kill_stale_profile_chrome():
    """清掉仍然挂着本 profile 的旧 chrome，避免新窗口被“转交”给看不见的实例。"""
    q = ("$p=Get-CimInstance Win32_Process -Filter \"Name='chrome.exe'\" | "
         "Where-Object { $_.CommandLine -like '*%s*' } | "
         "Where-Object { $_.CommandLine -notlike '*--type=*' }; "
         "if($p){$p | ForEach-Object { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue }; 'killed ' + @($p).Count}else{'none'}") % PROFILE
    return _cim_query(q)


def window_titles():
    """枚举所有可见顶层窗口的标题（用于判断应用窗口是否还开着）。"""
    u = ctypes.windll.user32
    res = []
    try:
        CPI = ctypes.WINFUNCTYPE(ctypes.c_bool, ctypes.c_void_p, ctypes.c_void_p)
        def _cb(hwnd, _):
            try:
                if u.IsWindowVisible(hwnd):
                    n = u.GetWindowTextLengthW(hwnd)
                    if n > 0:
                        buf = ctypes.create_unicode_buffer(n + 1)
                        u.GetWindowTextW(hwnd, buf, n + 1)
                        if buf.value:
                            res.append(buf.value)
            except Exception:
                pass
            return True
        u.EnumWindows(CPI(_cb), 0)
    except Exception:
        pass
    return res


def app_window_alive():
    return any(("黔灵 IDE" in t) for t in window_titles())


def msgbox(text, title="黔灵 IDE"):
    try:
        ctypes.windll.user32.MessageBoxW(0, text, title, 0x10)
    except Exception:
        pass


def ping(timeout=0.9):
    try:
        urllib.request.urlopen(URL + "api/settings", timeout=timeout)
        return True
    except Exception:
        return False


def port_busy():
    import socket
    s = socket.socket()
    try:
        s.settimeout(0.4)
        return s.connect_ex(("127.0.0.1", PORT)) == 0
    finally:
        s.close()


def python_console():
    """优先用 python.exe（有 stdout，CREATE_NO_WINDOW 下不显示窗口）。"""
    exe = sys.executable
    if exe and os.path.basename(exe).lower() == "pythonw.exe":
        alt = os.path.join(os.path.dirname(exe), "python.exe")
        if os.path.isfile(alt):
            return alt
    return exe or "python.exe"


REG_KEYS = [
    r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\chrome.exe",
    r"SOFTWARE\Microsoft\Windows\CurrentVersion\App Paths\msedge.exe",
]


def find_browser():
    for p in (
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ):
        if os.path.isfile(p):
            return p
    try:
        import winreg
        for key in REG_KEYS:
            for root in (winreg.HKEY_LOCAL_MACHINE, winreg.HKEY_CURRENT_USER):
                try:
                    with winreg.OpenKey(root, key) as k:
                        val = winreg.QueryValue(k, None)
                        if val and os.path.isfile(val):
                            return val
                except OSError:
                    continue
    except Exception:
        pass
    return None


def screen_center(width, height):
    try:
        u = ctypes.windll.user32
        sw, sh = u.GetSystemMetrics(0), u.GetSystemMetrics(1)
        return max(0, (sw - width) // 2), max(0, (sh - height) // 2 - 24)
    except Exception:
        return 60, 40


def start_server():
    env = dict(os.environ)
    env["IDE_PORT"] = str(PORT)
    return subprocess.Popen(
        [python_console(), os.path.join(BASE, "server.py")],
        cwd=BASE, env=env, creationflags=CREATE_NO_WINDOW,
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        stdin=subprocess.DEVNULL,
    )


def open_window(browser):
    w, h = 1450, 950
    x, y = screen_center(w, h)
    args = [
        browser,
        "--app=" + URL,
        "--user-data-dir=" + PROFILE,
        "--window-size=%d,%d" % (w, h),
        "--window-position=%d,%d" % (x, y),
        "--no-first-run",
        "--no-default-browser-check",
        "--disable-features=Translate,MediaRouter",
        "--disable-session-crashed-bubble",
    ]
    return subprocess.Popen(args, creationflags=CREATE_NO_WINDOW)


def main():
    os.makedirs(PROFILE, exist_ok=True)
    browser = find_browser()
    if not browser:
        msgbox("没有找到 Chrome 或 Edge，无法打开界面。\n请安装 Chrome，或改用浏览器访问 %s" % URL)
        return

    own_server = False
    srv = None
    if ping():
        log("reuse running server on %d" % PORT)
    elif port_busy():
        msgbox("端口 %d 已被其它程序占用，黔灵 IDE 无法启动。\n可以设置环境变量 IDE_PORT 换一个端口。" % PORT)
        return
    else:
        srv = start_server()
        own_server = True
        for _ in range(40):
            if ping():
                break
            if srv.poll() is not None:
                break
            time.sleep(0.5)
        if not ping():
            msgbox("本地服务启动失败，请查看日志：\n%s" % LOG)
            try:
                srv.terminate()
            except Exception:
                pass
            return
        log("server started on %d" % PORT)

    if own_server:
        log("stale profile chrome: %s" % kill_stale_profile_chrome())

    win = open_window(browser)
    try:
        up = False
        for _ in range(30):  # 最多等 15 s 让窗口出现
            if app_window_alive():
                up = True
                break
            if win.poll() is not None and not own_server:
                break
            time.sleep(0.5)
        log("window up" if up else "window not found")

        if not own_server:
            # 服务是别处拉起的：窗口已交给已有实例，这里直接退出
            return

        if not up:
            log("abort: window never appeared")
            return

        # 自己拉起的服务：以窗口是否存在为准，窗口关掉就停服务
        miss = 0
        while True:
            time.sleep(2)
            if app_window_alive():
                miss = 0
            else:
                miss += 1
                if miss >= 2:
                    break
        log("window closed")
    finally:
        if own_server and srv is not None:
            try:
                subprocess.run(["taskkill", "/F", "/T", "/PID", str(srv.pid)],
                               capture_output=True, creationflags=CREATE_NO_WINDOW, timeout=10)
            except Exception:
                try:
                    srv.terminate()
                except Exception:
                    pass
            log("server stopped")


if __name__ == "__main__":
    main()
