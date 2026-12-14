// 练 25-2 P4017 最大食物链计数（外部洛谷模板题，非蓝桥杯真题；时限、内存以洛谷题面为准）
// 第一行 n、m；接下来 m 行 A B，表示被吃的生物 A 被吃 A 的生物 B 捕食（边 A→B）。
// 生产者入度为 0，顶级消费者出度为 0；按拓扑序把方案数沿边累加，答案对 80112002 取模。
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 80112002;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;

    vector<vector<int>> graph(n + 1);
    vector<int> indeg(n + 1, 0);
    vector<int> outdeg(n + 1, 0);

    for (int i = 0; i < m; ++i) {
        int a, b;
        cin >> a >> b;
        graph[a].push_back(b);
        ++indeg[b];
        ++outdeg[a];
    }

    queue<int> q;
    vector<long long> ways(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) {
            q.push(i);
            ways[i] = 1;  // 每个生产者是一条食物链的起点
        }
    }

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (int v : graph[u]) {
            ways[v] = (ways[v] + ways[u]) % MOD;
            --indeg[v];
            if (indeg[v] == 0) {
                q.push(v);
            }
        }
    }

    long long answer = 0;
    for (int i = 1; i <= n; ++i) {
        if (outdeg[i] == 0) {
            answer = (answer + ways[i]) % MOD;  // 顶级消费者处汇总
        }
    }

    cout << answer << "\n";
    return 0;
}
