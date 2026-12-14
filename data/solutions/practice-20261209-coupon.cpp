#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    const long long INF = 1LL << 60;
    vector<long long> unused(n + 1, INF), used(n + 1, INF);
    unused[1] = 0;
    for (int i = 1; i <= n; ++i) {
        long long cost;
        cin >> cost;
        if (i == 1) continue;
        for (int j = max(1, i - 2); j < i; ++j) {
            unused[i] = min(unused[i], unused[j] + cost);
            used[i] = min(used[i], used[j] + cost);
            used[i] = min(used[i], unused[j]); // 本站免单
        }
    }
    cout << min(unused[n], used[n]) << '\n';
}
