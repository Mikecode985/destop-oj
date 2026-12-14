// 结果填空 11-2 用可放天平两侧的砝码称出 1..10，最少需要 3 个，答案 3。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前 flush 输入缓冲
    const long long target = 10;
    long long reach = 0;
    int k = 0;
    while (reach < target) {
        reach = reach * 3 + 1;  // 1、3、9 依次把可称范围扩到 1、4、13
        ++k;
    }
    cout << k << "\n";  // 3
    return 0;
}
