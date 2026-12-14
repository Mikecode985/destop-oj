// 练 11-1 爬山（第 15 届 2024 省赛 B 组 G 题）
// 两种魔法都优先作用于当前最高的山；同一座山上先开方再减半结果更小。
#include <bits/stdc++.h>
using namespace std;

using int64 = long long;

int64 integerSqrt(int64 x) {
    int64 r = static_cast<int64>(sqrtl(static_cast<long double>(x)));
    while ((r + 1) * (r + 1) <= x) ++r;  // 修正浮点开方误差
    while (r * r > x) --r;
    return r;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步，n 可达 1e5
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    int n, P, Q;
    cin >> n >> P >> Q;
    priority_queue<int64> heap;
    int64 total = 0;
    for (int i = 0; i < n; ++i) {
        int64 h;
        cin >> h;
        heap.push(h);
        total += h;
    }
    for (int t = 0; t < P; ++t) {
        int64 h = heap.top();
        heap.pop();
        int64 next = integerSqrt(h);  // 第一种魔法：H -> floor(sqrt(H))
        total -= h - next;
        heap.push(next);
    }
    for (int t = 0; t < Q; ++t) {
        int64 h = heap.top();
        heap.pop();
        int64 next = h / 2;  // 第二种魔法：H -> floor(H/2)
        total -= h - next;
        heap.push(next);
    }
    cout << total << "\n";
    return 0;
}
