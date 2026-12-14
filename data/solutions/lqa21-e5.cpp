// 例 21-5 红黑树（第 16 届（2025）蓝桥杯软件赛 C/C++ 大学 A 组 试题 D，真题；洛谷 P12141）
// 题面里的“红黑树”只是一套颜色规则模拟，不实现平衡树旋转：根为红；红节点左孩红、右孩黑；
// 黑节点左孩黑、右孩红。输入第 ni 行第 ki 个节点，先换成堆式层序全局编号，再沿父节点回溯路径，
// 从根按规则自上而下确定颜色。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int m;
    cin >> m;
    while (m--) {
        long long row, pos;
        cin >> row >> pos;
        long long index = (1LL << (row - 1)) + pos - 1;  // 层序全局编号，根为 1

        vector<int> path;  // 0 表示左孩子，1 表示右孩子，顺序为从目标回溯到根
        long long x = index;
        while (x > 1) {
            path.push_back(static_cast<int>(x & 1LL));
            x >>= 1;
        }
        reverse(path.begin(), path.end());

        char color = 'R';  // 根节点为红色
        for (int dir : path) {
            if (color == 'R') {
                color = (dir == 0 ? 'R' : 'B');  // 红：左红右黑
            } else {
                color = (dir == 0 ? 'B' : 'R');  // 黑：左黑右红
            }
        }
        cout << (color == 'R' ? "RED" : "BLACK") << "\n";
    }
    return 0;
}
