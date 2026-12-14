// 练 26-1 翻转（第 14 届（2023）蓝桥杯软件赛 C/C++ 大学 C 组 试题 E，真题）
// 操作：子串 101 变 111、010 变 000（中间位翻转），可无限重复；求 S 变 T 的最少次数，无解输出 -1。
// 骗分分支：把每个 01 串编码成整数做 BFS，枚举所有合法操作求最短路；
// 状态数为 2^n，n 更大时状态爆炸，赛场先保证小数据点；贪心模拟正解本章不展开。
#include <bits/stdc++.h>
using namespace std;

int encode(const string& s) {
    int mask = 0;
    for (int i = 0; i < (int)s.size(); ++i) {
        if (s[i] == '1') {
            mask |= (1 << i);
        }
    }
    return mask;
}

int solveBfs(const string& target, const string& start) {
    int n = (int)target.size();
    int total = 1 << n;
    vector<int> dist(total, -1);
    queue<int> q;
    int startMask = encode(start);
    int targetMask = encode(target);
    dist[startMask] = 0;
    q.push(startMask);
    while (!q.empty()) {
        int cur = q.front();
        q.pop();
        if (cur == targetMask) {
            return dist[cur];
        }
        for (int i = 1; i + 1 < n; ++i) {
            int left = (cur >> (i - 1)) & 1;
            int mid = (cur >> i) & 1;
            int right = (cur >> (i + 1)) & 1;
            if (left == right && mid != left) {
                int nextMask = cur ^ (1 << i);  // 翻转中间位
                if (dist[nextMask] == -1) {
                    dist[nextMask] = dist[cur] + 1;
                    q.push(nextMask);
                }
            }
        }
    }
    return -1;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int D;
    cin >> D;
    while (D--) {
        string target, start;
        cin >> target >> start;
        cout << solveBfs(target, start) << "\n";
    }
    return 0;
}
