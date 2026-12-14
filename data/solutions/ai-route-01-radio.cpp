#include <bits/stdc++.h>
using namespace std;

int main() {
    ios::sync_with_stdio(false);
    cin.tie(nullptr);
    int n;
    cin >> n;
    vector<int> requests(n);
    unordered_map<int, int> count;
    count.reserve(n);
    for (int& song : requests) {
        cin >> song;
        ++count[song];
    }
    int winner = requests.front();
    for (int song : requests) {
        if (count[song] > count[winner]) winner = song;
    }
    cout << winner << '\n';
    return 0;
}
