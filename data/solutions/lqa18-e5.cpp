// 例 18-5 棋盘翻牌最少操作（原创·仿真题，模拟赋分 5 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// n×m 棋盘每格为 0 或 1；在某格操作一次，会把该格及其上、下、左、右相邻格同时翻转（0↔1）。
// 求把棋盘全部变成 0 所需的最少操作次数，无法完成输出 -1。
// 把整个棋盘编码成一个整数状态（第 i 位对应第 i 格），用 dist 数组去重；
// 队列 BFS 每次对一个格子做一次翻转，首次到达全 0 状态的层数就是最少操作数。
#include <bits/stdc++.h>
using namespace std;

const int DX4[4] = {-1, 0, 1, 0};
const int DY4[4] = {0, -1, 0, 1};

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, m;
    cin >> n >> m;
    int cells = n * m;
    int startState = 0;
    for (int i = 0; i < cells; ++i) {
        char c;
        cin >> c;  // 逐字符读入，"111" 与 "1 1 1" 两种写法都能接受
        if (c == '1') {
            startState |= (1 << i);
        }
    }

    // mask[i] 表示在第 i 格操作一次会翻转哪些位（自身加四邻）。
    vector<int> mask(cells, 0);
    for (int i = 0; i < n; ++i) {
        for (int j = 0; j < m; ++j) {
            int id = i * m + j;
            mask[id] |= (1 << id);
            for (int d = 0; d < 4; ++d) {
                int ni = i + DX4[d];
                int nj = j + DY4[d];
                if (ni >= 0 && ni < n && nj >= 0 && nj < m) {
                    mask[id] |= (1 << (ni * m + nj));
                }
            }
        }
    }

    int totalStates = 1 << cells;  // n*m≤9，状态总数至多 512
    vector<int> dist(totalStates, -1);
    queue<int> q;
    dist[startState] = 0;
    q.push(startState);

    while (!q.empty()) {
        int state = q.front();
        q.pop();
        if (state == 0) {
            break;  // 全 0 目标状态首次出队，层数即最少操作数
        }
        for (int id = 0; id < cells; ++id) {
            int nextState = state ^ mask[id];  // 异或实现翻转
            if (dist[nextState] == -1) {
                dist[nextState] = dist[state] + 1;  // 同一状态只入队一次
                q.push(nextState);
            }
        }
    }

    cout << dist[0] << "\n";
    return 0;
}
