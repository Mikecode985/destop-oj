// 例 10-3 包含全部类型的最短连续窗口（原创）：变长窗口 + 频次计数，右扩左缩。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m;
    cin >> n >> m;
    vector<int> a(n);
    for (int i = 0; i < n; ++i) cin >> a[i];
    vector<int> cnt(m + 1, 0);
    int formed = 0;
    int answer = n + 1;
    int left = 0;
    for (int right = 0; right < n; ++right) {
        if (cnt[a[right]] == 0) ++formed;  // 该类型首次进入窗口
        ++cnt[a[right]];
        while (formed == m) {  // 已集齐全部类型，尽量收缩左边界
            answer = min(answer, right - left + 1);
            --cnt[a[left]];
            if (cnt[a[left]] == 0) --formed;  // 离开后该类型缺失，停止收缩
            ++left;
        }
    }
    cout << answer << "\n";  // 题面保证有解
    return 0;
}
