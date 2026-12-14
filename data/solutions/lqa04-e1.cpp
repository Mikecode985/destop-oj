// 例 4-1《求和》（洛谷 P13892）：公式为主，循环累加复核。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    const long long N = 20230408LL;
    long long byFormula = N * (N + 1) / 2;
    long long byLoop = 0;
    for (long long x = 1; x <= N; ++x) byLoop += x;
    cout << byFormula << "\n";
    return 0;
}
