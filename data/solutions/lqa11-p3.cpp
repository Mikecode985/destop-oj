// 练 11-3 三国游戏（第 14 届 2023 省赛 C 组 C 题，10 分）
// 对每个国家把“本国增量减另两国之和”降序排列，取前缀和仍为正的最长前缀。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    int n;
    cin >> n;
    vector<long long> A(n), B(n), C(n);
    for (int i = 0; i < n; ++i) cin >> A[i];
    for (int i = 0; i < n; ++i) cin >> B[i];
    for (int i = 0; i < n; ++i) cin >> C[i];
    auto calc = [&](int who) -> int {
        vector<long long> d(n);
        for (int i = 0; i < n; ++i) {
            if (who == 0) {
                d[i] = A[i] - B[i] - C[i];  // 魏国相对吴蜀之和的净优势
            } else if (who == 1) {
                d[i] = B[i] - A[i] - C[i];  // 蜀国
            } else {
                d[i] = C[i] - A[i] - B[i];  // 吴国
            }
        }
        sort(d.begin(), d.end(), greater<long long>());
        long long sum = 0;
        int best = 0;
        for (int k = 1; k <= n; ++k) {
            sum += d[k - 1];
            if (sum > 0) {
                best = k;  // 前 k 个事件让该国仍大于另两国之和
            }
        }
        return best;
    };
    int answer = max({calc(0), calc(1), calc(2)});
    cout << (answer == 0 ? -1 : answer) << "\n";
    return 0;
}
