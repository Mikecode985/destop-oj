// 练 16-1 被 3、5、7 整除的数（原创·仿真练习，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 N a b c（1 <= a,b,c <= 1000，1 <= N <= 10^9），
// 输出 1..N 中至少能被 a、b、c 之一整除的整数个数。
// 容斥：单集合相加，两两交集相减，三三交集加回；交集大小用最小公倍数表示。
#include <bits/stdc++.h>
using namespace std;

long long gcdLong(long long x, long long y) {
    while (y != 0) {
        long long r = x % y;
        x = y;
        y = r;
    }
    return x;
}

long long lcmLong(long long x, long long y) {
    return x / gcdLong(x, y) * y;  // 先除后乘，避免中间乘积溢出
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    long long N, a, b, c;
    cin >> N >> a >> b >> c;

    long long ab = lcmLong(a, b);
    long long ac = lcmLong(a, c);
    long long bc = lcmLong(b, c);
    long long abc = lcmLong(ab, c);

    long long answer = N / a + N / b + N / c
                     - N / ab - N / ac - N / bc
                     + N / abc;
    cout << answer << "\n";
    return 0;
}
