# 附录 A　模板速查卡
> **这本附录是什么**　考前默写与复制用的模板库：A.1 到 A.10 是十类高频算法的最小可编译骨架（A.2 拆成前缀和与差分两张卡），A.11 是状态压缩 DP 的可运行最小例。正文讲“为什么这样写”，本附录给“直接照着写”。
>
> **怎么用**　先按题目量级在附录 B 估复杂度，再到本附录挑对应模板；复制后只改输入输出与数据类型，不要在考场上临时重写基础骨架。每个模板都标注了对应正文章，需要推导时回查。
>
> **下标约定**　本附录模板按各自算法习惯声明：数组、位掩码与 0-1 背包多用 0 基或容量下标；并查集、图论邻接表与最短路模板用 1 基点号。复制到具体题目后，按题面下标口径统一。
>
> **与正文的关系**　A.11 承接第 17 章子集枚举、第 19 章背包与第 20 章动态规划状态设计三次“给入口”的承诺，本卡给出可编译的最小实现；状态压缩 DP 在本书统一称“附录 A.11”。

如表 A-1 所示，十类基础模板（A.2 含前缀和与差分两张卡）加 A.11 状态压缩 DP，覆盖省赛高频骨架；每个模板都能独立编译，复制即可用。

表 A-1　附录 A 模板清单

| 编号 | 模板 | 对应正文 | 核心写法 | 常见复杂度 |
|---|---|---|---|---|
| A.1 | 二分查找 | 第 8 章 | 区间折半，lower_bound 口径 | O(log n) |
| A.2 | 前缀和 | 第 9 章 | 一维前缀和 O(1) 查区间和 | O(n + q) |
| A.2.1 | 差分 | 第 9 章 | 区间加 O(1)，末尾前缀还原 | O(n + q) |
| A.3 | 并查集 | 第 22 章 | 路径压缩加按秩合并 | 近似 O(α(n)) |
| A.4 | 堆优化 Dijkstra | 第 23 章 | 优先队列取最小，过期元素跳过 | O((n + m) log n) |
| A.5 | Kruskal | 第 24 章 | 边排序加并查集判环 | O(m log m) |
| A.6 | 0-1 背包一维 | 第 19 章 | 容量倒序更新 | O(nW) |
| A.7 | DFS 与 BFS | 第 17、18 章 | 递归深搜，队列广搜 | O(n + m) |
| A.8 | 快速幂 | 第 15 章 | 指数二进制拆半 | O(log exp) |
| A.9 | 埃氏筛 | 第 15 章 | 素数倍数标记 | O(n log log n) |
| A.10 | 组合数取模 | 第 16 章 | 阶乘加逆元 | O(n) 预处理、O(1) 查询 |
| A.11 | 状态压缩 DP | 第 17、19、20 章 | 位掩码枚举子集，dp[mask] 存状态 | O(2ⁿ) 或 O(n²2ⁿ) |

## A.1　二分查找（lower_bound）

适用场景：在升序数组中找第一个不小于目标值的位置，或把“答案是否可行”做成单调判定后二分答案。对应第 8 章《排序与二分》。

骨架代码如下，区间始终左闭右开 `[l, r)`，中点用 `l + (r - l) / 2` 避免 `l + r` 在答案二分场景溢出，命中条件写 `a[mid] >= x`。

```cpp
// 附录 A.1 二分查找模板：在升序数组中找第一个不小于 x 的位置（lower_bound）。
// 输入 n、x，随后 n 个升序整数；输出该位置的 0 基下标，x 大于所有元素时输出 n。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, x; cin >> n >> x;
    vector<int> a(n);
    for (int &v : a) cin >> v;
    int l = 0, r = n;
    while (l < r) { int mid = l + (r - l) / 2; if (a[mid] >= x) r = mid; else l = mid + 1; }
    cout << l << "\n";
    return 0;
}
```

复杂度为 O(log n)，每次把区间缩小一半。**注意**：二分前提是序列单调；数组无序时先排序，答案二分要求可行性随答案单调。

**一句话**：单调区间折半，左闭右开、中点用 `l + (r - l) / 2`，命中条件决定 lower_bound 还是 upper_bound。

## A.2　前缀和（区间和查询）

