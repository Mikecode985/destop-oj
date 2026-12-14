// 例 17-1 飞机降落（第 14 届 2023 省赛 C/C++ 大学 B 组 试题 D，程序设计，10 分）
// N 架飞机，第 i 架在 Ti 时刻到达，最晚 Ti+Di 时刻开始降落，降落耗时 Li；
// 跑道同一时刻只能有一架飞机，前一架降完后下一架才能开始。
// 用全排列回溯枚举降落顺序，当前跑道空闲时刻 now；
// 对每架未使用飞机取 start = max(now, Ti)，若 start > Ti+Di 则该分支不可行，直接剪掉。
#include <bits/stdc++.h>
using namespace std;

struct Plane {
    long long t;  // 最早可开始降落时刻
    long long d;  // 可继续盘旋的时间，最晚开始时刻为 t+d
    long long l;  // 降落耗时
};

int n;
vector<Plane> planes;
vector<bool> used;

// cnt 为已经安排好的飞机数，now 为跑道上一架飞机降完的时刻。
bool dfs(int cnt, long long now) {
    if (cnt == n) {
        return true;  // 所有飞机都已安排，存在一种合法顺序
    }
    for (int i = 0; i < n; ++i) {
        if (used[i]) {
            continue;
        }
        long long start = max(now, planes[i].t);
        if (start > planes[i].t + planes[i].d) {
            continue;  // 最晚开始时刻已过，可行性剪枝：该分支不可能全部降落
        }
        used[i] = true;
        if (dfs(cnt + 1, start + planes[i].l)) {
            return true;
        }
        used[i] = false;  // 状态恢复：撤销选择，让兄弟分支从同一状态出发
    }
    return false;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，避免混合输出变慢
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int T;
    cin >> T;
    while (T--) {
        cin >> n;
        planes.assign(n, Plane());
        used.assign(n, false);
        for (int i = 0; i < n; ++i) {
            cin >> planes[i].t >> planes[i].d >> planes[i].l;
        }
        cout << (dfs(0, 0) ? "YES" : "NO") << "\n";
    }
    return 0;
}
