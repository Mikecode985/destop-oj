// 练 22-1 P3367【模板】并查集（外部洛谷模板题，非蓝桥杯真题）
// 第一行 n、m；接下来 m 行 op x y：op=1 合并，op=2 查询是否同集合，是输出 Y 否则 N。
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

    int n, m;
    cin >> n >> m;
    parent.assign(n + 1, 0);
    sz.assign(n + 1, 1);
    for (int i = 1; i <= n; ++i) {
        parent[i] = i;
    }

    while (m--) {
        int op, x, y;
        cin >> op >> x >> y;
        if (op == 1) {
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
        } else {
            cout << (findRoot(x) == findRoot(y) ? "Y" : "N") << "\n";
        }
    }
    return 0;
}
