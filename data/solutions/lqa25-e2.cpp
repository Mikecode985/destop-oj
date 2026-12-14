// 例 25-2 字典序最小的工序顺序（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 输入同例 25-1：n 道工序、m 条依赖 u→v。普通队列只给任意合法序，
// 本题要求字典序最小，把队列换成小根堆，每一步在当前入度为 0 的点里取编号最小者。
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
        ++indeg[v];
    }

    priority_queue<int, vector<int>, greater<int>> pq;  // 小根堆，编号小的先出
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) {
            pq.push(i);
        }
    }

    vector<int> order;
    while (!pq.empty()) {
        int u = pq.top();
        pq.pop();
        order.push_back(u);
        for (int v : graph[u]) {
            --indeg[v];
            if (indeg[v] == 0) {
                pq.push(v);
            }
        }
    }

    if ((int)order.size() < n) {
        cout << "CYCLE\n";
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
