// 练 10-1 连续正整数和（洛谷 P1147，外部竞赛题，非蓝桥真题）：正数序列上的变长窗口。
#include <bits/stdc++.h>
using namespace std;
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，M 可达 2e6
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    long long m;
    cin >> m;
    long long left = 1;
    long long windowSum = 0;
    for (long long right = 1; right <= m; ++right) {
        windowSum += right;
        while (windowSum > m) {  // 元素均为正数，和过大就左移收缩
            windowSum -= left;
            ++left;
        }
        if (windowSum == m && right - left + 1 >= 2) {  // 每段至少两个数
            cout << left << " " << right << "\n";
        }
    }
    return 0;
}
