// 结果填空 3-1《2025》：枚举 1..20250412，按数位多重集判定。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，枚举区间约两千万，输出只需一个答案
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    const long long LIMIT = 20250412LL;
    long long answer = 0;
    for (long long x = 1; x <= LIMIT; ++x) {
        int c0 = 0, c2 = 0, c5 = 0;
        long long y = x;
        while (y > 0) {
            int d = static_cast<int>(y % 10);
            if (d == 0) ++c0;
            else if (d == 2) ++c2;
            else if (d == 5) ++c5;
            y /= 10;
        }
        if (c0 >= 1 && c2 >= 2 && c5 >= 1) ++answer;
    }
    cout << answer << "\n";
    return 0;
}
