#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, start;
    cin >> n >> start;
    const long long unreachable = LLONG_MAX / 4;
    vector<long long> cost(n, unreachable);
    cost[0] = 0;
    for (int i = 1; i < n; ++i) {
        int landing;
        cin >> landing;
        if (landing < 0) continue;
        long long previous = cost[i - 1];
        if (i >= 2) previous = min(previous, cost[i - 2]);
        if (previous != unreachable) cost[i] = previous + landing;
    }
    cout << (cost.back() == unreachable ? -1 : cost.back()) << '\n';
    return 0;
}
