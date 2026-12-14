#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    long long ms;
    cin >> ms;
    long long sec = ms / 1000;
    long long hour = (sec / 3600) % 24;
    long long minute = (sec % 3600) / 60;
    long long second = sec % 60;
    cout << setfill('0') << setw(2) << hour << ':'
         << setw(2) << minute << ':' << setw(2) << second << "\n";
    return 0;
}
