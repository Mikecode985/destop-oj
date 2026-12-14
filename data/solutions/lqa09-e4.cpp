// 例 9-4 灯光颜色异或查询：前缀异或，区间异或 = pre[r] ^ pre[l-1]。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，q 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, q;
    cin >> n >> q;
    vector<long long> pre(n + 1, 0);
    for (int i = 1; i <= n; ++i) {
        long long x;
        cin >> x;
        pre[i] = pre[i - 1] ^ x;  // 异或前缀：x ^ x = 0，前缀可抵消
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        cout << (pre[r] ^ pre[l - 1]) << "\n";
    }
    return 0;
}
