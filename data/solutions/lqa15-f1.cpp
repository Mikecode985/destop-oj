// 填 15-1（原创结果填空，仿真）：求 12 与 18 的最小公倍数。
// lcm(a,b)=a/gcd(a,b)*b，先除后乘避免中间乘积溢出。
#include <bits/stdc++.h>
using namespace std;

long long gcdLong(long long a, long long b) {
    while (b != 0) {
        long long remainder = a % b;
        a = b;
        b = remainder;
    }
    return a;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    long long a = 12;
    long long b = 18;
    long long answer = a / gcdLong(a, b) * b;
    cout << answer << "\n";  // 36
    return 0;
}
