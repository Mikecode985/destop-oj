// 例 13-2 子串简写（第 14 届 2023 省赛 C/C++ 大学 B 组 G 题）
// 扫描右端点 j，用前缀计数维护“起点 i 满足 i <= j-K+1”的 c1 个数。
// 本章字符串下标一律 0 起；题面 K、字符均按输入原样使用。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，字符串长度可达 5e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    int K;
    string s;
    char c1, c2;
    cin >> K >> s >> c1 >> c2;
    long long ans = 0;
    long long cnt1 = 0;
    int n = static_cast<int>(s.size());
    for (int j = 0; j < n; ++j) {
        int eligible = j - K + 1;  // 合法起点的上界（含），起点必须 <= 它
        if (eligible >= 0 && s[eligible] == c1) {
            ++cnt1;  // 新进入合法起点窗口的 c1
        }
        if (s[j] == c2) {
            ans += cnt1;  // 以 j 结尾、起点合法的子串个数
        }
    }
    cout << ans << "\n";
    return 0;
}
