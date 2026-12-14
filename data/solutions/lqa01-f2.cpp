#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    vector<string> orders = {"20261120-A17", "20261129-A17", "20261105-A17"};
    string earliest = orders[0].substr(0, 8);
    for (size_t i = 1; i < orders.size(); ++i) {
        string date = orders[i].substr(0, 8);
        if (date < earliest) earliest = date;  // 定长 8 位，字典序即日期先后
    }
    cout << earliest << "\n";
    return 0;
}
