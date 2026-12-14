// 练 21-4 团建（第 15 届（2024）蓝桥杯软件赛 C/C++ 大学 A 组 试题 D，真题；洛谷 P10388）
// 两棵树各从根 1 走到某个叶结点，路径权值序列的最长公共前缀即得分。
// 同一结点的孩子权值互不相同，因此在已匹配的一对结点 (u,v) 上，可按权值在第二棵树中
// 唯一找到对应孩子，再同步向下 DFS；f(u,v) 表示含当前这一对在内的最长公共前缀长度。
// 注：n、m 可达 2e5，递归深度等于树高，极端链上可能爆栈（默认栈约 8MB）；深链可改显式栈或加大栈，不要指望默认栈；本章对拍用小规模树。
#include <bits/stdc++.h>
using namespace std;

int n, m;
vector<long long> weight1, weight2;
vector<vector<int>> graph1, graph2;
vector<vector<int>> child1, child2;
vector<unordered_map<long long, int>> kidByWeight2;

void buildRoot(int nodeCount, const vector<vector<int>>& graph,
               vector<int>& parent, vector<vector<int>>& child) {
    parent.assign(nodeCount + 1, 0);
    child.assign(nodeCount + 1, {});
    queue<int> q;
    q.push(1);
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : graph[u]) {
            if (v == parent[u]) {
                continue;
            }
            parent[v] = u;
            child[u].push_back(v);
            q.push(v);
        }
    }
}

int solvePair(int u, int v) {
    int best = 1;  // u、v 权值已匹配，当前这一对至少贡献 1
    for (int x : child1[u]) {
        auto it = kidByWeight2[v].find(weight1[x]);
        if (it != kidByWeight2[v].end()) {
            int y = it->second;
            best = max(best, 1 + solvePair(x, y));
        }
    }
    return best;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n >> m;
    weight1.assign(n + 1, 0);
    weight2.assign(m + 1, 0);
    for (int i = 1; i <= n; ++i) {
        cin >> weight1[i];
    }
    for (int i = 1; i <= m; ++i) {
        cin >> weight2[i];
    }

    graph1.assign(n + 1, {});
    graph2.assign(m + 1, {});
    for (int i = 1; i < n; ++i) {
        int u, v;
        cin >> u >> v;
        graph1[u].push_back(v);
        graph1[v].push_back(u);
    }
    for (int i = 1; i < m; ++i) {
        int p, q;
        cin >> p >> q;
        graph2[p].push_back(q);
        graph2[q].push_back(p);
    }

    vector<int> parent1, parent2;
    buildRoot(n, graph1, parent1, child1);
    buildRoot(m, graph2, parent2, child2);

    kidByWeight2.assign(m + 1, {});
    for (int v = 2; v <= m; ++v) {
        kidByWeight2[parent2[v]][weight2[v]] = v;
    }

    int answer = (weight1[1] == weight2[1]) ? solvePair(1, 1) : 0;
    cout << answer << "\n";
    return 0;
}
