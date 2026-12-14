#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, m, x;
    cin >> n >> m;
    multiset<int> freePC;
    for (int i = 0; i < n; ++i) {
        cin >> x;
        freePC.insert(x);
    }
    for (int i = 0; i < m; ++i) {
        cin >> x;
        auto it = freePC.lower_bound(x);
        if (it == freePC.end()) cout << -1;
        else {
            cout << *it;
            freePC.erase(it);
        }
        cout << (i + 1 == m ? '\n' : ' ');
    }
}
