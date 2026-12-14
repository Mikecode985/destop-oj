#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    long long up, down;
    cin >> n >> up >> down;
    vector<long long> height(n);
    for (long long& h : height) cin >> h;
    for (int i = 1; i < n; ++i) height[i] = min(height[i], height[i - 1] + up);
    for (int i = n - 2; i >= 0; --i) height[i] = min(height[i], height[i + 1] + down);
    for (int i = 0; i < n; ++i) cout << (i ? " " : "") << height[i];
    cout << '\n';
    return 0;
}
