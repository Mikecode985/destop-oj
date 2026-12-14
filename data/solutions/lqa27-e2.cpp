// 例 27-2 随机数据生成器与边界用例之 gen（原创仿真）。
// 用法：./ex27_2_gen <scale 0..4> <kind 0..4> <seed>
// scale 对应 n=1,2,10,100,1000；kind：0 空数组，1 单元素，2 全相同，3 逆序，4 随机。
// 空与单元素两种边界不依赖 scale，仍作为独立组合计入覆盖。
#include <bits/stdc++.h>
using namespace std;

int main(int argc, char* argv[]) {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int scale = (argc > 1 ? atoi(argv[1]) : 2);
    int kind = (argc > 2 ? atoi(argv[2]) : 4);
    unsigned seed = (argc > 3 ? static_cast<unsigned>(atoi(argv[3])) : 20261130u);
    const int scales[5] = {1, 2, 10, 100, 1000};

    int n;
    if (kind == 0) n = 0;                 // 空数组
    else if (kind == 1) n = 1;            // 单元素
    else n = scales[scale];

    mt19937 rng(seed);
    uniform_int_distribution<int> dist(1, 1000);
    vector<int> a(n);

    if (kind == 2) {
        int value = dist(rng);
        fill(a.begin(), a.end(), value);  // 全相同
    } else if (kind == 3) {
        for (int i = 0; i < n; ++i) a[i] = n - i;  // 逆序
    } else if (kind == 4) {
        for (int& x : a) x = dist(rng);    // 普通随机
    }
    // kind 0/1：n 为 0 或 1，单元素时 a[0] 保持默认 0，下面统一补一个随机值。
    if (kind == 1 && n == 1) a[0] = dist(rng);

    cout << n << "\n";
    if (n > 0) {
        for (int i = 0; i < n; ++i) {
            if (i > 0) cout << " ";
            cout << a[i];
        }
        cout << "\n";
    }
    return 0;
}
