// 练 21-1 新二叉树（洛谷 P1305，外部模板题，非蓝桥杯真题；时限 1 s、内存 125 MB）
// 第一行 n，随后 n 行每行三个字符：节点、左孩子、右孩子，空节点用 * 表示；
// 数据保证第一条记录的首字符就是根。按“根左右”递归输出前序遍历。
#include <bits/stdc++.h>
using namespace std;

char leftChild[26];
char rightChild[26];
string answer;

void preorder(char u) {
    if (u == '*' || u == '\0') {
        return;
    }
    answer.push_back(u);
    preorder(leftChild[u - 'a']);
    preorder(rightChild[u - 'a']);
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    char root = '\0';
    for (int i = 0; i < n; ++i) {
        char node, left, right;
        cin >> node >> left >> right;
        if (i == 0) {
            root = node;
        }
        if (left != '*') {
            leftChild[node - 'a'] = left;
        }
        if (right != '*') {
            rightChild[node - 'a'] = right;
        }
    }

    preorder(root);
    cout << answer << "\n";
    return 0;
}
