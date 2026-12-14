#include <bits/stdc++.h>
using namespace std;
// 例 6-4《异或和之和》：按位贡献计数，每个二进制位独立统计异或为 1 的子段数。
int main() {
    ios::sync_with_stdio(false);  // 关同步：n 可达 1e5
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    int n;
    cin >> n;
    vector<long long> prefix(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        long long x;
        cin >> x;
        prefix[i] = prefix[i - 1] ^ x;
    }
    long long answer = 0;
    for (int bit = 0; bit <= 20; ++bit) {
        long long countZero = 1, countOne = 0, one = 0;  // 前缀 p0=0，第 bit 位为 0
        for (int i = 1; i <= n; ++i) {
            int b = static_cast<int>((prefix[i] >> bit) & 1LL);
            if (b == 0) { one += countOne; ++countZero; }  // 当前前缀为 0，配之前的 1
            else { one += countZero; ++countOne; }
        }
        answer += one * (1LL << bit);
    }
    cout << answer << "\n";
    return 0;
}
