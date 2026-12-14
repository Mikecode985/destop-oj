// 例 25-1 施工工序依赖：拓扑排序（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 道工序、m 条依赖关系；u v 表示工序 u 必须在工序 v 之前完成（有向边 u→v）。
// 用入度队列 Kahn 求一个合法开工顺序；输入保证无环，若出队点数不足 n 则输出 CYCLE 作防御。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;

    vector<vector<int>> graph(n + 1);
    vector<int> indeg(n + 1, 0);
    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        graph[u].push_back(v);
        ++indeg[v];  // 边 u→v 的入度加在后继 v 上
    }

    queue<int> q;
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) {
            q.push(i);  // 没有前置工序的点先入队
        }
    }

    vector<int> order;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        order.push_back(u);
        for (int v : graph[u]) {
            --indeg[v];  // 删去 u→v，后继入度减一
            if (indeg[v] == 0) {
                q.push(v);
            }
        }
    }

    if ((int)order.size() < n) {
        cout << "CYCLE\n";  // 出队点数不足，剩余点在有向环上
        return 0;
    }

    for (int i = 0; i < n; ++i) {
        if (i > 0) {
            cout << " ";
        }
        cout << order[i];
    }
    cout << "\n";
    return 0;
}
