#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n;
    cin >> n;
    vector<long long> monitor(n), socket(n);
    for (long long &x : monitor) cin >> x;
    for (long long &x : socket) cin >> x;

    sort(monitor.begin(), monitor.end());
    sort(socket.begin(), socket.end());

    long long answer = 0;
    for (int i = 0; i < n; ++i) {
        answer += llabs(monitor[i] - socket[i]);
    }

    cout << answer << "\n";
    return 0;
}
