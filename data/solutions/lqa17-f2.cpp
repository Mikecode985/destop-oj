// 填 17-2（原创结果填空，仿真）：从集合 {1,2,3,4,5} 中选若干个数（每个至多一次），
// 使所选数之和恰好为 6，求子集个数。
// 手算：{1,5}、{2,4}、{1,2,3}，共 3 个；空集与单元素均不满足。
// 参考程序用“选 / 不选”两条递归路枚举全部子集并求和计数。
#include <bits/stdc++.h>
using namespace std;

const int VALUES[5] = {1, 2, 3, 4, 5};
int answer = 0;

void dfs(int index, int sum) {
    if (index == 5) {
        if (sum == 6) {
            ++answer;
        }
        return;
    }
    dfs(index + 1, sum);                  // 不选第 index 个数
    dfs(index + 1, sum + VALUES[index]); // 选第 index 个数
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    dfs(0, 0);
    cout << answer << "\n";  // 3
    return 0;
}
