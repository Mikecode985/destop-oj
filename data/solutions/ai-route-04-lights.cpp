#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<long long> delta(n + 2);
    while (m--) {
        int l, r, v;
        cin >> l >> r >> v;
        delta[l] += v;
        delta[r + 1] -= v;
    }
    long long brightness = 0, best = LLONG_MIN;
    int position = 1;
    for (int i = 1; i <= n; ++i) {
        brightness += delta[i];
        if (brightness > best) {
            best = brightness;
            position = i;
        }
    }
    cout << best << ' ' << position << '\n';
    return 0;
}
