#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    long long target = 2026202620262026LL;
    // 50 位均衡数最大：高 25 位为 1；52 位均衡数最小：最高位 1、低 25 位为 1
    long long below = (1LL << 50) - (1LL << 25);
    long long above = (1LL << 51) + ((1LL << 25) - 1);
    // 只输出距离更近的那个（并列取较小），不打印中间诊断
    cout << (above - target < target - below ? above : below) << "\n";
    return 0;
}
