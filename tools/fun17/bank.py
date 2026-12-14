# -*- coding: utf-8 -*-
"""第 17 届 UESTC 趣味程序设计竞赛 Round 1 / Round 2 题目内容（题面 + 参考解 + 样例）。
题面来自官方 PDF；Round 2 英文题面已译为中文。两道通信题（R1-D / R2-D）改编为
固定构造方案的单次运行版本，以便本地 OJ 精确比对判题，改编说明见 note_md。
"""

DIFF_LABELS = {1: "入门", 2: "基础", 3: "提高", 4: "进阶", 5: "挑战", 6: "精锐", 7: "巅峰"}

SRC_R1 = "第17届 UESTC 趣味程序设计竞赛 Round 1（2026-11-15，成都）"
SRC_R2 = "第17届 UESTC 趣味程序设计竞赛 Round 2（2026-11-22，UESTC）"

# ---------------------------------------------------------------- C++ 参考解

SOL = {}

SOL["fun1-a"] = r'''#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        long long n, m, k;
        cin >> n >> m >> k;
        // 无论从哪条广告开始看，k 分钟内覆盖的播放次数都是 ceil(k/m)
        // 广告只有 n 种，取最小值即可
        cout << min(n, (k + m - 1) / m) << '\n';
    }
    return 0;
}
'''

SOL["fun1-b"] = r'''#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    map<string, int> mp1{
        {"C", 0}, {"C#", 1}, {"D", 2}, {"D#", 3},
        {"E", 4}, {"F", 5}, {"F#", 6}, {"G", 7},
        {"G#", 8}, {"A", 9}, {"A#", 10}, {"B", 11}};
    string mp2[12] = {"I", "#I", "II", "#II", "III", "IV",
                      "#IV", "V", "#V", "VI", "#VI", "VII"};
    int n;
    string x;
    cin >> n >> x;
    for (int i = 0; i < n; i++) {
        string y;
        cin >> y;
        // 模 12 作差即得音级编号；先加 12 保证非负
        cout << mp2[(mp1[y] - mp1[x] + 12) % 12] << " \n"[i == n - 1];
    }
    return 0;
}
'''

SOL["fun1-c"] = r'''#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> s(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        ll a;
        cin >> a;
        s[i] = s[i - 1] + a;
    }
    while (q--) {
        int l, r, p;
        cin >> l >> r >> p;
        // 关键结论：区间长度 >= 11 时，偶数子区间和至少 floor(11^2/4)=30 个，
        // 乘积必含因子 2^30，而 p <= 30，答案恒为 0
        if (r - l + 1 >= 11) {
            cout << 0 << '\n';
            continue;
        }
        ll mod = 1LL << p, ans = 1;
        for (int i = l; i <= r && ans; i++)
            for (int j = i; j <= r && ans; j++)
                ans = ans * ((s[j] - s[i - 1]) % mod) % mod;
        cout << ans << '\n';
    }
    return 0;
}
'''

SOL["fun1-d"] = r'''#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n;
        string s;
        cin >> n >> s;
        // 固定方案：原样保留每一位，在相邻两位之间插入
        // 与两者都不同的最小数字（0/1/2 中总存在）
        string t;
        t += s[0];
        for (int i = 1; i < n; i++) {
            int x = s[i - 1] - '0', y = s[i] - '0';
            int z = 0;
            while (z == x || z == y) z++;
            t += char('0' + z);
            t += s[i];
        }
        cout << t << '\n';
    }
    return 0;
}
'''

SOL["fun1-e"] = r'''#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    const int U = 200000;
    vector<vector<int>> add(U + 2);
    for (int i = 0; i < n; i++) {
        int l, r;
        cin >> l >> r;
        add[l].push_back(r);
    }
    // 扫描左端点 x，维护 l<=x 的区间中最大的两个右端点 m1>=m2
    // R(x)=m2 即从 x 出发能两人覆盖到的最右时刻
    vector<pair<int, int>> ans;
    int m1 = 0, m2 = 0;
    for (int x = 1; x <= U; x++) {
        int last = m2;  // 加入本组前的第二大右端点
        for (int r : add[x]) {
            if (r >= m1) { m2 = m1; m1 = r; }
            else if (r > m2) m2 = r;
        }
        // R>=x 才有合格片段；R>last 说明无法向左延长，才是极大的
        if (m2 >= x && m2 > last) ans.push_back({x, m2});
    }
    cout << ans.size() << '\n';
    for (auto [x, y] : ans) cout << x << ' ' << y << '\n';
    return 0;
}
'''

SOL["fun1-f"] = r'''#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<array<ll, 3>> v(n);  // a, b, c
    for (auto &x : v) cin >> x[0] >> x[1] >> x[2];
    // Johnson 排序：令 A=a+c, B=b+c
    // A<=B 的订单放前组按 A 升序；A>B 的放后组按 B 降序
    vector<int> front, back;
    for (int i = 0; i < n; i++)
        (v[i][0] <= v[i][1] ? front : back).push_back(i);
    sort(front.begin(), front.end(), [&](int i, int j) {
        return v[i][0] + v[i][2] < v[j][0] + v[j][2];
    });
    sort(back.begin(), back.end(), [&](int i, int j) {
        return v[i][1] + v[i][2] > v[j][1] + v[j][2];
    });
    ll ta = 0, tb = 0;
    auto go = [&](int i) {
        ta += v[i][0];
        tb = max(tb, ta + v[i][2]) + v[i][1];
    };
    for (int i : front) go(i);
    for (int i : back) go(i);
    cout << tb << '\n';
    return 0;
}
'''

