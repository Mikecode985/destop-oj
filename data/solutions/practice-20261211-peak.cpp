#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n, k;
    cin >> n >> k;
    vector<int> a(n);
    deque<int> q;
    for (int i = 0; i < n; ++i) {
        cin >> a[i];
        while (!q.empty() && q.front() <= i - k) q.pop_front();
        // 新记录至少一样大，且更晚过期。
        while (!q.empty() && a[q.back()] <= a[i]) q.pop_back();
        q.push_back(i);
        if (i >= k - 1) cout << a[q.front()] << (i + 1 == n ? '\n' : ' ');
    }
}
