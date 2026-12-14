// 练 28-2 挖矿（第 15 届（2024）蓝桥杯软件赛 C/C++ 大学 C 组 试题，真题；
// 试题字母以当年试卷为准，洛谷 P10904 / dotcpp 3241）
// 数轴从 0 出发，每步向左或向右移动 1，路过矿洞挖 1 块且不重复，移动距离不超过 m。
// 排序后分左侧负坐标与右侧正坐标；最优路线覆盖区间 [L,R]：先左后右代价 2x+y，
// 先右后左代价 x+2y，其中 x 为左侧最远深度、y 为右侧最远深度，双指针计数。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    long long m;
    cin >> n >> m;
    vector<long long> leftAbs;
    vector<long long> rightPos;
    int zeroCount = 0;
    for (int i = 0; i < n; ++i) {
        long long a;
        cin >> a;
        if (a < 0) {
            leftAbs.push_back(-a);
        } else if (a > 0) {
            rightPos.push_back(a);
        } else {
            ++zeroCount;
        }
    }
    sort(leftAbs.begin(), leftAbs.end());
    sort(rightPos.begin(), rightPos.end());

    long long answer = zeroCount;

    // 先左后右：0 -> -x -> +y，总路程 2x + y。
    for (long long x : leftAbs) {
        if (2 * x > m) {
            break;
        }
        long long y = m - 2 * x;
        int leftCount = upper_bound(leftAbs.begin(), leftAbs.end(), x) - leftAbs.begin();
        int rightCount = upper_bound(rightPos.begin(), rightPos.end(), y) - rightPos.begin();
        answer = max(answer, (long long)zeroCount + leftCount + rightCount);
    }
    {
        long long y = m;
        int rightCount = upper_bound(rightPos.begin(), rightPos.end(), y) - rightPos.begin();
        answer = max(answer, (long long)zeroCount + rightCount);
    }

    // 先右后左：0 -> +y -> -x，总路程 x + 2y。
    for (long long y : rightPos) {
        if (2 * y > m) {
            break;
        }
        long long x = m - 2 * y;
        int rightCount = upper_bound(rightPos.begin(), rightPos.end(), y) - rightPos.begin();
        int leftCount = upper_bound(leftAbs.begin(), leftAbs.end(), x) - leftAbs.begin();
        answer = max(answer, (long long)zeroCount + leftCount + rightCount);
    }
    {
        long long x = m;
        int leftCount = upper_bound(leftAbs.begin(), leftAbs.end(), x) - leftAbs.begin();
        answer = max(answer, (long long)zeroCount + leftCount);
    }

    cout << answer << "\n";
    return 0;
}
