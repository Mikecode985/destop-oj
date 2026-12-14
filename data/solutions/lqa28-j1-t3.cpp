// 卷一 T3（原创·仿真，模拟赋分 15 分）：便利店找零，面额为 1、5、10、50、100 元，
// 每种面额数量不限，求凑出金额 n 所需的最少纸币与硬币枚数。
// 面额体系规范（大面额是小面额的整数倍），从大到小贪心取整即可得到最少枚数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    long long n;
    cin >> n;
    const long long DENOM[5] = {100, 50, 10, 5, 1};
    long long answer = 0;
    for (int i = 0; i < 5; ++i) {
        answer += n / DENOM[i];
        n %= DENOM[i];
    }
    cout << answer << "\n";
    return 0;
}
