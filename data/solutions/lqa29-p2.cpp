// 练 29-2：洛谷 P4779【模板】单源最短路径（标准版）（外部洛谷模板题，非蓝桥杯真题）。
// 堆优化 Dijkstra，边权非负；输出源点 s 到各点的最短距离，不可达输出 2147483647。
// 与附录 A.4 同一套小根堆与过期堆元素跳过写法，内部用 long long 防止距离累加溢出。
#include <bits/stdc++.h>
using namespace std;

const long long INF = (1LL << 60);

struct Edge {
    int to;
    long long weight;
};

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, source;
    cin >> n >> m >> source;
    vector<vector<Edge>> graph(n + 1);
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        graph[u].push_back({v, w});
    }

    vector<long long> dist(n + 1, INF);
    priority_queue<pair<long long, int>,
                   vector<pair<long long, int>>,
                   greater<pair<long long, int>>> heap;
    dist[source] = 0;
    heap.push({0, source});

    while (!heap.empty()) {
        pair<long long, int> current = heap.top();
        heap.pop();
        long long distance = current.first;
        int u = current.second;
        if (distance != dist[u]) {
            continue;
        }
        for (size_t i = 0; i < graph[u].size(); ++i) {
            const Edge &edge = graph[u][i];
            if (dist[edge.to] > distance + edge.weight) {
                dist[edge.to] = distance + edge.weight;
                heap.push({dist[edge.to], edge.to});
            }
        }
    }

    for (int i = 1; i <= n; ++i) {
        if (i > 1) {
            cout << " ";
        }
        if (dist[i] == INF) {
            cout << 2147483647;
        } else {
            cout << dist[i];
        }
    }
    cout << "\n";
    return 0;
}
