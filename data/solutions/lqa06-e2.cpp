#include <bits/stdc++.h>
using namespace std;
// 例 6-2 成对灯组里找唯一异常：异或消重，a ^ a = 0、0 ^ a = a。
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，n 较大时读入更快
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    int n;
    cin >> n;
    long long answer = 0;
    for (int i = 0; i < n; ++i) {
        long long x;
        cin >> x;
        answer ^= x;  // 成对出现的状态异或两次抵消，只剩落单的那个
    }
    cout << answer << "\n";
    return 0;
}
