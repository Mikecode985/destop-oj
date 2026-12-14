#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m;
    cin >> n >> m;
    vector<bool> present(n);
    while (m--) {
        int x;
        cin >> x;
        present[x] = true;
    }
    bool missing = false;
    for (int i = 0; i < n; ++i) {
        if (present[i]) continue;
        if (missing) cout << ' ';
        cout << i;
        missing = true;
    }
    if (!missing) cout << n;
    cout << '\n';
}
