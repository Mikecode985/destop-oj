#include <bits/stdc++.h>
using namespace std;
// 练 6-1 P1100 高低位交换：高 16 位与低 16 位互换。
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持统一写法
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    unsigned int x;
    cin >> x;
    unsigned int answer = ((x & 0xFFFFu) << 16) | ((x >> 16) & 0xFFFFu);
    cout << answer << "\n";
    return 0;
}
