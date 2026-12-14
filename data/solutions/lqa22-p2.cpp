// 练 22-2 P1551 亲戚（外部洛谷模板题，非蓝桥杯真题）
// 第一行 n、m、p；m 对亲戚关系先合并，p 次询问输出 Yes/No。
#include <bits/stdc++.h>
using namespace std;

vector<int> parent;
vector<int> sz;

int findRoot(int x) {
    if (parent[x] == x) {
        return x;
    }
    return parent[x] = findRoot(parent[x]);
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m, p;
    cin >> n >> m >> p;
    parent.assign(n + 1, 0);
    sz.assign(n + 1, 1);
    for (int i = 1; i <= n; ++i) {
        parent[i] = i;
    }

    for (int i = 0; i < m; ++i) {
        int x, y;
        cin >> x >> y;
        int rx = findRoot(x);
        int ry = findRoot(y);
        if (rx == ry) {
            continue;
        }
        if (sz[rx] < sz[ry]) {
            swap(rx, ry);
        }
        parent[ry] = rx;
        sz[rx] += sz[ry];
    }

    for (int i = 0; i < p; ++i) {
        int x, y;
        cin >> x >> y;
        cout << (findRoot(x) == findRoot(y) ? "Yes" : "No") << "\n";
    }
    return 0;
}
