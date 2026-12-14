#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    string order, target;
    cin >> order >> target;
    size_t dash = order.find('-');
    string date = order.substr(0, dash);
    string code = order.substr(dash + 1);
    cout << date << "\n";
    cout << code << "\n";
    cout << (code == target ? "YES" : "NO") << "\n";
    return 0;
}
