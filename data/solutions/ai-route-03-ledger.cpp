#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, q;
    cin >> n >> q;
    vector<long long> sum(n + 1);
    vector<int> negatives(n + 1);
    for (int i = 1; i <= n; ++i) {
        int change;
        cin >> change;
        sum[i] = sum[i - 1] + change;
        negatives[i] = negatives[i - 1] + (change < 0);
    }
    while (q--) {
        int l, r;
        cin >> l >> r;
        cout << sum[r] - sum[l - 1] << ' ' << negatives[r] - negatives[l - 1] << '\n';
    }
    return 0;
}