SOL["fun2-a"] = r'''#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    long long h = -1;
    int cnt = 0;
    for (int i = 0; i < n; i++) {
        long long id, hi;
        string s;
        cin >> id >> hi >> s;
        if (hi != h) { h = hi; cnt = 0; }  // 新的一小时，计数清零
        const char *resp = "none";
        if (s == "laizhiniukeniang") {     // 完全相等才计数，区分大小写
            cnt++;
            if (cnt <= 3) resp = "photo";
            else if (cnt == 4) resp = "meiyoula";
        }
        cout << id << ' ' << resp << '\n';
    }
    return 0;
}
'''

SOL["fun2-b"] = r'''#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        ll k;
        cin >> n >> k;
        vector<ll> a(n), b(n);
        for (auto &x : a) cin >> x;
        for (auto &x : b) cin >> x;
        bool ok = true;
        for (int i = 0; i < n; i++) {
            // d = b-a = 2x-k，故 x=(d+k)/2 须为 [0,k] 内整数
            ll d = b[i] - a[i] + k;
            if (d < 0 || d > 2 * k || (d & 1)) ok = false;
        }
        cout << (ok ? "YES" : "NO") << '\n';
    }
    return 0;
}
'''

SOL["fun2-c"] = r'''#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll m;
    cin >> n >> m;
    vector<ll> y(n + 1), h(n + 1);
    for (int i = 0; i < n; i++) {
        int x;
        ll yy;
        cin >> x >> yy;
        y[x] = yy;
    }
    for (int i = 1; i <= n; i++) h[i] = y[i];
    // 两遍扫描后 h[i] = min_j(y[j]+|i-j|)，即每列可行的最大高度
    for (int i = 2; i <= n; i++) h[i] = min(h[i], h[i - 1] + 1);
    for (int i = n - 1; i >= 1; i--) h[i] = min(h[i], h[i + 1] + 1);
    ll ans = 0;
    for (int i = 1; i <= n; i++) ans += y[i] - h[i];
    cout << ans << '\n';
    return 0;
}
'''

SOL["fun2-d"] = r'''#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int T;
    cin >> T;
    while (T--) {
        int n, m, k;
        cin >> n >> m >> k;
        string s, x;
        cin >> s >> x;
        string t = s;
        // 每 30 个字符一组，传递消息中的两个字母 a,b（0..25）
        for (int g = 0; g < m / 2; g++) {
            int a = x[2 * g] - 'a', b = x[2 * g + 1] - 'a';
            int base = 30 * g;
            if (b > 0)
                t[base + a] = char('a' + (s[base + a] - 'a' + b) % 26);
            else if (a > 0)
                t[base + 26] = char('a' + (s[base + 26] - 'a' + a) % 26);
            // a=b=0 时不修改
        }
        cout << t << '\n';
    }
    return 0;
}
'''

SOL["fun2-e"] = r'''#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int n;
vector<ll> A, B;

ll fdiv(ll u, ll v) {  // 向下取整除法，v > 0
    ll q = u / v;
    if (u % v && u < 0) q--;
    return q;
}

bool check(ll X) {
    vector<ll> pre, suf;
    for (int i = 0; i < n; i++) {
        ll a = A[i], b = B[i];
        if (b > 0) {
            ll r = fdiv(X - a, b);      // j <= floor((X-a)/b)
            if (r < 1) return false;
            pre.push_back(min<ll>(r, n));
        } else if (b < 0) {
            ll l = -fdiv(X - a, -b);    // j >= ceil((a-X)/(-b))
            if (l > n) return false;
            suf.push_back(max<ll>(l, 1));
        } else {
            if (a > X) return false;
            pre.push_back(n);
        }
    }
    // 前缀任务按截止日升序放最前面的天；后缀任务按最早日降序放最后面的天
    sort(pre.begin(), pre.end());
    for (int i = 0; i < (int)pre.size(); i++)
        if (pre[i] < i + 1) return false;
    sort(suf.rbegin(), suf.rend());
    for (int i = 0; i < (int)suf.size(); i++)
        if (suf[i] > n - i) return false;
    return true;
}

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    cin >> n;
    A.resize(n);
    B.resize(n);
    for (int i = 0; i < n; i++) cin >> A[i] >> B[i];
    // |a + j*b| <= 1e9 + 2e5*1e9 ≈ 2.00001e14，±3e14 足够
    ll lo = -300000000000000LL, hi = 300000000000000LL;
    while (lo < hi) {
        ll mid = lo + (hi - lo) / 2;
        if (check(mid)) hi = mid;
        else lo = mid + 1;
    }
    cout << lo << '\n';
    return 0;
}
'''

SOL["fun2-f"] = r'''#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k, x, t, c;
    ll m;
    cin >> n >> m >> k >> x >> t >> c;
    vector<ll> a(n + 1);
    for (int i = 1; i <= n; ++i) cin >> a[i];
    string p;
    cin >> p;

    int S = n + x + t + 9;
    vector<ll> f(S + 1, 0), g(S + 1, 0), w(n + 2, 0);
    int Q = (n + c - 1) / c;

    for (int q = 1; q <= Q; ++q) {
        fill(g.begin(), g.end(), 0);
        for (int i = 1; i <= n; ++i) w[i] = a[i] + f[i + t];

        deque<pair<int, ll>> u, v;   // 长度 k 与 x 的滑动窗口最大值
        for (int i = n; i >= 1; --i) {
            while (!u.empty() && u.front().first >= i + k) u.pop_front();
            while (!v.empty() && v.front().first >= i + x) v.pop_front();
            while (!u.empty() && u.back().second <= w[i]) u.pop_back();
            while (!v.empty() && v.back().second <= w[i]) v.pop_back();
            u.push_back({i, w[i]});
            v.push_back({i, w[i]});

            int d = (p[i - 1] == '1' ? x : k);
            g[i] = g[i + t];  // 不使用神威，被命中后 i+t 恢复
            g[i] = max(g[i], (p[i - 1] == '0' ? u.front().second
                                               : v.front().second));
            int j = i + d + (d < c ? t : 0);
            g[i] = max(g[i], f[j]);  // 使用神威但不攻击
        }

        if (g[1] >= m) {
            cout << q << '\n';
            return 0;
        }
        f.swap(g);
    }
    cout << -1 << '\n';
    return 0;
}
'''

