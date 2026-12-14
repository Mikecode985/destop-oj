// 填 17-1（原创结果填空，仿真）：用 1、2、3、4 四个数字组成各位互不相同的三位数，
// 求共有多少个。百位 4 种、十位 3 种、个位 2 种，4*3*2 = 24。
// 参考程序用全排列回溯枚举 P(4,3) 并计数，与公式互证。
#include <bits/stdc++.h>
using namespace std;

const int DIGITS[4] = {1, 2, 3, 4};
bool used[4];
int path[3];
int answer = 0;

void dfs(int depth) {
    if (depth == 3) {
        ++answer;  // 已选出三位，构成一个合法三位数
        return;
    }
    for (int i = 0; i < 4; ++i) {
        if (used[i]) {
            continue;
        }
        used[i] = true;
        path[depth] = DIGITS[i];
        dfs(depth + 1);
        used[i] = false;  // 状态恢复：撤销当前位选择
    }
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    dfs(0);
    cout << answer << "\n";  // 24
    return 0;
}
