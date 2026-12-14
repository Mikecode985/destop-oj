// 练 26-3 扫地机器人（第 16 届（2025）蓝桥杯软件赛 C/C++ 大学 A 组 试题 H，真题）
// n 个点 n 条边的连通无向图（基环树），t_i=1 表示该结点需要清扫；任选起点出发，
// 每条边至多经过一次，求一条边不重复的行走路线最多能清扫多少个待清扫结点。
// 骗分分支：从每个起点做 DFS，用 usedEdge 标记已走边、seen 标记本次路线已清扫结点，
// 枚举所有边不重复的路线并累计 t 值；该实现只保证小规模数据点，n 更大时正解为
// 基环树加欧拉路径进阶，本章不展开。
#include <bits/stdc++.h>
using namespace std;

int n;
vector<int> mark;
vector<vector<pair<int, int> > > graph;  // 每项为 (邻居, 边编号)
vector<char> usedEdge;
vector<char> seenNode;
int bestAnswer;

void dfs(int u, int gained) {
    bestAnswer = max(bestAnswer, gained);
    for (size_t i = 0; i < graph[u].size(); ++i) {
        int v = graph[u][i].first;
        int edgeId = graph[u][i].second;
        if (usedEdge[edgeId]) {
            continue;
        }
        usedEdge[edgeId] = 1;
        int added = 0;
        if (!seenNode[v]) {
            seenNode[v] = 1;
            added = mark[v];
        }
        dfs(v, gained + added);
        if (added) {
            seenNode[v] = 0;
        }
        usedEdge[edgeId] = 0;
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> n;
    mark.assign(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        cin >> mark[i];
    }
    graph.assign(n + 1, {});
    for (int e = 0; e < n; ++e) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back({v, e});
        graph[v].push_back({u, e});
    }

    bestAnswer = 0;
    usedEdge.assign(n, 0);
    seenNode.assign(n + 1, 0);
    for (int start = 1; start <= n; ++start) {
        fill(seenNode.begin(), seenNode.end(), 0);
        seenNode[start] = 1;
        dfs(start, mark[start]);
    }
    cout << bestAnswer << "\n";
    return 0;
}
