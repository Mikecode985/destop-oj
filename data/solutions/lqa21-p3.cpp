// 练 21-3 医院设置（洛谷 P1364，外部模板题，非蓝桥杯真题；时限 1 s、内存 125 MB）
// n 个结点的二叉树，第 i 行 w u v 给出居民人口与左右链接（0 表示无链接）。
// 在某个结点建医院，使所有居民走的路程之和最小；相邻结点距离为 1。
// n≤100，对每个候选结点做一次 BFS 求距离，累加 w_i*dist_i 后取最小。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<long long> population(n + 1, 0);
    vector<vector<int>> graph(n + 1);
    for (int i = 1; i <= n; ++i) {
        int left, right;
        cin >> population[i] >> left >> right;
        if (left != 0) {
            graph[i].push_back(left);
            graph[left].push_back(i);
        }
        if (right != 0) {
            graph[i].push_back(right);
            graph[right].push_back(i);
        }
    }

    long long answer = LLONG_MAX;
    for (int hospital = 1; hospital <= n; ++hospital) {
        vector<int> dist(n + 1, -1);
        queue<int> q;
        dist[hospital] = 0;
        q.push(hospital);
        while (!q.empty()) {
            int u = q.front();
            q.pop();
            for (int v : graph[u]) {
                if (dist[v] == -1) {
                    dist[v] = dist[u] + 1;
                    q.push(v);
                }
            }
        }

        long long total = 0;
        for (int i = 1; i <= n; ++i) {
            total += population[i] * dist[i];
        }
        answer = min(answer, total);
    }

    cout << answer << "\n";
    return 0;
}
