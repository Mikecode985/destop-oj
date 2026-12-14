#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m;
    cin >> n >> m;
    vector<long long> capacity(n + 1);
    for (int i = 1; i <= n; ++i) cin >> capacity[i];
    // 每台计算机一个小根堆：(任务结束时刻, 占用算力)
    vector<priority_queue<pair<long long, long long>,
                           vector<pair<long long, long long>>,
                           greater<pair<long long, long long>>>> busy(n + 1);
    for (int i = 0; i < m; ++i) {
        long long a, c, d;
        int b;
        cin >> a >> b >> c >> d;
        while (!busy[b].empty() && busy[b].top().first <= a) {
            capacity[b] += busy[b].top().second;  // 已结束任务释放算力
            busy[b].pop();
        }
        if (capacity[b] < d) {
            cout << -1 << "\n";
        } else {
            capacity[b] -= d;
            busy[b].push({a + c, d});
            cout << capacity[b] << "\n";
        }
    }
    return 0;
}
