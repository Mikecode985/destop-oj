// 卷一 T4（原创·仿真，模拟赋分 15 分）：给定只含 ()[]{} 的字符串，判断括号是否正确配对：
// 每个右括号必须与最近一个尚未匹配的左括号同类，扫描结束后栈必须为空。合法输出 Yes，否则 No。
#include <bits/stdc++.h>
using namespace std;

bool isMatching(char left, char right) {
    return (left == '(' && right == ')') ||
           (left == '[' && right == ']') ||
           (left == '{' && right == '}');
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    string s;
    cin >> s;
    vector<char> stk;
    bool ok = true;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') {
            stk.push_back(c);
        } else {
            if (stk.empty() || !isMatching(stk.back(), c)) {
                ok = false;
                break;
            }
            stk.pop_back();
        }
    }
    if (ok && stk.empty()) {
        cout << "Yes\n";
    } else {
        cout << "No\n";
    }
    return 0;
}
