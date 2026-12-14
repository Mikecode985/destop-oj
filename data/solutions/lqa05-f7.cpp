#include <bits/stdc++.h>
using namespace std;
int main() {
    int days[13] = {0, 31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31};
    int ans = 0;
    for (int m = 1; m <= 12; ++m)
        for (int d = 1; d <= days[m]; ++d) {
            char s[32];
            sprintf(s, "2022%02d%02d", m, d);
            for (int i = 0; i + 3 <= 8; ++i) {
                string t(s + i, 3);
                if (t == "012" || t == "123" || t == "234" || t == "345" ||
                    t == "456" || t == "567" || t == "678" || t == "789") {
                    ++ans;
                    break;
                }
            }
        }
    cout << ans << "\n";
    return 0;
}
