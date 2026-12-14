#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int height[10];
    for (int i = 0; i < 10; ++i) cin >> height[i];
    int reach;
    cin >> reach;
    int answer = 0;
    for (int i = 0; i < 10; ++i) {
        if (height[i] <= reach + 30) ++answer;
    }
    cout << answer << "\n";
    return 0;
}
