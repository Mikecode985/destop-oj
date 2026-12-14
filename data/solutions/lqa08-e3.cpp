#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, q;
    cin >> n >> q;
    vector<long long> budget(n);
    for (long long &x : budget) cin >> x;

    while (q--) {
        long long b;
        cin >> b;
        auto it = lower_bound(budget.begin(), budget.end(), b);
        if (it == budget.end()) {
            cout << -1 << "\n";
        } else {
            cout << (it - budget.begin() + 1) << "\n";
        }
    }
    return 0;
}
