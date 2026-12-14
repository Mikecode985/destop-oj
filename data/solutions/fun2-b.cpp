#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int t;
    cin >> t;
    while (t--) {
        int n;
        ll k;
        cin >> n >> k;
        vector<ll> a(n), b(n);
        for (auto &x : a) cin >> x;
        for (auto &x : b) cin >> x;
        bool ok = true;
        for (int i = 0; i < n; i++) {
            // d = b-a = 2x-k，故 x=(d+k)/2 须为 [0,k] 内整数
            ll d = b[i] - a[i] + k;
            if (d < 0 || d > 2 * k || (d & 1)) ok = false;
        }
        cout << (ok ? "YES" : "NO") << '\n';
    }
    return 0;
}
