#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int c;
    cin >> c;
    while (c--) {
        long long L, V, T;
        cin >> L >> V >> T;
        long long vt = V * T;  // 题面保证 V*T <= L
        long long diff = llabs(L - 2 * vt);
        long long answer = (diff + 1) / 2;  // ceil(diff/2)
        cout << answer << "\n";
    }
    return 0;
}
