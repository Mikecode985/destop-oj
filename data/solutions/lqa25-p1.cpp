// 练 25-1 P1113 [USACO02FEB] 杂务（外部洛谷模板题，非蓝桥杯真题；时限、内存以洛谷题面为准）
// 第一行 n；接下来 n 行，每行：工作序号、完成时间 len、若干前驱工作序号，以 0 结束。
// 前驱必须先完成，任务 v 的最早完工时间 = max(前驱最早完工 + len[v])，本质是 DAG 最长路。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;

    vector<vector<int>> graph(n + 1);
    vector<int> indeg(n + 1, 0);
    vector<long long> duration(n + 1, 0);

    for (int i = 0; i < n; ++i) {
        int id;
        long long len;
        cin >> id >> len;
        duration[id] = len;
        int pre;
        while (cin >> pre && pre != 0) {
            graph[pre].push_back(id);  // 前驱 pre → 当前任务 id
            ++indeg[id];
        }
    }

    queue<int> q;
    vector<long long> earliest(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        if (indeg[i] == 0) {
            q.push(i);
            earliest[i] = duration[i];  // 没有前驱，最早完工就是自身工期
        }
    }

    long long answer = 0;
    while (!q.empty()) {
        int u = q.front();
        q.pop();
        answer = max(answer, earliest[u]);
        for (int v : graph[u]) {
            earliest[v] = max(earliest[v], earliest[u] + duration[v]);
            --indeg[v];
            if (indeg[v] == 0) {
                q.push(v);
            }
        }
    }

    cout << answer << "\n";
    return 0;
}
