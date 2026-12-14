#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    long long low = 1;
    long long high = (1LL << 60);

    for (int i = 0; i < n; ++i) {
        long long a, b;
        cin >> a >> b;
        long long curLow = a / (b + 1) + 1;
        long long curHigh = a / b;
        low = max(low, curLow);
        high = min(high, curHigh);
    }

    cout << low << " " << high << "\n";
    return 0;
}
