// 结果填空 13-1（原创·仿真题，模拟赋分）
// 给定字符串 aabbcde，最少删除多少个字符，才能把剩余字符重排成回文串。
// 回文串至多一个字符出现奇数次；奇频次字符数为 k 时，最少删除 max(0, k-1) 个。
// 本章字符串下标一律 0 起。
#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);  // 解绑 cin 与 cout，避免每次输出前刷新输入缓冲
    string s = "aabbcde";
    int cnt[26] = {0};
    for (char ch : s) {
        ++cnt[ch - 'a'];
    }
    int odd = 0;
    for (int x : cnt) {
        if (x % 2 == 1) {
            ++odd;
        }
    }
    cout << max(0, odd - 1) << "\n";
    return 0;
}
