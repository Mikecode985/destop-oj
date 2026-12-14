// 例 15-4 小平方（第 12 届 2021 省赛 C/C++ 大学 A 组 F 题，15 分，洛谷 P8753）
// 在 1..n-1 中统计有多少个 v 满足 (v*v mod n) 小于 n 的一半。
// 用 2*余数 < n 代替浮点除法，避免小数精度问题。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout

    int n;
    cin >> n;

    int answer = 0;
    for (int v = 1; v < n; ++v) {
        long long remainder = 1LL * v * v % n;
        if (2 * remainder < n) {
            ++answer;
        }
    }

    cout << answer << "\n";
    return 0;
}
