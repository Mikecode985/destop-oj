// 结果填空 9-3 整段涨价后的摊位增量：四次区间加后求第 5 个摊位。
#include <bits/stdc++.h>
using namespace std;
int main() {
    int diff[10] = {0};
    int ops[4][3] = {{1, 3, 2}, {2, 5, 3}, {4, 6, 1}, {3, 7, 2}};
    for (int t = 0; t < 4; ++t) {
        int l = ops[t][0], r = ops[t][1], v = ops[t][2];
        diff[l] += v;
        diff[r + 1] -= v;
    }
    int cur = 0, restored[9] = {0};
    for (int i = 1; i <= 8; ++i) {
        cur += diff[i];
        restored[i] = cur;
    }
    cout << restored[5] << "\n";  // 6
    return 0;
}