# ---------------------------------------------------------------- 题目定义

P = []


def add(pid, rnd, letter, title, diff, tl, tags, statement, inp, out, cons,
        samples, note="", hints=None, factors=None):
    src = (SRC_R1 if rnd == 1 else SRC_R2) + " 题目" + letter
    if note:
        src += "（本地改编版）"
    src += "；题面源自官方 PDF，测试数据由本地 OJ 独立生成"
    P.append(dict(
        id=pid, kind="contest", chapter=35,
        chapter_title="UESTC 趣味程序设计竞赛",
        label="Fun%d·%s" % (rnd, letter), title=title, difficulty=diff,
        statement_md=statement, input_md=inp, output_md=out,
        constraints_md=cons, samples=samples, note_md=note,
        source=src, solution="solutions/%s.cpp" % pid,
        solution_name=pid + ".cpp", time_limit=tl, tags=tags,
        difficulty_label=DIFF_LABELS[diff],
        hints=hints or [], factors=factors or [],
    ))


add("fun1-a", 1, "A", "广告", 2, 2.0, ["数学", "上取整", "模拟"],
    """夏美子喜欢看广告。杏里在樱之丘高等学校的电梯显示屏上投放了 $n$ 种不同的广告，编号为 $1,2,\\dots,n$。显示屏按编号顺序依次播放，第 $n$ 条播完后从第 1 条重新开始，每条广告恰好播放 $m$ 分钟，切换之间没有间隔。

夏美子可以选择在**任意一条广告恰好开始播放的时刻**走进电梯，连续观看恰好 $k$ 分钟后立即离开。以进入时刻为 0，观看时段为左闭右开区间 $[0,k)$：离开时恰好开始播放的广告不算看过；只要看到某条广告的一部分（无论是否看完）就算看过。

她希望看到的广告**种类数**尽可能多，问最多能看到多少种。""",
    """第一行一个正整数 $T$（$1 \\le T \\le 2\\times10^5$），表示测试数据组数。
接下来 $T$ 行，每行三个正整数 $n,m,k$（$1 \\le n,m,k \\le 10^9$），分别表示广告种类数、单条广告时长与总观看时长。""",
    "共 $T$ 行，每行一个正整数，表示该组数据中夏美子最多能看到的广告种类数。",
    "$1 \\le T \\le 2\\times10^5$，$1 \\le n,m,k \\le 10^9$。",
    [dict(**{"in": "5\n5 2 7\n5 2 8\n5 2 11\n4 2 1\n6 3 8", "out": "4\n4\n5\n1\n3"})],
    hints=[
        "无论从哪条广告开始看，$k$ 分钟内经历的广告播放次数都相同，先算出这个次数。",
        "$k$ 不是 $m$ 的倍数时，最后一条只看到一部分也算看过：播放次数是 $\\lceil k/m \\rceil$。",
        "广告一共只有 $n$ 种，答案再与 $n$ 取最小值；上取整可写成 $(k+m-1)/m$。",
    ],
    factors=[("知识点", 1, "上取整与最小值"), ("思维", 2, "发现起点不影响播放次数"),
             ("实现", 1, "一行公式"), ("细节", 2, "左闭右开区间、整除边界")])

add("fun1-b", 1, "B", "十二平均律", 2, 1.0, ["模拟", "字符串", "取模", "STL map"],
    """音乐具有优美的数学性质！你听到一段旋律并分辨出了音高，想知道在某个调式下每个音符的音级。本题概念高度简化，请以题面为准。

考虑一个局部钢琴键盘：7 个白键、5 个黑键，从左到右为 白-黑-白-黑-白-白-黑-白-黑-白-黑-白。12 个琴键对应的**音高类别**从左到右依次为：`C, C#, D, D#, E, F, F#, G, G#, A, A#, B`。仅有这 12 种合法音高类别（`E#`、`B#`、`H` 等均不合法）。

**X 自然大调**：把 12 个琴键看作一个环，从音高类别 $X$ 对应的琴键开始，向右依次重新编号为 1 至 12（最右侧琴键的右邻是最左侧琴键）。

**音级**：编号与音级的对应关系为

| 编号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 音级 | I | #I | II | #II | III | IV | #IV | V | #V | VI | #VI | VII |

给定 $N$ 个音高类别构成的旋律与调式 $X$，求每个音符在 $X$ 自然大调下的音级。所有字母均为大写。""",
    """第一行一个整数 $N$（$1 \\le N \\le 10^5$），表示音符总数。
第二行一个音高类别 $X$，表示规定的 $X$ 自然大调。
第三行 $N$ 个音高类别，用空格分隔。""",
    "一行 $N$ 个字符串，用空格分隔，表示这 $N$ 个音高类别依次对应的音级。",
    "$1 \\le N \\le 10^5$；所有音高类别均为题面给出的 12 种之一。",
    [
        {"in": "20\nA#\nG D A# A G A# A G F# A D G D A D A# A G A D",
         "out": "VI III I VII VI I VII VI #V VII III VI III VII III I VII VI VII III"},
        {"in": "21\nA#\nF D F D C A# A# A# D F G G G F D A# D# D D# G F",
         "out": "V III V III II I I I III V VI VI VI V III I IV III IV VI V"},
        {"in": "24\nA\nC# E F# E C# B B B A B E C# C# E F# E C# D D D C# D F# G#",
         "out": "III V VI V III II II II I II V III III V VI V III IV IV IV III IV VI VII"},
    ],
    hints=[
        "把 12 个音高类别编码为 0..11，环上作差就是编号。",
        "音高 $Y$ 在 $X$ 大调下的编号为 $(Y-X)\\bmod 12$（0 对应编号 1）。",
        "C++ 中写成 `(Y+12-X)%12` 保证非负；用 `map<string,int>` 存编码最省事。",
    ],
    factors=[("知识点", 2, "取模、字符串映射"), ("思维", 1, "按题意模拟"),
             ("实现", 2, "两张映射表"), ("细节", 2, "负数取模、输出分隔")])

