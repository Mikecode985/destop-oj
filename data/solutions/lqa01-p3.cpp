#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关同步：让 cin/cout 别和 C 的 stdio 抢锁，否则大量输入会慢一个量级
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免 cout 在每次输出前 flush 掉 cin 的缓冲
    int n, m;
    cin >> n >> m;
    vector<pair<int, int>> candidates;  // (成绩, 报名号)
    for (int i = 0; i < n; ++i) {
        int id, score;
        cin >> id >> score;
        candidates.push_back({score, id});
    }
    sort(candidates.begin(), candidates.end(),
         [](const pair<int, int>& a, const pair<int, int>& b) {
             if (a.first != b.first) return a.first > b.first;  // 成绩高在前
             return a.second < b.second;                        // 同分报名号小在前
         });
    int rank = m * 3 / 2;  // 排名第 floor(1.5m) 名；题面保证 rank≤n
    if (rank > n) rank = n;  // 防御：合法域不会触发，仅避免越界访问
    int cutoff = candidates[rank - 1].first;
    int cnt = 0;
    for (const auto& x : candidates) {
        if (x.first >= cutoff) ++cnt;
    }
    cout << cutoff << " " << cnt << "\n";
    for (const auto& x : candidates) {
        if (x.first >= cutoff) cout << x.second << " " << x.first << "\n";
    }
    return 0;
}
