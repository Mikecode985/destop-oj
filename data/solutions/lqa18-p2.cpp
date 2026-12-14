// 练 18-2 奇怪的电梯（洛谷 P1135，外部模板题，非蓝桥杯真题；时限 1 s、内存 128 MB）
// 大楼共 N 层，第 i 层有数字 Ki，在该层按“上”可到 i+Ki、按“下”可到 i-Ki（超出楼层则按钮失灵）；
// 求从 A 楼到 B 楼最少按几次按钮，无法到达输出 -1。
// 把每层楼看成一个节点、一次按钮看成一条边，楼层 BFS 求最少按钮次数；
// 这里 BFS 不限于网格，队列里存的是楼层编号。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n, a, b;
    cin >> n >> a >> b;
    vector<int> k(n + 1);
    for (int i = 1; i <= n; ++i) {
        cin >> k[i];
    }

    vector<int> dist(n + 1, -1);
    queue<int> q;
    dist[a] = 0;
    q.push(a);

    while (!q.empty()) {
        int cur = q.front();
        q.pop();
        if (cur == b) {
            break;  // 目标楼层首次出队，按钮次数最少
        }
        int up = cur + k[cur];
        int down = cur - k[cur];
        if (up <= n && dist[up] == -1) {
            dist[up] = dist[cur] + 1;
            q.push(up);
        }
        if (down >= 1 && dist[down] == -1) {
            dist[down] = dist[cur] + 1;
            q.push(down);
        }
    }

    cout << dist[b] << "\n";
    return 0;
}