add("fun1-c", 1, "C", "魔法", 4, 3.0, ["数学", "前缀和", "取模", "暴力", "结论题"],
    """千代田桃的魔法阵是一个长度为 $n$ 的正整数序列 $a_1,a_2,\\dots,a_n$。她做了 $q$ 次测试，每次指定 $l,r,p$：对完全包含在 $[l,r]$ 内的每个非空子区间 $[i,j]$，计算其中所有位置的魔力值之和，把这些和**相乘**，再对 $2^p$ 取模，即为效果值：

$$f(l,r,p)=\\Big(\\prod_{l\\le i\\le j\\le r}\\ \\sum_{k=i}^{j}a_k\\Big)\\bmod 2^p$$

请按顺序还原所有测试的效果值。建议使用 64 位整型存储中间结果，并在运算过程中及时取模。

取模即求余数，例如 $7\\bmod 3=1$，$15\\bmod 4=3$，$21\\bmod 3=0$；且 $(a\\times b)\\bmod M=((a\\bmod M)\\times(b\\bmod M))\\bmod M$。""",
    """第一行两个正整数 $n,q$（$1 \\le n,q \\le 2\\times10^5$）。
第二行 $n$ 个正整数 $a_1,\\dots,a_n$（$1 \\le a_i \\le 10^9$）。
接下来 $q$ 行，每行三个正整数 $l_i,r_i,p_i$（$1 \\le l_i \\le r_i \\le n$，$1 \\le p_i \\le 30$）。""",
    "共 $q$ 行，第 $i$ 行一个非负整数，表示第 $i$ 次测试的效果值。",
    "$1 \\le n,q \\le 2\\times10^5$，$1 \\le a_i \\le 10^9$，$1 \\le p_i \\le 30$。",
    [
        {"in": "3 4\n1 2 1\n1 3 4\n1 3 7\n2 3 1\n1 3 2", "out": "8\n72\n0\n0"},
        {"in": "6 5\n1145 1419 19810 9982 44 353\n1 3 30\n2 5 30\n3 6 4\n3 6 30\n1 5 5",
         "out": "67333712\n887369728\n0\n531574784\n0"},
    ],
    hints=[
        "先想什么时候答案一定是 0：只要乘积里因子 2 的个数不少于 $p$。",
        "子区间和为偶数就贡献一个因子 2。用前缀和奇偶性数一数：长度 $len$ 的区间至少有 $\\lfloor len^2/4 \\rfloor$ 个偶数子区间和。",
        "$len\\ge 11$ 时 $\\lfloor len^2/4 \\rfloor\\ge 30\\ge p$，答案恒为 0；长度 $\\le 10$ 的询问直接暴力乘即可。",
    ],
    factors=[("知识点", 3, "前缀和、奇偶性、取模"), ("思维", 4, "发现长区间答案恒为 0"),
             ("实现", 2, "阈值 + 小区间暴力"), ("细节", 3, "64 位乘法、及时取模")])

add("fun1-d", 1, "D", "三相电（改编）", 2, 1.0, ["构造", "字符串", "模拟"],
    """这是一道构造题。RainF 想向 FlameR 传递一个仅由 `0,1,2` 组成的字符串 $s$，但通信设备要求：**传输后的字符串中任意两个相邻字符都不能相同**。

原题是通信题（程序运行两次，分别编码与解码）。本地 OJ 采用**固定构造方案的单次运行改编版**：你只需按下述方案输出编码串 $t$，解码方按「取偶数位」即可还原 $s$。

**固定方案**：$t$ 的长度为 $2n-1$。偶数位（第 $0,2,4,\\dots$ 位，0 起标号）依次原样放入 $s$ 的每一位；在 $s$ 的相邻两位 $s_i,s_{i+1}$ 之间插入一个与两者都不同的**最小**数字（`0,1,2` 中总存在这样的数字）。$n=1$ 时 $t=s$。

可以验证：这样得到的 $t$ 相邻字符互不相同，且 $|t|=2n-1\\le 2n$；取 $t$ 的偶数位即还原出 $s$。""",
    """第一行一个整数 $T$（$1 \\le T \\le 10^5$），表示测试组数。
每组测试两行：第一行整数 $n$（$1 \\le n \\le 3\\times10^5$）；第二行仅含 `0,1,2` 的字符串 $s$，$|s|=n$。
保证 $\\sum n \\le 3\\times10^5$。""",
    "每组测试输出一行，为按固定方案构造的字符串 $t$（长度 $2n-1$，相邻字符不同）。",
    "$1 \\le T \\le 10^5$，$1 \\le n \\le 3\\times10^5$，$\\sum n \\le 3\\times10^5$。",
    [{"in": "3\n1\n0\n3\n012\n6\n000011", "out": "0\n02102\n01010102101"}],
    note="原题为通信题：第一次运行把 $s$ 编码为相邻不同的 $t$（$1\\le|t|\\le 2|s|$），第二次运行由 $t$ 还原 $s$，两次运行不共享内存。本地改编版固定了「相邻插位」方案（题解 Plan B 的规范化形式），使输出唯一、可精确判题。原题样例不唯一，故此处样例为改编方案下的新样例。",
    hints=[
        "0/1/2 只有三个数字，与两个已知数字都不同的数字一定存在。",
        "逐位输出 $s_i$，在两位之间插入与两者都不同的最小数字。",
        "注意 $n=1$ 时不需要插入任何字符。",
    ],
    factors=[("知识点", 1, "字符串构造"), ("思维", 2, "理解插位方案"),
             ("实现", 2, "逐位拼接"), ("细节", 2, "n=1 边界、最小数字选择")])

