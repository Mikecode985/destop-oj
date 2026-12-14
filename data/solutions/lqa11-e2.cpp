// 例 11-2 技能升级（第 13 届 2022 省赛 C 组 I 题）
// 每个技能的增量 A_i, A_i-B_i, ... 递减；二分阈值 t，统计增量不小于 t 的次数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，M 可达 2e9
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    int n;
    long long m;
    cin >> n >> m;
    vector<long long> a(n), b(n);
    long long maxA = 0;
    for (int i = 0; i < n; ++i) {
        cin >> a[i] >> b[i];
        maxA = max(maxA, a[i]);
    }
    auto countGE = [&](long long x) -> long long {
        long long cnt = 0;
        for (int i = 0; i < n; ++i) {
            if (a[i] >= x) {
                cnt += (a[i] - x) / b[i] + 1;  // 该技能增量 >= x 的升级次数
            }
        }
        return cnt;
    };
    long long lo = 1, hi = maxA, threshold = 1;
    while (lo <= hi) {
        long long mid = (lo + hi) / 2;
        if (countGE(mid) >= m) {
            threshold = mid;  // 阈值还能再抬高
            lo = mid + 1;
        } else {
            hi = mid - 1;
        }
    }
    long long cnt = countGE(threshold);
    long long sum = 0;
    for (int i = 0; i < n; ++i) {
        if (a[i] >= threshold) {
            long long c = (a[i] - threshold) / b[i] + 1;
            sum += c * (2 * a[i] - (c - 1) * b[i]) / 2;  // 等差数列求和
        }
    }
    if (cnt > m) {
        sum -= (cnt - m) * threshold;  // 多出的增量都等于阈值，去掉多余部分
    }
    // cnt <= m 时所有正增量都已取走，剩余升级收益为 0，答案就是 sum
    cout << sum << "\n";
    return 0;
}
