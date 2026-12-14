// 卷一 T2（原创·仿真，模拟赋分 10 分）：n 本图书，每本有编号 id 与厚度 pages，
// 按厚度升序排列；厚度相同时按编号升序排列，输出排序后的编号，空格分隔，行末无多余空格。
#include <bits/stdc++.h>
using namespace std;

struct Book {
    int id;
    int pages;
};

bool cmpBook(const Book& a, const Book& b) {
    if (a.pages != b.pages) {
        return a.pages < b.pages;
    }
    return a.id < b.id;
}

int main() {
    ios::sync_with_stdio(false);  // 关闭与 C 标准库的同步
    cin.tie(nullptr);             // 解绑 cin 与 cout，减少每次输入前的刷新

    int n;
    cin >> n;
    vector<Book> books(n);
    for (int i = 0; i < n; ++i) {
        cin >> books[i].id >> books[i].pages;
    }
    sort(books.begin(), books.end(), cmpBook);
    for (int i = 0; i < n; ++i) {
        if (i > 0) {
            cout << " ";
        }
        cout << books[i].id;
    }
    cout << "\n";
    return 0;
}
