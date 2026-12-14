// 例 13-5 消除游戏（第 13 届 2022 省赛 C/C++ 大学 C 组 G 题）
// 题面公式：对中心 i，若 S[i]==S[i-1] 且 S[i]!=S[i+1]，则 S[i]、S[i+1] 为边缘字符；
// 若 S[i-1]!=S[i] 且 S[i]==S[i+1]，则 S[i-1]、S[i] 也为边缘字符。
// 一轮内一次性删除全部边缘字符，删除后可能产生新的边缘字符，反复直到稳定。
// 用双向链表维护存活序列；队列只放“可能成为中心”的节点。每轮先基于轮初链表
// 统一标记，再统一解链删除，保证同轮删除互不影响。本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，|S| 可达 1e6
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    string s;
    cin >> s;
    int n = static_cast<int>(s.size());
    vector<int> pre(n), nxt(n);
    vector<char> alive(n, 1), mark(n, 0);
    for (int i = 0; i < n; ++i) {
        pre[i] = i - 1;
        nxt[i] = (i + 1 < n ? i + 1 : -1);
    }
    vector<int> q;
    q.reserve(3 * n + 5);
    for (int i = 0; i < n; ++i) {
        q.push_back(i);  // 初始所有节点都可能成为中心
    }
    int head = 0;
    int stamp = 0;
    while (true) {
        int roundEnd = static_cast<int>(q.size());  // 本轮只处理轮初已入队的节点
        vector<int> toDel;
        ++stamp;
        for (int k = head; k < roundEnd; ++k) {
            int x = q[k];
            if (!alive[x]) {
                continue;
            }
            int p = pre[x];
            int y = nxt[x];
            if (p == -1 || y == -1) {
                continue;  // 中心必须同时有左右邻居
            }
            // 条件一：S[x]==S[p] 且 S[x]!=S[y]，标记 x、y
            if (s[x] == s[p] && s[x] != s[y]) {
                if (mark[x] != stamp) {
                    mark[x] = stamp;
                    toDel.push_back(x);
                }
                if (mark[y] != stamp) {
                    mark[y] = stamp;
                    toDel.push_back(y);
                }
            }
            // 条件二：S[p]!=S[x] 且 S[x]==S[y]，标记 p、x
            if (s[p] != s[x] && s[x] == s[y]) {
                if (mark[p] != stamp) {
                    mark[p] = stamp;
                    toDel.push_back(p);
                }
                if (mark[x] != stamp) {
                    mark[x] = stamp;
                    toDel.push_back(x);
                }
            }
        }
        if (toDel.empty()) {
            break;  // 本轮没有边缘字符，序列已稳定
        }
        // 统一解链：先记录受影响的存活邻居，再把本轮节点从链表摘除
        vector<int> near;
        near.reserve(2 * toDel.size());
        for (int d : toDel) {
            if (!alive[d]) {
                continue;
            }
            alive[d] = 0;
            int p = pre[d];
            int y = nxt[d];
            if (p != -1 && alive[p]) {
                near.push_back(p);
            }
            if (y != -1 && alive[y]) {
                near.push_back(y);
            }
            if (p != -1) {
                nxt[p] = y;
            }
            if (y != -1) {
                pre[y] = p;
            }
        }
        // 只有邻居集合发生变化的节点才可能产生新的边缘字符，放入下一轮
        for (int z : near) {
            if (alive[z]) {
                q.push_back(z);
            }
        }
        head = roundEnd;
    }
    string ans;
    for (int i = 0; i < n; ++i) {
        if (alive[i]) {
            ans.push_back(s[i]);
        }
    }
    cout << (ans.empty() ? "EMPTY" : ans) << "\n";
    return 0;
}
