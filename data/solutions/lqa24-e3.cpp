// 例 24-3 应急布线（第 17 届 2026 省赛 C/C++ 大学 B 组 试题 F，洛谷 P16237；分值以当年试卷为准）
// 辨识用对照实现：本题不是加权 MST，不做边权排序、不调用 Kruskal/Prim；第一问用并查集数连通块得 k-1，第二问做端点均分的度均衡。
// 输入 N M，随后 M 行 a b 表示现存的一条完好网线；输出两个整数：
//   第一个＝最少需要新增的应急跳线数（连通块数 k 减 1）；
//   第二个＝在跳线总数最少的前提下，单台计算机接入跳线数量最大值的最小可能值。
// 下标约定：计算机编号 1 到 N；并查集 parent 一律 1 起。
#include <bits/stdc++.h>
using namespace std;

struct Dsu {
    vector<int> parent, rankSize;
    explicit Dsu(int n) : parent(n + 1), rankSize(n + 1, 0) {
        for (int i = 0; i <= n; ++i) parent[i] = i;
    }
    int find(int x) {
        while (parent[x] != x) {
            parent[x] = parent[parent[x]];
            x = parent[x];
        }
        return x;
    }
    void unite(int a, int b) {
        a = find(a);
        b = find(b);
        if (a == b) return;
        if (rankSize[a] < rankSize[b]) swap(a, b);
        parent[b] = a;
        if (rankSize[a] == rankSize[b]) ++rankSize[a];
    }
};

int main() {
    ios::sync_with_stdio(false);  // 关闭 cin 与 C 标准输入输出的同步，读大量边更快
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    Dsu dsu(n);
    for (int i = 0; i < m; ++i) {
        int a, b;
        cin >> a >> b;
        dsu.unite(a, b);
    }

    int components = 0;
    for (int i = 1; i <= n; ++i) {
        if (dsu.find(i) == i) ++components;  // 根节点个数即连通块数
    }

    long long jumpers = components - 1;      // k 个连通块连成一棵树只需 k-1 条跳线
    // 2*jumpers 个跳线端点平均分到 n 台机器，平均值的上取整是下界；
    // 组件级树的度序列可在各连通块内部摊到不同机器，该下界可以达到（正文 24.4 推导）。
    long long maxDegree = (2 * jumpers + n - 1) / n;
    cout << jumpers << " " << maxDegree << "\n";
    return 0;
}
