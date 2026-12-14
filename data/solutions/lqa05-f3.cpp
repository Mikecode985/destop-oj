#include <bits/stdc++.h>
using namespace std;
int main() {
    string s = "2022";
    long long value = 0;
    for (char ch : s) value = value * 9 + (ch - '0');
    cout << value << "\n";
    return 0;
}
