// 练 3-2《好数》（洛谷 P10424）：从低位到高位按位奇偶判定。
#include <bits/stdc++.h>
using namespace std;
bool isGood(int x) {
    int position = 1;  // 个位是第 1 位
    while (x > 0) {
        int digit = x % 10;
        if (position % 2 == 1) {
            if (digit % 2 == 0) return false;
        } else {
            if (digit % 2 == 1) return false;
        }
        x /= 10;
        ++position;
    }
    return true;
}
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，N 可达 1e7，读入与枚举都要快
    cin.tie(nullptr);  // 解除 cin 与 cout 绑定，避免每次输入前强制刷新输出
    int n;
    cin >> n;
    int answer = 0;
    for (int x = 1; x <= n; ++x) {
        if (isGood(x)) ++answer;
    }
    cout << answer << "\n";
    return 0;
}
