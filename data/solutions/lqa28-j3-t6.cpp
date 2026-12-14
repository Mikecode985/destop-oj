// 卷三 T6（原创·仿真，模拟赋分 20 分）：有向无环图的拓扑排序。
// Kahn 算法：每次取出入度为 0 且编号最小的顶点（小根堆），删除它的出边，
// 直到所有顶点都被输出；题目保证图中无环。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    vector<vector<int>> graph(n + 1);
    vector<int> indegree(n + 1, 0);
    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        ++indegree[v];
    }
    priority_queue<int, vector<int>, greater<int>> pq;
    for (int i = 1; i <= n; ++i) {
        if (indegree[i] == 0) {
            pq.push(i);
        }
    }
    vector<int> order;
    while (!pq.empty()) {
        int u = pq.top();
        pq.pop();
        order.push_back(u);
        for (int v : graph[u]) {
            --indegree[v];
            if (indegree[v] == 0) {
                pq.push(v);
            }
        }
    }
    for (int i = 0; i < (int)order.size(); ++i) {
        if (i > 0) {
            cout << " ";
        }
        cout << order[i];
    }
    cout << "\n";
    return 0;
}
