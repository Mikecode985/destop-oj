#include <bits/stdc++.h>
using namespace std;

struct Op {
    int type;   // 0：前缀 [1,q] 降序；1：后缀 [q,n] 升序
    int q;
};

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);

    int n, m;
    cin >> n >> m;
    vector<Op> stk;
    stk.reserve(m);

    for (int i = 0; i < m; ++i) {
        int p, q;
        cin >> p >> q;
        if (p == 0) {
            while (!stk.empty() && stk.back().type == 0) {
                q = max(q, stk.back().q);
                stk.pop_back();
            }
            while (stk.size() >= 2 && stk[stk.size() - 2].q <= q) {
                stk.pop_back();
                stk.pop_back();
            }
            stk.push_back({0, q});
        } else {
            if (stk.empty()) continue;  // 首个 1 操作对升序初值无意义
            while (!stk.empty() && stk.back().type == 1) {
                q = min(q, stk.back().q);
                stk.pop_back();
            }
            while (stk.size() >= 2 && stk[stk.size() - 2].q >= q) {
                stk.pop_back();
                stk.pop_back();
            }
            stk.push_back({1, q});
        }
    }

    vector<int> ans(n + 1);
    int k = n, l = 1, r = n;
    for (size_t i = 0; i < stk.size(); ++i) {
        int q = stk[i].q;
        if (stk[i].type == 0) {
            while (r > q && l <= r) ans[r--] = k--;
        } else {
            while (l < q && l <= r) ans[l++] = k--;
        }
        if (l > r) break;
    }
    if (stk.size() % 2 == 1) {
        while (l <= r) ans[l++] = k--;
    } else {
        while (l <= r) ans[r--] = k--;
    }

    for (int i = 1; i <= n; ++i) {
        if (i > 1) cout << ' ';
        cout << ans[i];
    }
    cout << "\n";
    return 0;
}
