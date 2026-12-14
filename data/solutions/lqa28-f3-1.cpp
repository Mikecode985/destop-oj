// 卷三填空 28-3-1（原创·仿真，5 分）：无向图连通分量个数。7 个顶点、5 条无向边，
// 用 DFS 遍历邻接表，每访问一个尚未访问的顶点就新增一个连通分量。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    const int n = 7;
    vector<vector<int>> graph(n + 1);
    int edges[5][2] = {{1, 2}, {2, 3}, {4, 5}, {5, 6}, {6, 4}};
    for (int i = 0; i < 5; ++i) {
        int u = edges[i][0];
        int v = edges[i][1];
        graph[u].push_back(v);
        graph[v].push_back(u);
    }
    vector<int> visited(n + 1, 0);
    int components = 0;
    function<void(int)> dfs = [&](int u) {
        visited[u] = 1;
        for (int v : graph[u]) {
            if (!visited[v]) {
                dfs(v);
            }
        }
    };
    for (int i = 1; i <= n; ++i) {
        if (!visited[i]) {
            ++components;
            dfs(i);
        }
    }
    cout << components << "\n";
    return 0;
}