add("fun1-e", 1, "E", "星际导演", 5, 1.0, ["扫描线", "贪心", "区间", "思维"],
    """星际聊天室正在直播，共有 $n$ 位外星人，第 $i$ 位在整数时刻 $[l_i,r_i]$ 内在线（两端点均包含）。

导演想剪出片段 $[x,y]$（$x,y$ 为整数，$1\\le x\\le y\\le 2\\times10^5$）。若存在**两位不同的**外星人从时刻 $x$ 到 $y$ **始终**在线（中途不能换人），则片段合格：即存在 $i\\ne j$ 使 $l_i\\le x\\le y\\le r_i$ 且 $l_j\\le x\\le y\\le r_j$。

导演只保留**极大片段**：合格片段 $[x,y]$ 是极大的，当且仅当不存在更长且完整包含它的合格片段（向左、向右或同时向两侧延长都不行）。

输出所有不同的极大片段（端点分别相同视为同一片段）。""",
    """第一行一个整数 $n$（$1 \\le n \\le 2\\times10^5$）。
接下来 $n$ 行，每行两个整数 $l_i,r_i$（$1 \\le l_i \\le r_i \\le 2\\times10^5$）。""",
    """第一行一个整数 $m$，表示极大片段数量。
接下来 $m$ 行，每行两个整数 $x,y$，按 $x$ 从小到大输出。若 $m=0$，只输出一行 `0`。""",
    "$1 \\le n \\le 2\\times10^5$，$1 \\le l_i \\le r_i \\le 2\\times10^5$。",
    [
        {"in": "4\n1 3\n1 2\n2 4\n3 4", "out": "3\n1 2\n2 3\n3 4"},
        {"in": "3\n1 2\n3 3\n4 6", "out": "0"},
        {"in": "8\n1 8\n2 6\n3 4\n5 5\n10 10\n10 10\n12 13\n13 13",
         "out": "3\n2 6\n10 10\n13 13"},
    ],
    hints=[
        "「每一时刻都有两人在线」不等于「固定两人覆盖全段」，样例 1 的 $[1,3]$ 就是反例。",
        "固定左端点 $x$，在 $l_i\\le x$ 的区间里取**第二大**右端点 $R$（相同右端点按人数重复计），$[x,R]$ 就是从 $x$ 出发的最长合格片段。",
        "按 $l$ 分组扫描，维护最大两个右端点；仅当 $R\\ge x$ 且 $R$ 比加入本组前的第二大值更大时，$[x,R]$ 才是极大的。",
    ],
    factors=[("知识点", 3, "扫描线、维护前二大"), ("思维", 5, "极大性判定与去重"),
             ("实现", 3, "O(n+U) 扫描"), ("细节", 4, "重复区间、单点片段、R<x")])

add("fun1-f", 1, "F", "奶茶店的神秘排单", 5, 2.0, ["贪心", "排序", "Johnson 规则", "调度"],
    """奶茶店在时刻 0 收到 $n$ 个订单。店里只有一台煮茶机和一台封口机，时刻 0 均空闲。每杯奶茶依次经过：煮茶 $a_i$ 秒 → 冷却 $c_i$ 秒（不占机器，可多杯同时冷却）→ 封口 $b_i$ 秒。

你需要确定一个 $1..n$ 的排列作为处理顺序，**两台机器都严格按此顺序**处理：
- 每台机器同一时刻只能处理一杯；工序一旦开始必须连续进行到结束；
- 第 $i$ 杯在时刻 $t$ 煮好后，最早 $t+c_i$ 才能开始封口；若封口机正忙或还没轮到它，就继续等待；
- 封口机空闲时只能等顺序中的下一杯满足条件，**不能跳过**它去封口后面的奶茶。

求所有奶茶都完成封口的最早时刻。""",
    """第一行一个整数 $n$（$1 \\le n \\le 2\\times10^5$）。
接下来 $n$ 行，每行三个整数 $a_i,b_i,c_i$（$1 \\le a_i,b_i \\le 10^9$，$0 \\le c_i \\le 10^9$），分别为煮茶、封口、最短冷却时间（秒）。""",
    "一行一个整数，表示所有奶茶都完成封口的最早时刻（秒）。",
    "$1 \\le n \\le 2\\times10^5$，$1 \\le a_i,b_i \\le 10^9$，$0 \\le c_i \\le 10^9$。答案可达 $10^{14}$ 量级，需用 64 位整数。",
    [{"in": "4\n4 2 5\n2 5 0\n3 3 1\n1 2 5", "out": "17"}],
    hints=[
        "固定顺序后煮茶机连续工作一定最优，封口递推为 $t_b\\leftarrow\\max(t_b,t_a+c_i)+b_i$。",
        "令 $A_i=a_i+c_i$，$B_i=b_i+c_i$，可证明原问题等价于无冷却的双机流水作业（完成时间相差常数 $\\sum c_i$）。",
        "Johnson 排序：$A_i\\le B_i$ 的订单放前组按 $A_i$ 升序，其余放后组按 $B_i$ 降序，拼接后模拟一遍。",
    ],
    factors=[("知识点", 4, "Johnson 调度、相邻交换论证"), ("思维", 5, "冷却时间的等价转化"),
             ("实现", 2, "排序 + 一次模拟"), ("细节", 3, "long long、分组条件")])

