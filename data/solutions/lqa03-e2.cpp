// 例 3-2 原创·仿真题《投喂点选点》：二进制子集枚举，预算内最大化覆盖人数。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int n;
    long long budget;
    cin >> n >> budget;
    vector<long long> cost(n), cover(n);
    for (int i = 0; i < n; ++i) cin >> cost[i] >> cover[i];
    long long bestCover = 0;
    int bestMask = 0;
    for (int mask = 0; mask < (1 << n); ++mask) {
        long long totalCost = 0;
        long long totalCover = 0;
        for (int i = 0; i < n; ++i) {
            if ((mask >> i) & 1) {
                totalCost += cost[i];
                totalCover += cover[i];
            }
        }
        // 严格大于才更新：覆盖人数并列时保留更小的掩码，即编号更小的方案。
        if (totalCost <= budget && totalCover > bestCover) {
            bestCover = totalCover;
            bestMask = mask;
        }
    }
    cout << bestCover << " " << bestMask << "\n";
    return 0;
}
