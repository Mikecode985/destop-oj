// 例 18-2 扫雷（第 13 届 2022 蓝桥杯软件赛 C/C++ 大学 B 组 试题 H，程序设计，20 分）
// 平面上有 n 颗炸雷 (xi,yi,ri)，m 枚排雷火箭 (xj,yj,rj)；火箭在 (xj,yj) 爆炸，
// 引爆半径 rj 圆内的炸雷，被引爆的炸雷又会连锁引爆其半径 ri 圆内的炸雷，求共引爆几颗。
// 把炸雷看成节点、“在爆炸圆内”看成有向边，用队列 BFS 做连锁扩散，visited 去重。
// 约束 r≤10 且坐标为整数：枚举爆炸圆内的整数格点（至多约 317 个），用哈希表取该坐标上的炸雷，
// 避免 O(n²) 两两算距离；同一坐标可有多颗炸雷，哈希值对应一个下标数组。
#include <bits/stdc++.h>
using namespace std;

struct Mine {
    long long x;
    long long y;
    int r;
};

static long long coordKey(long long x, long long y) {
    return (x << 32) | (y & 0xffffffffLL);  // 坐标均非负且小于 2^30，高 32 位存 x、低 32 位存 y
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;

    vector<Mine> mines(n);
    unordered_map<long long, vector<int>> byCoord;
    byCoord.reserve(static_cast<size_t>(n) * 2 + 1);
    for (int i = 0; i < n; ++i) {
        cin >> mines[i].x >> mines[i].y >> mines[i].r;
        byCoord[coordKey(mines[i].x, mines[i].y)].push_back(i);
    }

    vector<char> detonated(n, 0);
    queue<int> q;
    int answer = 0;

    // 引爆以 (cx,cy) 为圆心、radius 为半径的圆内所有尚未引爆的炸雷，新引爆的入队继续连锁。
    auto detonateAt = [&](long long cx, long long cy, int radius) {
        for (int dx = -radius; dx <= radius; ++dx) {
            for (int dy = -radius; dy <= radius; ++dy) {
                if (1LL * dx * dx + 1LL * dy * dy > 1LL * radius * radius) {
                    continue;  // 圆外格点跳过，边界（距离恰等于半径）保留
                }
                long long nx = cx + dx;
                long long ny = cy + dy;
                if (nx < 0 || ny < 0) {
                    continue;
                }
                auto it = byCoord.find(coordKey(nx, ny));
                if (it == byCoord.end()) {
                    continue;
                }
                for (int idx : it->second) {
                    if (!detonated[idx]) {
                        detonated[idx] = 1;  // 入队即标记，一颗炸雷只计数、只扩散一次
                        ++answer;
                        q.push(idx);
                    }
                }
            }
        }
    };

    for (int j = 0; j < m; ++j) {
        long long x, y;
        int r;
        cin >> x >> y >> r;
        detonateAt(x, y, r);  // 火箭是初始引爆源，火箭本身不参与连锁
    }

    while (!q.empty()) {
        int idx = q.front();
        q.pop();
        detonateAt(mines[idx].x, mines[idx].y, mines[idx].r);
    }

    cout << answer << "\n";
    return 0;
}