适用场景：多次询问静态数组的区间和，先做一次前缀和预处理，之后每个区间 O(1) 回答。对应第 9 章《前缀和与差分》。

骨架代码如下，`pre[i] = pre[i-1] + a[i]`，区间 `[l, r]` 的和是 `pre[r] - pre[l-1]`；本卡只做区间和查询，不做区间修改。

```cpp
// 附录 A.2 前缀和模板：一维前缀和回答静态区间和，复杂度预处理 O(n)、每次查询 O(1)。
// 输入 n，随后 n 个整数；再读 q 次查询 l r；每行输出区间 [l,r] 的和。
// 本模板只做区间和查询，不做区间修改；区间批量加减见附录 A.2.1 差分。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n; cin >> n;
    vector<long long> pre(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        long long x; cin >> x;
        pre[i] = pre[i - 1] + x;         // pre[i] = 前 i 个数之和
    }
    int q; cin >> q;
    while (q--) {
        int l, r; cin >> l >> r;
        cout << pre[r] - pre[l - 1] << "\n";
    }
    return 0;
}
```

复杂度为预处理 O(n)、每次查询 O(1)，整体 O(n + q)。**坑**：前缀和数组用 long long，避免区间和爆 int；1 基下标时令 `pre[0]=0`，区间左端点为 1 也能正确相减。

**一句话**：静态区间和先建前缀和，`pre[r] - pre[l-1]` 一次算出，本卡不负责区间修改。

## A.2.1　差分（区间加与末尾还原）

适用场景：多次对同一区间做整体加减，先在差分数组上做 O(1) 区间修改，全部操作结束后再用一次前缀和还原最终数组。对应第 9 章《前缀和与差分》。

骨架代码如下，区间加在 `diff[l] += v`、`diff[r+1] -= v`，还原时对 diff 求前缀和 `cur += diff[i]`，得到位置 i 的最终值；还原后任意单点值可直接 O(1) 读取。

```cpp
// 附录 A.2.1 差分模板：对区间 [l,r] 批量加 v，每次修改 O(1)，全部操作结束后一次前缀还原 O(n)。
// 输入 n，随后 n 个初始整数；再读 q 次操作 l r v（区间加 v）；末尾输出还原后的最终数组。
// 差分只负责“先批量加、最后统一还原”；若要在每次加后立即查区间和，需要更高级的数据结构，超出本书范围。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n; cin >> n;
    vector<long long> a(n + 2, 0), diff(n + 2, 0);
    for (int i = 1; i <= n; ++i) cin >> a[i];
    for (int i = 1; i <= n; ++i) diff[i] = a[i] - a[i - 1];
    int q; cin >> q;
    while (q--) {
        int l, r; long long v;
        cin >> l >> r >> v;
        diff[l] += v;                    // 区间左端点加 v
        diff[r + 1] -= v;                // 右端点后一位减 v，r+1 开到 n+1 防越界
    }
    long long cur = 0;
    for (int i = 1; i <= n; ++i) {
        cur += diff[i];                  // 对差分求前缀和，得到位置 i 的最终值
        if (i > 1) cout << " ";
        cout << cur;
    }
    cout << "\n";
    return 0;
}
```

复杂度为每次区间加 O(1)、末尾还原 O(n)，整体 O(n + q)。**坑**：差分右端点 `r+1` 要开到 n+1，否则越界；差分数组与还原值用 long long。**注意**：本卡只支持“先批量加、最后统一还原”，不支持每次加后立即查询区间和；那种交错的区间加加区间查需要更高级的数据结构，超出本书范围，不要在本卡硬凑。

**一句话**：区间加改差分两端，末尾一次前缀还原；交错的加查组合不在本卡范围。

## A.3　并查集

适用场景：维护若干集合的合并与判同，如连通块计数、 Kruskal 判环、等价类合并。对应第 22 章《并查集：连通的账本》，模板与练 22-1 的 P3367 一致。本卡是无权并查集，只做合并、判同与连通块计数；无权并查集见第 22 章，需要维护集合内权值或相对差值的带权并查集见第 22 章 22.4（find 路径压缩时要同时累加权值），不能直接照抄本卡。

