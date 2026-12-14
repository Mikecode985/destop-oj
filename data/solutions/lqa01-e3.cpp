#include <bits/stdc++.h>
using namespace std;

struct Stall {
    int id;
    long long price;
};

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n;
    cin >> n;
    vector<Stall> stalls(n);
    for (int i = 0; i < n; ++i) {
        cin >> stalls[i].id >> stalls[i].price;
    }
    sort(stalls.begin(), stalls.end(),
         [](const Stall& a, const Stall& b) {
             if (a.price != b.price) return a.price < b.price;  // 单价低在前
             return a.id < b.id;                                // 同价编号小在前
         });
    for (const Stall& s : stalls) {
        cout << s.id << " " << s.price << "\n";
    }
    return 0;
}