add("fun2-a", 2, "A", "每小时只发三张", 2, 1.0, ["模拟", "字符串", "计数"],
    """（原题：No More, Only Three per Hour）

群聊里有个机器人，只对内容**恰好**为 `laizhiniukeniang` 的消息作出反应。每收到一条这样的消息，它统计**当前小时内**（含本条）收到的匹配消息数：
- 第 1、2、3 条：发送一张牛牛娘照片（输出 `photo`）；
- 第 4 条：回复 `meiyoula`（没有了）；
- 第 5 条及以后：不回复（输出 `none`）。

其他内容的消息不回复也**不计数**。匹配区分大小写，含有多余字符的消息不算匹配。每进入新的一小时，计数清零。

给定 $n$ 条消息（编号、时间戳、内容），已按时间顺序排列，同一小时内的消息按输入顺序处理。编号互不相同但不一定递增。时间戳是非负整数 $h$：距记录起点经过的小时数，**两条消息时间戳相等当且仅当属于同一小时**（例如 0 和 24 是不同的小时）。

按输入顺序输出机器人对每条消息的反应。""",
    """第一行一个整数 $n$（$1 \\le n \\le 10^5$）。
接下来 $n$ 行，每行两个整数 $id_i,h_i$ 和一个字符串 $s_i$，用单个空格分隔：
- $1 \\le id_i \\le 10^9$，互不相同；
- $0 \\le h_i \\le 10^9$，且 $h_1 \\le h_2 \\le \\dots \\le h_n$；
- $1 \\le |s_i| \\le 100$，仅含大小写英文字母与数字；所有内容总长不超过 $2\\times10^6$。""",
    """共 $n$ 行，按输入顺序输出。第 $i$ 行输出 $id_i$ 与反应（`photo` / `meiyoula` / `none`），用一个空格分隔。""",
    "$1 \\le n \\le 10^5$；输入规模较大，建议使用较快的读入方式。",
    [{"in": "8\n7 0 laizhiniukeniang\n8 0 laizhiniukeniangx\n2 0 laizhiniukeniang\n9 0 Laizhiniukeniang\n70 0 laizhiniukeniang\n13 0 laizhiniukeniang\n4 0 laizhiniukeniang\n3 24 laizhiniukeniang",
      "out": "7 photo\n8 none\n2 photo\n9 none\n70 photo\n13 meiyoula\n4 none\n3 photo"}],
    hints=[
        "时间戳单调不降，只需记录当前小时与计数，时间戳变化就清零。",
        "只有内容完全等于 laizhiniukeniang 才计数，大小写不同、有多余字符都不算。",
        "计数 1..3 输出 photo，4 输出 meiyoula，其余 none；不匹配的消息一律 none。",
    ],
    factors=[("知识点", 1, "模拟计数"), ("思维", 1, "按题意逐条处理"),
             ("实现", 2, "字符串比较、快读"), ("细节", 2, "大小写、跨小时清零")])

add("fun2-b", 2, "B", "Alice 与娃娃", 2, 1.0, ["数学", "奇偶性", "构造"],
    """（原题：Alice and the Dolls）

Alice 有 $n$ 个娃娃，第 $i$ 个初始高度 $a_i$，目标高度 $b_i$。一次操作中，她任选一个子集（可为空）：被选中的娃娃高度 $+1$，未被选中的高度 $-1$。

接下来 $t$ 天，每天她都从初始高度 $a_i$ 出发，**恰好**执行 $k$ 次操作。对每天判断：能否让所有娃娃都到达目标高度 $b_i$？""",
    """第一行一个整数 $t$（$1 \\le t \\le 10^4$）。
每组数据：第一行两个整数 $n,k$（$1 \\le n \\le 2\\times10^5$，$0 \\le k \\le 10^9$）；
第二行 $n$ 个整数 $a_i$；第三行 $n$ 个整数 $b_i$（$-10^9 \\le a_i,b_i \\le 10^9$）。
保证 $\\sum n \\le 2\\times10^5$。""",
    "每组数据输出一行 `YES` 或 `NO`（大小写不限）。",
    "$1 \\le t \\le 10^4$，$\\sum n \\le 2\\times10^5$，$0 \\le k \\le 10^9$，$|a_i|,|b_i| \\le 10^9$。",
    [{"in": "5\n3 3\n2 -1 5\n3 2 2\n2 4\n10 0\n10 3\n1 5\n1\n8\n2 0\n-5 7\n-5 7\n4 2\n0 0 0 0\n2 -2 0 1",
      "out": "YES\nNO\nNO\nYES\nNO"}],
    hints=[
        "设第 $i$ 个娃娃被选中 $x_i$ 次，则 $\text{差} = b_i - a_i = 2x_i - k$。",
        "反解 $x_i=(b_i-a_i+k)/2$：必须是整数且落在 $[0,k]$ 内。",
        "条件也是充分的：第 $j$ 次操作选中所有 $x_i\\ge j$ 的娃娃即可；注意 $k=0$ 与 64 位整数。",
    ],
    factors=[("知识点", 2, "奇偶性、方程反解"), ("思维", 2, "把操作次数拆成选中次数"),
             ("实现", 1, "逐娃娃检查"), ("细节", 2, "k=0、负数、溢出")])

