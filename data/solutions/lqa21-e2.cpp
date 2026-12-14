// 例 21-2 线路最远两站：树的直径（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 一张 n 个站点、n-1 条无向线路的线网是一棵树，求任意两站之间最多经过多少条边（树的直径）。
// 两次 DFS：先从任意点 1 找到最远点 A，再从 A 找到最远点 B，A 到 B 的距离就是直径。
#include <bits/stdc++.h>
using namespace std;

int n;
vector<vector<int>> graph;
int farNode;
int maxDist;

void dfs(int u, int parent, int dist) {
    if (dist > maxDist) {
        maxDist = dist;
        farNode = u;
    }
    for (int v : graph[u]) {
        if (v == parent) {
            continue;  // 父节点是回边，不能再走回去
        }
        dfs(v, u, dist + 1);
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n;
    graph.assign(n + 1, {});
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        graph[v].push_back(u);
    }

    maxDist = -1;
    dfs(1, 0, 0);
    int a = farNode;

    maxDist = -1;  // 第二次 DFS 前必须重置距离与最远点
    dfs(a, 0, 0);

    cout << maxDist << "\n";
    return 0;
}
