#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<pair<int, int>> events(n);
    for (auto& [end, start] : events) cin >> start >> end;
    sort(events.begin(), events.end());
    int lastEnd = 0, count = 0;
    for (const auto& [end, start] : events) {
        if (start >= lastEnd) {
            ++count;
            lastEnd = end;
        }
    }
    cout << count << '\n';
    return 0;
}
