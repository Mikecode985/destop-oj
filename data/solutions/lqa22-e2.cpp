// 例 22-2 路网开通：连通块计数与加边判环（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n 个站点、m 条道路按顺序开通；每条道路开通后输出当前连通块数，
// 若道路两端在开通前已连通（这条边形成环），再输出 CYCLE，否则输出 OK。
#include <bits/stdc++.h>
using namespace std;

vector<int> parent;
vector<int> sz;
int componentCount;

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
    componentCount = n;

    for (int i = 0; i < m; ++i) {
        int u, v;
        cin >> u >> v;
        int ru = findRoot(u);
        int rv = findRoot(v);
        if (ru == rv) {
            // 两端已连通，这条边成环；连通块数不变
            cout << componentCount << " CYCLE\n";
        } else {
            if (sz[ru] < sz[rv]) {
                swap(ru, rv);
            }
            parent[rv] = ru;
            sz[ru] += sz[rv];
            --componentCount;  // 只有成功合并才减一
            cout << componentCount << " OK\n";
        }
    }
    return 0;
}
