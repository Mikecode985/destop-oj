#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    const int U = 200000;
    vector<vector<int>> add(U + 2);
    for (int i = 0; i < n; i++) {
        int l, r;
        cin >> l >> r;
        add[l].push_back(r);
    }
    // 扫描左端点 x，维护 l<=x 的区间中最大的两个右端点 m1>=m2
    // R(x)=m2 即从 x 出发能两人覆盖到的最右时刻
    vector<pair<int, int>> ans;
    int m1 = 0, m2 = 0;
    for (int x = 1; x <= U; x++) {
        int last = m2;  // 加入本组前的第二大右端点
        for (int r : add[x]) {
            if (r >= m1) { m2 = m1; m1 = r; }
            else if (r > m2) m2 = r;
        }
        // R>=x 才有合格片段；R>last 说明无法向左延长，才是极大的
        if (m2 >= x && m2 > last) ans.push_back({x, m2});
    }
    cout << ans.size() << '\n';
    for (auto [x, y] : ans) cout << x << ' ' << y << '\n';
    return 0;
}
