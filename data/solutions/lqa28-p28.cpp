// 练 28-4 冷热数据队列（第 16 届（2025）蓝桥杯软件赛 C/C++ 大学 C 组 试题 E，真题；
// 洛谷 P12166 / dotcpp 3347）
// q1 热队列容量 n1、q2 冷队列容量 n2。访问 p：不在队列则插入 q2 首部（满则淘汰 q2 尾部）；
// 已在 q1 则移到 q1 首部；已在 q2 则移到 q1 首部，q1 满时把被淘汰的 q1 尾部移到 q2 首部。
// 用 list 维护顺序，unordered_map 记录每个页所在队列与迭代器，做到 O(1) 查找与移动。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n1, n2;
    cin >> n1 >> n2;
    int m;
    cin >> m;

    list<int> q1, q2;
    unordered_map<int, int> which;                 // 1 表示 q1，2 表示 q2
    unordered_map<int, list<int>::iterator> pos;   // 页在对应 list 中的迭代器

    for (int i = 0; i < m; ++i) {
        int p;
        cin >> p;
        auto found = which.find(p);
        if (found == which.end()) {
            // 不在两个队列：插入 q2 首部，q2 满则淘汰尾部。
            if ((int)q2.size() == n2) {
                int old = q2.back();
                q2.pop_back();
                which.erase(old);
                pos.erase(old);
            }
            q2.push_front(p);
            pos[p] = q2.begin();
            which[p] = 2;
        } else if (found->second == 1) {
            // 已在 q1：移到 q1 首部。
            q1.erase(pos[p]);
            q1.push_front(p);
            pos[p] = q1.begin();
        } else {
            // 已在 q2：从 q2 删除，再插入 q1 首部；q1 满则把尾部移到 q2 首部。
            q2.erase(pos[p]);
            which.erase(p);
            pos.erase(p);
            if ((int)q1.size() == n1) {
                int moved = q1.back();
                q1.pop_back();
                which.erase(moved);
                pos.erase(moved);
                q2.push_front(moved);
                pos[moved] = q2.begin();
                which[moved] = 2;
            }
            q1.push_front(p);
            pos[p] = q1.begin();
            which[p] = 1;
        }
    }

    auto printQueue = [](const list<int>& q) {
        bool first = true;
        for (int x : q) {
            if (!first) {
                cout << " ";
            }
            cout << x;
            first = false;
        }
        cout << "\n";
    };
    printQueue(q1);
    printQueue(q2);
    return 0;
}