add("fun2-c", 2, "C", "青蛙怕黑", 3, 2.0, ["贪心", "扫描", "排序"],
    """（原题：Frogs Are Afraid at Night）

有一个 $n$ 列 $m$ 行的网格，恰好有 $n$ 只青蛙，每列一只。青蛙位置 $(x,y)$：$x$ 为列号，$y$ 为行号。

夜里青蛙会害怕。为了让它们安心，**相邻两列**的青蛙的 $y$ 坐标之差的绝对值不能超过 1。

所有青蛙都朝 $y$ 减小的方向：白天每次跳跃只能向前一格（$y$ 减 1），消耗 1 点体力。$y$ 坐标只能减小、不能增大。

求让所有青蛙在入夜前满足条件所需的**最小总体力**。""",
    """第一行两个整数 $n,m$（$1 \\le n \\le 2\\times10^5$，$1 \\le m \\le 10^9$）。
接下来 $n$ 行，每行两个整数 $x_i,y_i$（$1 \\le x_i \\le n$，$1 \\le y_i \\le m$）。
保证 $x_i$ 互不相同（每列恰好一只青蛙），输入顺序任意。""",
    "一行一个整数，表示最小总体力消耗。",
    "$1 \\le n \\le 2\\times10^5$，$1 \\le m \\le 10^9$。答案可达 $10^{14}$ 量级，需用 64 位整数。",
    [
        {"in": "3 5\n2 2\n1 1\n3 3", "out": "0"},
        {"in": "5 10\n4 10\n1 10\n3 1\n5 10\n2 10", "out": "30"},
    ],
    hints=[
        "按列排序后只关心 $y$ 序列；最终高度 $h_i\\le y_i$ 且相邻差 $\\le 1$，要让每个 $h_i$ 尽量大。",
        "从左到右 $h_i\\leftarrow\\min(h_i,h_{i-1}+1)$，再从右到左 $h_i\\leftarrow\\min(h_i,h_{i+1}+1)$。",
        "两遍扫描后 $h_i=\\min_j(y_j+|i-j|)$，正是每列可行的最大高度；答案为 $\\sum(y_i-h_i)$。",
    ],
    factors=[("知识点", 3, "两遍扫描、约束传播"), ("思维", 3, "最大可行高度的刻画"),
             ("实现", 2, "排序 + 两次循环"), ("细节", 2, "按列重排、long long")])

add("fun2-d", 2, "D", "Git 摸鱼聊天（改编）", 3, 1.0, ["构造", "字符串", "编码", "模拟"],
    """（原题：Slacking Off with Git）

Alice 和 Bob 想在上班时偷偷聊天：通过修改 Git 仓库里一个不重要的字符串传递消息，每次只能改少量字符。

原题是通信题（第一次运行 Alice 修改字符串，第二次运行 Bob 还原消息）。本地 OJ 采用**固定编码方案的单次运行改编版**：给定原串 $s$ 与消息 $x$，你按下述方案输出修改后的串 $t$（只扮演 Alice）。

**固定方案**（正式数据 $n=600,m=40,k=20$）：把 $s$ 分成 $m/2$ 组，每组 30 个字符；第 $g$ 组传递消息的第 $2g,2g+1$ 个字母。字母 `a..z` 对应 $0..25$，组内下标从 0 开始。设某组要传的两个整数为 $a,b\\in[0,25]$，至多修改该组一个位置：
- 若 $b>0$：把组内下标为 $a$ 的字符**循环增加** $b$；
- 若 $b=0$ 且 $a>0$：把组内下标为 26 的字符循环增加 $a$；
- 若 $a=b=0$：不修改。

「循环增加 $d$」指把字符 $c$ 改为 $(c+d)\\bmod 26$ 对应的字母；组内下标 27..29 不使用。每组至多改 1 个字符，共至多 $m/2\\le k$ 个。

（Bob 的解码：比较 $s,t$ 找到每组被改位置 $p$ 与增量 $d$；$p\\le 25$ 还原 $(p,d)$，$p=26$ 还原 $(d,0)$，无修改还原 $(0,0)$。）""",
    """第一行一个整数 $T$（$1 \\le T \\le 1000$）。
每组数据：第一行三个整数 $n,m,k$；第二行字符串 $s$（$|s|=n$）；第三行消息 $x$（$|x|=m$）。
所有字符串仅含小写英文字母。保证 $m$ 为偶数、$n=30\\times(m/2)$、$k\\ge m/2$。正式数据均为 $n=600,m=40,k=20$。""",
    "每组数据输出一行字符串 $t$：长度为 $n$，与 $s$ 至多 $k$ 个位置不同，且按固定方案编码了消息 $x$。",
    "$1 \\le T \\le 1000$；正式数据 $n=600,m=40,k=20$。",
    [{"in": "3\n30 2 1\nabcdefghijklmnopqrstuvwxyzabcd\nhi\n30 2 1\nzyxwvutsrqponmlkjihgfedcbaabcd\naa\n30 2 1\nabcdefghijklmnopqrstuvwxyzabcd\nba",
      "out": "abcdefgpijklmnopqrstuvwxyzabcd\nzyxwvutsrqponmlkjihgfedcbaabcd\nabcdefghijklmnopqrstuvwxyzbbcd"}],
    note="原题为两次运行的通信题：Alice 至多改 $k$ 个字符把 $s$ 变成 $t$，Bob 由 $(s,t)$ 还原 $x$；正式数据 $n=600,m=40,k=20$，样例参数不同且无需处理。本地改编版固定了官方题解的分组编码方案，只运行 Alice 一侧，输出唯一、可精确判题。原题样例展示的是另一种可行修改，故此处样例为改编方案下的新样例。",
    hints=[
        "每组 30 个字符传两个字母：一个字母当下标，另一个当增量。",
        "增量为 0 时借用下标 26 的字符传第一个字母；两个都是 0 就不改。",
        "循环增加用 `(c-'a'+d)%26+'a'`；注意组基址是 30*g。",
    ],
    factors=[("知识点", 2, "编码构造、取模"), ("思维", 3, "理解分组与三种情况"),
             ("实现", 3, "下标换算"), ("细节", 3, "b=0 分支、组基址")])

