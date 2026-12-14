// 例 4-5《卡片》（第 12 届 A 组 A，原卷 PDF）：逐数消耗，拼不动即停。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int cnt[10];
    fill(cnt, cnt + 10, 2021);
    int n = 1;
    while (true) {
        int need[10] = {};
        for (int x = n; x > 0; x /= 10) ++need[x % 10];
        bool ok = true;
        for (int d = 0; d < 10; ++d) {
            if (cnt[d] < need[d]) ok = false;
        }
        if (!ok) break;  // 下一个数拼不出，n-1 是最后能完整拼出的数
        for (int d = 0; d < 10; ++d) cnt[d] -= need[d];
        ++n;
    }
    cout << n - 1 << "\n";
    return 0;
}
