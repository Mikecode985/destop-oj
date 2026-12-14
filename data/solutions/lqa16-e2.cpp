// 例 16-2 杨辉三角求组合数（原创·仿真例题，模拟赋分 10 分，时限 1 s，内存 256 MB）
// 输入 n m（0 <= m <= n <= 1000），输出 C(n,m) 对 1000000007 取模。
// 杨辉递推：C(i,0)=C(i,i)=1，C(i,j)=C(i-1,j-1)+C(i-1,j)，全程取模。
#include <bits/stdc++.h>
using namespace std;

const long long MOD = 1000000007LL;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout

    int n, m;
    cin >> n >> m;
    if (m < 0 || m > n) {
        cout << 0 << "\n";  // 非法下标对应的组合数约定为 0
        return 0;
    }

    vector<vector<long long>> c(n + 1, vector<long long>(n + 1, 0));
    for (int i = 0; i <= n; ++i) {
        c[i][0] = 1;
        c[i][i] = 1;
        for (int j = 1; j < i; ++j) {
            c[i][j] = (c[i - 1][j - 1] + c[i - 1][j]) % MOD;
        }
    }

    cout << c[n][m] << "\n";
    return 0;
}
