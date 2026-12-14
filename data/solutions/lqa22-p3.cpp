// 练 22-3 P1197 [JSOI2008] 星球大战（外部洛谷模板题，非蓝桥杯真题）
// 删点难以维护，把 k 次摧毁倒序成“加点”：先在最终幸存点上建并查集，
// 再按摧毁顺序逆序把点加回并与幸存邻居合并；ans[i] 记录摧毁前 i 次后的连通块数，
// 最后按 ans[0..k] 正序输出（首行是初始图，其后每行对应一次打击之后）。
#include <bits/stdc++.h>
using namespace std;

vector<int> parent;
vector<int> sz;
vector<int> active;  // 1 表示该星球当前幸存
vector<vector<int>> graph;

int findRoot(int x) {
    if (parent[x] == x) {
        return x;
    }
    return parent[x] = findRoot(parent[x]);
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    graph.assign(n, vector<int>());
    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }

    int k;
    cin >> k;
    vector<int> destroyed(k);
    vector<int> removed(n, 0);
    for (int i = 0; i < k; ++i) {
        cin >> destroyed[i];
        removed[destroyed[i]] = 1;
    }

    parent.assign(n, 0);
    sz.assign(n, 1);
    for (int i = 0; i < n; ++i) {
        parent[i] = i;  // 星球编号为 0..n-1
    }
    active.assign(n, 0);
    int components = 0;
    for (int i = 0; i < n; ++i) {
        if (!removed[i]) {
            active[i] = 1;
            ++components;
        }
    }

    // 先把最终幸存点之间的边合并（每条无向边只处理一次）
    for (int u = 0; u < n; ++u) {
        if (!active[u]) {
            continue;
        }
        for (int v : graph[u]) {
            if (active[v] && u < v) {
                int ru = findRoot(u);
                int rv = findRoot(v);
                if (ru != rv) {
                    if (sz[ru] < sz[rv]) {
                        swap(ru, rv);
                    }
                    parent[rv] = ru;
                    sz[ru] += sz[rv];
                    --components;
                }
            }
        }
    }

    vector<int> ans(k + 1);
    ans[k] = components;  // 全部 k 次打击之后的状态
    for (int i = k - 1; i >= 0; --i) {
        int x = destroyed[i];
        active[x] = 1;
        ++components;  // 加回一个孤立点，连通块数先加一
        for (int v : graph[x]) {
            if (!active[v]) {
                continue;
            }
            int rx = findRoot(x);
            int rv = findRoot(v);
            if (rx != rv) {
                if (sz[rx] < sz[rv]) {
                    swap(rx, rv);
                }
                parent[rv] = rx;
                sz[rx] += sz[rv];
                --components;
            }
        }
        ans[i] = components;
    }

    for (int i = 0; i <= k; ++i) {
        cout << ans[i] << "\n";
    }
    return 0;
}