骨架代码如下，`findRoot` 递归时做路径压缩，合并时按集合大小把小树挂到大树下。这里的“按集合大小”与代码注释里的“按秩合并”是同一件事的两种说法：本卡用 `sz` 记录集合大小，把小树挂到大树下；附录 A.5 的 Kruskal 模板用 `rankSize` 记录树高（两树等高时才加一），二者是两种等价的按秩合并写法，目的都是让小树挂大树、控制树高，任选一种即可。

```cpp
// 附录 A.3 并查集模板：路径压缩加按秩合并，支持合并与判同集合。
// 输入 n、m；随后 m 行 op x y：op=1 合并，op=2 查询是否同集合，是输出 Y 否则 N。
#include <bits/stdc++.h>
using namespace std;
vector<int> parent, sz;
int findRoot(int x) {
    if (parent[x] == x) return x;
    return parent[x] = findRoot(parent[x]);  // 路径压缩：直接挂到根
}
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, m; cin >> n >> m;
    parent.assign(n + 1, 0); sz.assign(n + 1, 1);
    for (int i = 1; i <= n; ++i) parent[i] = i;
    while (m--) {
        int op, x, y; cin >> op >> x >> y;
        if (op == 1) {
            int rx = findRoot(x), ry = findRoot(y);
            if (rx == ry) continue;
            if (sz[rx] < sz[ry]) swap(rx, ry);  // 按秩合并：小树挂大树
            parent[ry] = rx; sz[rx] += sz[ry];
        } else {
            cout << (findRoot(x) == findRoot(y) ? "Y" : "N") << "\n";
        }
    }
    return 0;
}
```

单次操作近似 O(α(n))，α 是反阿克曼函数，可视为常数。**为什么**：路径压缩让后续查找几乎直达根，按秩合并保证树高对数级，两者叠加是并查集近乎线性的原因。

**一句话**：find 先压缩再返回，union 先判同集合再按秩合并，顺序反了会退化。

## A.4　堆优化 Dijkstra

适用场景：非负权图的单源最短路，点多边多的稀疏图优先用堆优化。对应第 23 章《最短路：Dijkstra、Floyd、SPFA 的取舍》，算法骨架与练 23-3 的 P4779 标准版一致；不可达点按全书统一口径输出 2147483647（内部仍用足够大的无穷大做松弛，输出时再转换）。

骨架代码如下，邻接表存图，小根堆每次取当前距离最小的点；弹出的 `du != dist[u]` 是过期堆元素，必须跳过。

```cpp
// 附录 A.4 堆优化 Dijkstra 模板：非负权有向图单源最短路，弹出过期堆元素时跳过。
// 输入 n m s；随后 m 行 u v w；输出源点 s 到各点的最短距离，不可达输出 2147483647。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, m, s; cin >> n >> m >> s;
    vector<vector<pair<int, long long>>> g(n + 1);
    for (int i = 0; i < m; ++i) { int u, v; long long w; cin >> u >> v >> w; g[u].push_back({v, w}); }
    const long long INF = (1LL << 60);
    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long, int>, vector<pair<long long, int>>, greater<pair<long long, int>>> pq;
    dist[s] = 0; pq.push({0, s});
    while (!pq.empty()) {
        long long du = pq.top().first; int u = pq.top().second; pq.pop();
        if (du != dist[u]) continue;       // 堆中残留的旧距离，过期跳过
        for (const auto &e : g[u]) {
            int v = e.first; long long w = e.second;
            if (dist[u] + w < dist[v]) { dist[v] = dist[u] + w; pq.push({dist[v], v}); }
        }
    }
    for (int i = 1; i <= n; ++i) cout << (i > 1 ? " " : "") << (dist[i] == INF ? 2147483647LL : dist[i]);
    cout << "\n";
    return 0;
}
```

复杂度为 O((n + m) log n)。**注意**：Dijkstra 要求边权非负；存在负权边时改用第 23 章的 SPFA 或 Bellman-Ford，不能直接套本模板。

**一句话**：堆顶取最小、过期元素跳过、松弛成功才入堆，非负权是前提。

## A.5　Kruskal

适用场景：无向带权图求最小生成树，边数较多的稀疏图优先。对应第 24 章《最小生成树：Prim 与 Kruskal》，模板与例 24-1 一致。

骨架代码如下，所有边按权升序排序，逐条用并查集判环，选中 n−1 条边即停止；选不满说明图不连通。

