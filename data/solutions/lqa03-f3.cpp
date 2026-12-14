// 结果填空 3-3《拼正方形》：枚举边长，面积与 1×1 余量双重约束。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，本题无输入，保持统一写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    const long long BIG = 7385137888721LL;   // 2×2 方块数量
    const long long SMALL = 10470245LL;      // 1×1 方块数量
    long long upper = static_cast<long long>(sqrtl(static_cast<long double>(4) * BIG + SMALL));
    long long best = 0;
    for (long long s = 1; s <= upper; ++s) {
        long long bigUsed = min(BIG, (s / 2) * (s / 2));
        long long smallNeed = s * s - 4 * bigUsed;  // 剩余面积必须由 1×1 方块填满
        if (smallNeed >= 0 && smallNeed <= SMALL) best = s;
    }
    cout << best << "\n";
    return 0;
}
