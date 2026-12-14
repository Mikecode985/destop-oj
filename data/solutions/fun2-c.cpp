#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    ll m;
    cin >> n >> m;
    vector<ll> y(n + 1), h(n + 1);
    for (int i = 0; i < n; i++) {
        int x;
        ll yy;
        cin >> x >> yy;
        y[x] = yy;
    }
    for (int i = 1; i <= n; i++) h[i] = y[i];
    // 两遍扫描后 h[i] = min_j(y[j]+|i-j|)，即每列可行的最大高度
    for (int i = 2; i <= n; i++) h[i] = min(h[i], h[i - 1] + 1);
    for (int i = n - 1; i >= 1; i--) h[i] = min(h[i], h[i + 1] + 1);
    ll ans = 0;
    for (int i = 1; i <= n; i++) ans += y[i] - h[i];
    cout << ans << '\n';
    return 0;
}
