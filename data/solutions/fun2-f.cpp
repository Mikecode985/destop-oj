#include <bits/stdc++.h>
using namespace std;
using ll = long long;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k, x, t, c;
    ll m;
    cin >> n >> m >> k >> x >> t >> c;
    vector<ll> a(n + 1);
    for (int i = 1; i <= n; ++i) cin >> a[i];
    string p;
    cin >> p;

    int S = n + x + t + 9;
    vector<ll> f(S + 1, 0), g(S + 1, 0), w(n + 2, 0);
    int Q = (n + c - 1) / c;

    for (int q = 1; q <= Q; ++q) {
        fill(g.begin(), g.end(), 0);
        for (int i = 1; i <= n; ++i) w[i] = a[i] + f[i + t];

        deque<pair<int, ll>> u, v;   // 长度 k 与 x 的滑动窗口最大值
        for (int i = n; i >= 1; --i) {
            while (!u.empty() && u.front().first >= i + k) u.pop_front();
            while (!v.empty() && v.front().first >= i + x) v.pop_front();
            while (!u.empty() && u.back().second <= w[i]) u.pop_back();
            while (!v.empty() && v.back().second <= w[i]) v.pop_back();
            u.push_back({i, w[i]});
            v.push_back({i, w[i]});

            int d = (p[i - 1] == '1' ? x : k);
            g[i] = g[i + t];  // 不使用神威，被命中后 i+t 恢复
            g[i] = max(g[i], (p[i - 1] == '0' ? u.front().second
                                               : v.front().second));
            int j = i + d + (d < c ? t : 0);
            g[i] = max(g[i], f[j]);  // 使用神威但不攻击
        }

        if (g[1] >= m) {
            cout << q << '\n';
            return 0;
        }
        f.swap(g);
    }
    cout << -1 << '\n';
    return 0;
}
