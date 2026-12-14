#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    string tape, remaining;
    cin >> tape;
    for (char sticker : tape) {
        if (!remaining.empty() && remaining.back() == sticker) {
            remaining.pop_back();
        } else {
            remaining.push_back(sticker);
        }
    }
    cout << (remaining.empty() ? "EMPTY" : remaining) << '\n';
    return 0;
}
