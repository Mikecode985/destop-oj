// 例 17-4 数字填格（原创·仿真题，模拟赋分 10 分｜时限（仿真）1 s｜内存（仿真）256 MB）
// 有 m 个连续格子，每个格子从 1..d 中选一个数字（允许重复），
// 要求相邻两个格子的数字之和不超过 limit，即 a[i] + a[i+1] <= limit。
// 求满足条件的填法总数。
// 逐格回溯：填第 pos 格时只需要知道上一格数字 prev；不满足相邻约束的分支立即剪掉，
// 这是可行性剪枝——该分支无论后面怎么填都不可能合法。
#include <bits/stdc++.h>
using namespace std;

int m, d, limitSum;
long long answer = 0;

// pos 为当前要填的格子下标（从 0 开始），prev 为上一格数字，首格用 0 表示无约束。
void dfs(int pos, int prev) {
    if (pos == m) {
        ++answer;  // m 格全部填完且每对相邻都合法
        return;
    }
    for (int value = 1; value <= d; ++value) {
        if (pos > 0 && prev + value > limitSum) {
            continue;  // 相邻和超限，该取值不可行，剪枝
        }
        dfs(pos + 1, value);
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    cin >> m >> d >> limitSum;
    dfs(0, 0);
    cout << answer << "\n";
    return 0;
}