```cpp
// 附录 A.5 Kruskal 模板：边按权升序，并用并查集判环，选满 n-1 条即最小生成树。
// 输入 n m；随后 m 行 u v w；输出最小生成树总权，图不连通时输出 -1。
#include <bits/stdc++.h>
using namespace std;
struct Edge { int u, v; long long w; };
struct Dsu {
    vector<int> parent, rankSize;
    explicit Dsu(int n) : parent(n + 1), rankSize(n + 1, 0) { for (int i = 0; i <= n; ++i) parent[i] = i; }
    int find(int x) { while (parent[x] != x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; }
    bool unite(int a, int b) {
        a = find(a); b = find(b);
        if (a == b) return false;
        if (rankSize[a] < rankSize[b]) swap(a, b);
        parent[b] = a; if (rankSize[a] == rankSize[b]) ++rankSize[a];
        return true;
    }
};
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, m; cin >> n >> m;
    vector<Edge> edges(m);
    for (Edge &e : edges) cin >> e.u >> e.v >> e.w;
    sort(edges.begin(), edges.end(), [](const Edge &a, const Edge &b) { return a.w < b.w; });
    Dsu dsu(n); long long total = 0; int chosen = 0;
    for (const Edge &e : edges) {
        if (dsu.unite(e.u, e.v)) { total += e.w; ++chosen; if (chosen == n - 1) break; }
    }
    cout << (chosen == n - 1 ? total : -1) << "\n";
    return 0;
}
```

排序复杂度 O(m log m)，并查集操作近似线性，整体 O(m log m)。**坑**：只排序不判环会选入成环边，边数超过 n−1，得到的不是树；判环唯一依据是 `find(u) == find(v)`。本卡并查集用 `rankSize` 记录树高（两树等高时才加一），与附录 A.3 用 `sz` 记录集合大小是两种等价的按秩合并写法，目的都是让小树挂大树，任选一种即可。

**一句话**：边排序、并查集判环、选满 n−1 条即停，不连通时返回 -1。

## A.6　0-1 背包一维

适用场景：每件物品至多取一次，给定容量求最大价值。对应第 19 章《背包问题全家桶》。

骨架代码如下，`dp[j]` 表示容量不超过 j 时的最大价值，容量从 W 倒序遍历，保证每件物品只被使用一次。

```cpp
// 附录 A.6 0-1 背包一维模板：容量 W，每件物品至多取一次，容量倒序更新。
// 输入 n W；随后 n 行 w v（重量、价值）；输出不超过 W 时的最大价值。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, W; cin >> n >> W;
    vector<long long> dp(W + 1, 0);
    for (int i = 0; i < n; ++i) {
        int w; long long v; cin >> w >> v;
        for (int j = W; j >= w; --j) dp[j] = max(dp[j], dp[j - w] + v);  // 倒序保证每件只用一次
    }
    cout << dp[W] << "\n";
    return 0;
}
```

复杂度为 O(nW)，空间 O(W)。**坑**：倒序是 0-1 背包的关键；若改成正序，同一件物品会被重复选取，变成完全背包。

**一句话**：0-1 背包容量倒序，完全背包容量正序，遍历方向决定物品能否重复。

## A.7　DFS 与 BFS

适用场景：图或网格上的遍历、连通块、可达性与最短步数。DFS 对应第 17 章《DFS 与回溯》，BFS 对应第 18 章《BFS 与网格最短路》。

骨架代码如下，邻接表存无向图，DFS 递归访问，BFS 用队列按层扩展；访问标记 `vis` 防止重复入队。

```cpp
// 附录 A.7 DFS/BFS 模板：邻接表存无向图，DFS 递归遍历，BFS 用队列按层扩展。
// 输入 n m s；随后 m 行 u v 建无向边；输出从 s 出发 DFS 与 BFS 的访问顺序。
#include <bits/stdc++.h>
using namespace std;
vector<vector<int>> g;
vector<int> vis;
void dfs(int u) {
    vis[u] = 1; cout << u << " ";
    for (int v : g[u]) if (!vis[v]) dfs(v);
}
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, m, s; cin >> n >> m >> s;
    g.assign(n + 1, {});
    for (int i = 0; i < m; ++i) { int u, v; cin >> u >> v; g[u].push_back(v); g[v].push_back(u); }
    vis.assign(n + 1, 0); dfs(s); cout << "\n";
    fill(vis.begin(), vis.end(), 0);
    queue<int> q; q.push(s); vis[s] = 1;
    while (!q.empty()) {
        int u = q.front(); q.pop(); cout << u << " ";
        for (int v : g[u]) if (!vis[v]) { vis[v] = 1; q.push(v); }
    }
    cout << "\n";
    return 0;
}
```

