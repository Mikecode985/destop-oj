// 卷四 T2（原创·仿真，模拟赋分 10 分）：树上最大点权独立集。相邻节点不能同时选取，
// 求所选节点权值之和的最大值。dp0[u] 表示不选 u，dp1[u] 表示选 u；用迭代后序避免深递归。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> weight(n + 1);
    for (int i = 1; i <= n; ++i) {
        cin >> weight[i];
    }
    vector<vector<int>> graph(n + 1);
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    vector<int> parent(n + 1, 0);
    vector<int> order;
    order.reserve(n);
    vector<int> stackNodes;
    stackNodes.push_back(1);
    while (!stackNodes.empty()) {
        int u = stackNodes.back();
        stackNodes.pop_back();
        order.push_back(u);
        for (int v : graph[u]) {
            if (v != parent[u]) {
                parent[v] = u;
                stackNodes.push_back(v);
            }
        }
    }
    vector<long long> dp0(n + 1, 0);
    vector<long long> dp1(n + 1, 0);
    for (int idx = n - 1; idx >= 0; --idx) {
        int u = order[idx];
        dp1[u] = weight[u];
        for (int v : graph[u]) {
            if (parent[v] == u) {
                dp0[u] += max(dp0[v], dp1[v]);
                dp1[u] += dp0[v];
            }
        }
    }
    cout << max(dp0[1], dp1[1]) << "\n";
    return 0;
}
