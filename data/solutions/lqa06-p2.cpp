#include <bits/stdc++.h>
using namespace std;
// 练 6-2 P1469 找筷子：内存只有 8MB，不能开数组，边读边异或。
int main() {
    ios::sync_with_stdio(false);  // 关同步：n 可达 1e7+1，读入效率优先
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    int n;
    cin >> n;
    long long answer = 0;
    for (int i = 0; i < n; ++i) {
        long long length;
        cin >> length;
        answer ^= length;
    }
    cout << answer << "\n";
    return 0;
}
