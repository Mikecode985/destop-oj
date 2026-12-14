// 练 25-3 P1347 [ECNA 2001] 排序（外部洛谷模板题，非蓝桥杯真题；时限、内存以洛谷题面为准）
// 第一行 n、m；接下来 m 行形如 A<B，表示 A 必须排在 B 前面。
// 逐条加入关系并在当前图上跑拓扑：出队不足 n 为矛盾；每步恰有一个入度为 0 的点且全部出队为唯一顺序；
// 全部关系读完仍不唯一则无法确定。矛盾优先于不确定。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;

    bool edge[26][26] = {};
    int indeg[26] = {};

    for (int rel = 1; rel <= m; ++rel) {
        char a, op, b;
        cin >> a >> op >> b;
        int u = a - 'A';
        int v = b - 'A';
        if (!edge[u][v]) {  // 重复关系只计一次入度
            edge[u][v] = true;
            ++indeg[v];
        }

        int deg[26];
        for (int i = 0; i < n; ++i) {
            deg[i] = indeg[i];
        }
        queue<int> q;
        for (int i = 0; i < n; ++i) {
            if (deg[i] == 0) {
                q.push(i);
            }
        }

        vector<int> order;
        bool unique = true;
        int processed = 0;
        while (!q.empty()) {
            if (q.size() > 1) {
                unique = false;  // 当前有多个可开工点，顺序不唯一
            }
            int x = q.front();
            q.pop();
            order.push_back(x);
            ++processed;
            for (int y = 0; y < n; ++y) {
                if (edge[x][y]) {
                    --deg[y];
                    if (deg[y] == 0) {
                        q.push(y);
                    }
                }
            }
        }

        if (processed < n) {
            cout << "Inconsistency found after " << rel << " relations.\n";
            return 0;
        }

        if (unique) {
            cout << "Sorted sequence determined after " << rel << " relations: ";
            for (int i = 0; i < n; ++i) {
                cout << char('A' + order[i]);
            }
            cout << ".\n";
            return 0;
        }
    }

    cout << "Sorted sequence cannot be determined.\n";
    return 0;
}
