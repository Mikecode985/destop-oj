#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n;
    cin >> n;
    priority_queue<long long, vector<long long>, greater<long long>> heap;
    for (int i = 0; i < n; ++i) {
        long long price;
        cin >> price;
        heap.push(price);
    }
    for (int k = 0; k < 3; ++k) {
        if (k > 0) cout << " ";
        cout << heap.top();
        heap.pop();
    }
    cout << "\n";
    return 0;
}
