#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<int> a(n);
    for (int &x : a) cin >> x;

    while (m--) {
        int target;
        cin >> target;
        auto it = lower_bound(a.begin(), a.end(), target);
        if (it == a.end() || *it != target) {
            cout << -1 << "\n";
        } else {
            cout << (it - a.begin() + 1) << "\n";
        }
    }
    return 0;
}
