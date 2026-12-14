// 结果填空 3-2《魔法矩阵能量值》：严格按四步顺序模拟 13×13。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，本题无输入，保持统一写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    const int N = 13;
    long long total = 0;
    for (int i = 1; i <= N; ++i) {
        for (int j = 1; j <= N; ++j) {
            long long energy = 1LL * i * j * (i + j);  // 基础能量
            if (i == j) energy *= 2;                  // 主对角线翻倍
            if (i == 1 || i == N || j == 1 || j == N) energy /= 2;  // 边界只减半一次
            if (N % 2 == 1 && i == (N + 1) / 2 && j == (N + 1) / 2) energy += 100;  // 中心奖励
            total += energy;
        }
    }
    cout << total << "\n";
    return 0;
}