两者时间复杂度都是 O(n + m)，空间 O(n + m)。**注意**：BFS 在无权图上首次到达即最短距离；DFS 适合回溯与枚举，不保证最短路径。递归 DFS 的深度受调用栈限制，极长链或超大 n 可能栈溢出，此时改用迭代 DFS 或 BFS（与第 21 章同口径）。

**一句话**：DFS 一条路走到黑再回溯，BFS 逐层扩展，无权最短路用 BFS。

## A.8　快速幂

适用场景：求 `base^exp mod mod`，指数很大时把乘法次数降到对数级。对应第 15 章《数论基础》。

骨架代码如下，指数为奇数时先乘一次底数，随后底数平方、指数右移一位。

```cpp
// 附录 A.8 快速幂模板：求 base^exp mod MOD，指数二进制拆半，复杂度 O(log exp)。
// 输入 base exp mod；输出 base 的 exp 次方对 mod 取模的结果。
// 约定 mod>0、exp>=0；负底数先归一化到 [0,mod)，负模数不在支持域。
#include <bits/stdc++.h>
using namespace std;
long long fastPow(long long base, long long exp, long long mod) {
    long long result = 1 % mod;
    base = (base % mod + mod) % mod;   // 负底数也归一到 [0,mod)，约定 mod>0
    while (exp > 0) {
        if (exp & 1) result = result * base % mod;
        base = base * base % mod;
        exp >>= 1;
    }
    return result;
}
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    long long base, exp, mod; cin >> base >> exp >> mod;
    cout << fastPow(base, exp, mod) << "\n";
    return 0;
}
```

复杂度为 O(log exp)。**坑**：乘法前先取模，`base * base` 用 long long 承接，避免爆 int；指数为 0 时结果为 1。本模板约定 `mod > 0`、`exp >= 0`，负底数先经 `(base % mod + mod) % mod` 归一化到 `[0, mod)`，负模数不在支持域。

**一句话**：指数二进制拆半，每轮平方取模，奇数位补乘一次。

## A.9　埃氏筛

适用场景：预处理 1 到 n 内的全部素数，供质因数分解或素数计数使用。对应第 15 章《数论基础》。

骨架代码如下，从 2 开始，把每个素数的倍数标记为合数；内层从 `i*i` 起标，更小的倍数已被之前的素数标记。

```cpp
// 附录 A.9 埃氏筛模板：求 1..n 内全部素数，复杂度 O(n log log n)。
// 输入 n；第一行输出素数个数，第二行输出全部素数。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n; cin >> n;
    if (n < 2) { cout << 0 << "\n\n"; return 0; }   // n=0/1 无素数，输出个数行与空素数行
    vector<bool> isPrime(n + 1, true);
    isPrime[0] = isPrime[1] = false;
    for (int i = 2; 1LL * i * i <= n; ++i) {
        if (!isPrime[i]) continue;
        for (long long j = 1LL * i * i; j <= n; j += i) isPrime[(int)j] = false;
    }
    int cnt = 0;
    for (int i = 2; i <= n; ++i) if (isPrime[i]) ++cnt;
    cout << cnt << "\n";
    for (int i = 2; i <= n; ++i) if (isPrime[i]) cout << i << " ";
    cout << "\n";
    return 0;
}
```

复杂度为 O(n log log n)，空间 O(n)。n 小于 2 时没有质数，应先处理这个边界。

### 补充练习　市集摊位与 0-1 背包

> 原创·仿真题｜模拟赋分 8 分｜时限（仿真）1 s｜内存（仿真）256 MB

**题目描述**

社区市集有 n 个摊位，第 i 个摊位占地 w[i] 平方米、能带来 v[i] 点热闹值。广场总面积上限为 W 平方米，每个摊位至多选择一次。请选出若干摊位，使总占地面积不超过 W，且总热闹值最大。

