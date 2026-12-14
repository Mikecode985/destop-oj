// 练 18-3 八数码难题（洛谷 P1379，外部模板题，非蓝桥杯真题；时限 1 s、内存 125 MB）
// 3×3 棋盘上有 1~8 八个棋子和一个空格 0，空格相邻的棋子可移入空格；
// 给定初始布局（一行九个数字），求移动到目标布局 123804765 的最少步数，数据保证可达。
// 把整个布局字符串作为队列状态，用 unordered_map 记录每个状态的最少步数；
// 每次找到空格，与上、下、左、右相邻格交换得到新状态，状态去重后入队。
#include <bits/stdc++.h>
using namespace std;

const int DX4[4] = {-1, 1, 0, 0};
const int DY4[4] = {0, 0, -1, 1};
const string GOAL = "123804765";

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string start;
    for (int i = 0; i < 9; ++i) {
        char c;
        cin >> c;  // 逐字符读入，"283104765" 与带空格写法都能接受
        start.push_back(c);
    }

    unordered_map<string, int> dist;
    queue<string> q;
    dist[start] = 0;
    q.push(start);

    while (!q.empty()) {
        string state = q.front();
        q.pop();
        if (state == GOAL) {
            break;  // 目标状态首次出队，步数最少
        }
        int blank = static_cast<int>(state.find('0'));
        int bx = blank / 3;
        int by = blank % 3;
        for (int d = 0; d < 4; ++d) {
            int nx = bx + DX4[d];
            int ny = by + DY4[d];
            if (nx < 0 || nx >= 3 || ny < 0 || ny >= 3) {
                continue;
            }
            int nextBlank = nx * 3 + ny;
            string nextState = state;
            swap(nextState[blank], nextState[nextBlank]);  // 空格与相邻棋子交换
            if (dist.find(nextState) == dist.end()) {
                dist[nextState] = dist[state] + 1;  // 同一布局只入队一次
                q.push(nextState);
            }
        }
    }

    // dist[GOAL] 若不存在会被默认插入 0，不可达时会误报 0 步，这里显式判一次
    cout << (dist.find(GOAL) == dist.end() ? -1 : dist[GOAL]) << "\n";
    return 0;
}
