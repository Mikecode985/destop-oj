// 例 21-3 站点值守：树形 DP 选/不选（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 个站点构成一棵树，每个站点有一个值守权重 w_i；相邻父子站点不能同时安排值守，
// 求在不冲突的前提下权重和最大的安排。dp[u][0] 表示不选 u、dp[u][1] 表示选 u 时子树最优。
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> graph;
vector<long long> weight;
vector<long long> dp0;  // 不选当前节点
vector<long long> dp1;  // 选当前节点

void dfs(int u, int parent) {
    dp0[u] = 0;
    dp1[u] = weight[u];
    for (int v : graph[u]) {
        if (v == parent) {
            continue;
        }
        dfs(v, u);
        dp0[u] += max(dp0[v], dp1[v]);  // 不选 u，孩子可选可不选，取较大者
        dp1[u] += dp0[v];               // 选 u，则所有直接孩子都不能选
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n;
    weight.assign(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        cin >> weight[i];
    }
    graph.assign(n + 1, {});
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }

    dp0.assign(n + 1, 0);
    dp1.assign(n + 1, 0);
    dfs(1, 0);

    cout << max(dp0[1], dp1[1]) << "\n";
    return 0;
}
