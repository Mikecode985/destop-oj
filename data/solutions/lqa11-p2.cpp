// 练 11-2 砍竹子（第 13 届 2022 省赛 B 组 J 题，25 分）
// 魔法把高度 H 变为 floor(sqrt(floor(H/2)+1))；相邻竹子轨迹中的同一高度可合并一次。
#include <bits/stdc++.h>
using namespace std;

using int64 = long long;

int64 integerSqrt(int64 x) {
    int64 r = static_cast<int64>(sqrtl(static_cast<long double>(x)));
    while ((r + 1) * (r + 1) <= x) ++r;  // 修正浮点开方的向下误差
    while (r * r > x) --r;
    return r;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n 可达 2e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    int n;
    cin >> n;
    vector<vector<int64>> path(n);
    int64 answer = 0;
    for (int i = 0; i < n; ++i) {
        int64 h;
        cin >> h;
        while (h > 1) {
            path[i].push_back(h);  // 记录这棵竹子砍到 1 之前经过的每个高度
            h = integerSqrt(h / 2 + 1);
            ++answer;
        }
    }
    for (int i = 1; i < n; ++i) {
        for (int64 x : path[i - 1]) {
            for (int64 y : path[i]) {
                if (x == y) {
                    --answer;  // 相邻两棵在同一高度可共用一次魔法
                }
            }
        }
    }
    cout << answer << "\n";
    return 0;
}