**输入格式**

第一行两个整数 n、W；接下来 n 行，每行两个整数 w[i]、v[i]，分别表示第 i 个摊位的占地面积与热闹值。

**输出格式**

一行一个整数，表示不超过总面积上限时能获得的最大热闹值。

**数据范围与约定**

1 ≤ n ≤ 20，1 ≤ W ≤ 100，1 ≤ w[i] ≤ 10，1 ≤ v[i] ≤ 20；答案用 long long 承接。

```text:样例输入 1
4 10
3 5
4 6
5 8
2 3
```

```text:样例输出 1
16
```

**样例说明**

选摊位 1、3、4 时占地 3+5+2=10，热闹值 5+8+3=16；其余不超面积的组合热闹值均不超过 16，程序输出 16。

参考解用位掩码枚举全部子集，`dp[mask]` 表示集合 mask 内摊位的热闹值之和，先用去掉最低位的方式递推每个集合的重量与价值，再枚举全部非空子集取可行最优。

```cpp {.code-long}
// 附例 A.11-1 社区市集选摊位（原创·仿真例题，模拟赋分 8 分，时限（仿真）1 s，内存（仿真）256 MB）
// n 个摊位各占面积 w[i]、带来热闹值 v[i]，广场总面积上限 W；选若干摊位使总面积不超过 W 且总热闹值最大。
// 下标约定：摊位编号 0 到 n-1（位掩码天然 0 基）；dp[mask] 表示集合 mask 内摊位的热闹值之和。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);          // 解绑 C 与 C++ 标准流，减少混用开销
    cin.tie(nullptr);                     // 解绑 cin 与 cout，减少每次输入前的刷新
    int n, W;
    cin >> n >> W;
    vector<int> w(n), v(n);
    for (int i = 0; i < n; ++i) cin >> w[i] >> v[i];

    int total = 1 << n;
    vector<long long> sumW(total, 0), dp(total, 0);
    for (int mask = 1; mask < total; ++mask) {
        int bit = __builtin_ctz(mask);    // 最低位的 1 对应摊位下标
        int pre = mask & (mask - 1);      // 去掉最低位后的集合
        sumW[mask] = sumW[pre] + w[bit];
        dp[mask] = dp[pre] + v[bit];      // dp[mask]：集合 mask 的热闹值之和
    }

    long long ans = 0;   // ans=0 即空集（不选任何摊位）的价值，等价于枚举到 s=0
    int full = total - 1;
    for (int s = full; s; s = (s - 1) & full) {   // 枚举 full 的所有非空子集（含 full，不含 0）
        if (sumW[s] <= W) ans = max(ans, dp[s]);
    }
    cout << ans << "\n";
    return 0;
}
```

复杂度为 O(2ⁿ) 时间、O(2ⁿ) 空间；n=20 时约 10⁶ 个掩码，可在 1 秒内完成。

**子集枚举标准式**：`for (int s = mask; s; s = (s - 1) & mask)` 依次枚举 mask 的所有非空子集，包含 mask 自身、不含 0。`s = (s - 1) & mask` 保证跳到下一个子集，不能写成 `s--`，因为整数递减枚举的是数值连续区间，不是位掩码的子集。以 mask=1011B 为例，依次得到 1011、1010、1001、1000、0011、0010、0001。

**dp[mask] 状态设计**：单维 `dp[mask]` 表示集合 mask 上的某个量，本例如子集价值和；递推时取最低位对应的元素 i，令 `pre = mask & (mask - 1)`，则 `dp[mask] = dp[pre] + v[i]`。若问题需要记录“最后一个元素”或路径顺序，例如旅行商问题，就扩展为二维 `dp[mask][i]`，表示已访问集合 mask 且最后停在 i 的最优值，转移枚举下一个点，复杂度为 O(n²2ⁿ)。

**注意**：位掩码下标从 0 开始，第 i 位对应第 i 个元素；`1 << n` 在 n 接近 31 时要用 `1LL << n`，本卡 n ≤ 20 不受影响。状态压缩只适合 n 很小的题，n 较大时应回到背包、贪心或其他多项式算法。

**一句话**：掩码表示子集，`dp[mask]` 存集合最优值，子集枚举用 `(s-1) & mask` 跳转，需要末位信息再升二维。
