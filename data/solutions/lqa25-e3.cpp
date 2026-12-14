// 例 25-3 工序最长工期与方案数（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 道工序段、m 条依赖边 u→v，边权 w 表示该段工期；一条完整工序链的总工期是沿途边权之和。
// 在拓扑序上做 DAG 最长路：dp[v] 为到 v 的最长工期，cnt[v] 为达到该最长工期的方案数。
// 更优时重置 cnt，相等时累加；方案数保证在 long long 范围内，故不取模，答案用 long long。
#include <bits/stdc++.h>
using namespace std;

struct Edge {
    int to;
    long long weight;
};

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;

    vector<vector<Edge>> graph(n + 1);
    vector<int> indeg(n + 1, 0);
    for (int i = 0; i < m; ++i) {
        int u, v;
        long long w;
        cin >> u >> v >> w;
        graph[u].push_back({v, w});
        ++indeg[v];
    }

    queue<int> q;
    vector<long long> dp(n + 1, 0);
    vector<long long> cnt(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) {
            q.push(i);
            cnt[i] = 1;  // 起点的空路径算一种方案
        }
    }

    while (!q.empty()) {
        int u = q.front();
        q.pop();
        for (const Edge& e : graph[u]) {
            int v = e.to;
            long long candidate = dp[u] + e.weight;
            if (candidate > dp[v]) {
                dp[v] = candidate;
                cnt[v] = cnt[u];  // 找到更优路径，方案数重置为该前驱的方案数
            } else if (candidate == dp[v]) {
                cnt[v] += cnt[u];  // 同样长的路径，方案数累加
            }
            --indeg[v];
            if (indeg[v] == 0) {
                q.push(v);
            }
        }
    }

    long long best = 0;
    long long ways = 0;
    for (int i = 1; i <= n; ++i) {
        if (dp[i] > best) {
            best = dp[i];
            ways = cnt[i];
        } else if (dp[i] == best) {
            ways += cnt[i];  // 多个终点同为最长工期时，方案数合并
        }
    }

    cout << best << " " << ways << "\n";
    return 0;
}