add("fun2-e", 2, "E", "沉思的小周", 5, 1.0, ["二分答案", "贪心", "排序", "调度"],
    """（原题：Pensive Xiao Zhou）

UESTC-XCPC 的小周想在第一次 ICPC 区域赛拿金牌。他计划训练 $n$ 天，选好了 $n$ 场过去的比赛，每天 VP 恰好一场。

比赛 $i$ 有两个参数 $a_i,b_i$：若在第 $j$ 天参加（$1\\le i,j\\le n$），当天的兴奋度为 $a_i+j\\cdot b_i$，只与所选比赛和天数有关。

太兴奋他就会在 A232 抱着肚子爆笑，暴露真实物种被 VegiCat 封禁，所以他必须保持「沉思」。最大单日兴奋度越高越难保持。

他可以任意安排比赛顺序，求**最大单日兴奋度的最小值**：

$$\\min_{p_1,\\dots,p_n}\\ \\max_{1\\le j\\le n}\\ (a_{p_j}+j\\cdot b_{p_j})$$

其中 $p$ 是 $1..n$ 的排列。答案可能为负。""",
    """第一行一个整数 $n$（$1 \\le n \\le 2\\times10^5$）。
接下来 $n$ 行，每行两个整数 $a_i,b_i$（$-10^9 \\le a_i,b_i \\le 10^9$）。""",
    "一行一个整数，表示最大单日兴奋度的最小可能值。",
    "$1 \\le n \\le 2\\times10^5$，$|a_i|,|b_i| \\le 10^9$。答案可能超过 32 位整数范围，请用 `long long`。",
    [
        {"in": "3\n8 1\n0 4\n3 -1", "out": "9"},
        {"in": "4\n0 3\n8 -1\n7 -1\n2 0", "out": "4"},
    ],
    hints=[
        "二分答案 $X$，判断能否让所有 $a_i+j\\,b_i\\le X$。",
        "固定 $X$ 后每场比赛可用天数是一个区间：$b_i>0$ 是前缀 $[1,\\lfloor(X-a_i)/b_i\\rfloor]$，$b_i<0$ 是后缀，$b_i=0$ 看 $a_i\\le X$。",
        "前缀任务按截止日升序放最前面的天、后缀任务按最早日降序放最后面的天，两段恰好不重叠；注意负数除法的取整方向。",
    ],
    factors=[("知识点", 4, "二分答案、区间调度"), ("思维", 5, "前缀/后缀可行性判定"),
             ("实现", 3, "取整方向、排序检查"), ("细节", 4, "负数、b=0、64 位边界")])

add("fun2-f", 2, "F", "神威", 6, 3.0, ["动态规划", "滑动窗口", "单调队列", "博弈模拟"],
    """（原题：Kamui）

玩家与机器人战斗 $n$ 个时刻（编号 $1..n$）。机器人初始血量 $m$，玩家总伤害达到 $m$ 即获胜。时刻 1 双方都能行动，玩家未处于虚化，神威已就绪。

**每个时刻** $i$ 依次发生三件事：
1. 玩家可以使用神威（立即生效）；
2. 机器人攻击玩家；
3. 玩家可以攻击机器人，造成 $a_i$ 点伤害。

**命中与冷却**：任一方在时刻 $j$ 命中后，双方进入 $t$ 个时刻的冷却：时刻 $j,j+1,\\dots,j+t-1$ 都不能行动，时刻 $j+t$ 恢复。只有机器人掉血，玩家被命中不掉血。

**神威（虚化）**：玩家只有在虚化中才能攻击。时刻 $i$ 使用神威后，时刻 $i..i+d-1$ 内玩家受保护：$d=k$（若 $p_i=0$，短虚化）或 $d=x$（若 $p_i=1$，长虚化）。保护期间机器人攻击落空、不产生冷却。每次使用最多攻击一次：
- 在时刻 $j$（$i\\le j\\le i+d-1$）攻击会**立即结束**本次虚化；
- 不攻击则虚化在时刻 $i+d-1$ 后结束，时刻 $i+d$ 起玩家恢复未虚化状态，若神威已就绪可再次使用。

无论是否攻击，使用都计数。

**神威冷却**：时刻 $i$ 使用后，时刻 $i+c$ 之前不能再次使用。

求在时刻 $n$ 前（含）使总伤害 $\\ge m$ 所需的**最少神威使用次数**；不可能则输出 `-1`。""",
    """第一行六个整数 $n,m,k,x,t,c$（$2 \\le n \\le 2000$，$1 \\le m \\le 10^{18}$，$1 \\le k < x \\le n$，$1 \\le c \\le t \\le n$）。
第二行 $n$ 个整数 $a_1,\\dots,a_n$（$0 \\le a_i \\le 10^9$），$a_i$ 为时刻 $i$ 攻击的伤害。
第三行一个长度为 $n$ 的 01 串 $p$，$p_i$ 表示时刻 $i$ 使用的神威类型。""",
    "一行一个整数：最少神威使用次数，无法获胜输出 `-1`。",
    "$2 \\le n \\le 2000$，$1 \\le m \\le 10^{18}$，$1 \\le k<x\\le n$，$1 \\le c\\le t\\le n$，$0 \\le a_i \\le 10^9$。",
    [
        {"in": "6 10 2 4 6 2\n1 1 1 1 1 10\n001000", "out": "2"},
        {"in": "5 6 1 5 5 5\n1 2 3 4 5\n10000", "out": "-1"},
        {"in": "3 10 1 2 2 2\n1 1 10\n000", "out": "1"},
    ],
    hints=[
        "定义 $dp_q(i)$：时刻 $i$ 双方可行动、神威已就绪时，至多用 $q$ 次神威到结束能造成的最大伤害。",
        "三种转移：不用神威被命中跳到 $i+t$；用神威并在 $[i,i+d-1]$ 内某时刻 $j$ 攻击，得 $a_j+dp_{q-1}(j+t)$；用神威不攻击跳到 $i+d$（$d<c$ 则 $i+d+t$）。",
        "攻击转移是定长滑动窗口最大值：$w_j=a_j+dp_{q-1}(j+t)$，用单调队列把单层做到 $O(n)$；答案是使 $dp_q(1)\\ge m$ 的最小 $q$。",
    ],
    factors=[("知识点", 5, "分层 DP、滑动窗口最大值"), ("思维", 6, "状态自洽性与三种转移"),
             ("实现", 5, "单调队列、层间滚动"), ("细节", 5, "d<c 分支、1e18 血量、-1 判定")])