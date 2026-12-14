// 练 21-2 求先序排列（NOIP 2001 普及组，洛谷 P1030，外部模板题，非蓝桥杯真题；时限 1 s、内存 125 MB）
// 给定二叉树的中序与后序排列（大写字母、节点数不超过 8），还原并输出先序排列。
// 后序最后一个字符是当前子树根；在中序中找到它，左侧为左子树、右侧为右子树，递归还原。
#include <bits/stdc++.h>
using namespace std;

string inorder;
string postorder;

string build(int inLeft, int inRight, int postLeft, int postRight) {
    if (inLeft > inRight) {
        return "";
    }
    char root = postorder[postRight];
    int k = inLeft;
    while (inorder[k] != root) {
        ++k;
    }
    int leftLength = k - inLeft;

    string result;
    result.push_back(root);
    result += build(inLeft, k - 1, postLeft, postLeft + leftLength - 1);
    result += build(k + 1, inRight, postLeft + leftLength, postRight - 1);
    return result;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    cin >> inorder >> postorder;
    cout << build(0, static_cast<int>(inorder.size()) - 1,
                  0, static_cast<int>(postorder.size()) - 1)
         << "\n";
    return 0;
}
