#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int T;
    cin >> T;
    for (int tc = 1; tc <= T; ++tc) {
        int n;
        cin >> n;
        vector<long long> subtotal(n);
        long long total = 0;
        for (int i = 0; i < n; ++i) {
            string name;
            long long price, cnt;
            cin >> name >> price >> cnt;
            subtotal[i] = price * cnt;
            total += subtotal[i];
        }
        for (long long x : subtotal) cout << x << "\n";
        cout << total << "\n";
    }
    return 0;
}
