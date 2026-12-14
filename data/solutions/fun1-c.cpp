#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<ll> s(n + 1, 0);
    for (int i = 1; i <= n; i++) {
        ll a;
        cin >> a;
        s[i] = s[i - 1] + a;
    }
    while (q--) {
        int l, r, p;
        cin >> l >> r >> p;
        // 关键结论：区间长度 >= 11 时，偶数子区间和至少 floor(11^2/4)=30 个，
        // 乘积必含因子 2^30，而 p <= 30，答案恒为 0
        if (r - l + 1 >= 11) {
            cout << 0 << '\n';
            continue;
        }
        ll mod = 1LL << p, ans = 1;
        for (int i = l; i <= r && ans; i++)
            for (int j = i; j <= r && ans; j++)
                ans = ans * ((s[j] - s[i - 1]) % mod) % mod;
        cout << ans << '\n';
    }
    return 0;
}
