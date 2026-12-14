#include <bits/stdc++.h>
using namespace std;
// 例 6-1 统计亮灯数并提取最低位：popcount 与 lowbit。
int main() {
    ios::sync_with_stdio(false);  // 关闭同步，保持全书统一输入写法
    cin.tie(nullptr);  // 解除 cin 与 cout 的绑定，省去每次输出前的刷新
    long long x;
    cin >> x;
    int lights = __builtin_popcountll(static_cast<unsigned long long>(x));
    long long lowbit = x & -x;  // 非负整数：保留最低位的 1，其余位清零
    cout << lights << "\n";
    cout << lowbit << "\n";
    return 0;
}
