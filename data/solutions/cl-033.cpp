#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int r; cin>>r; vector<long long> dp(r+1, 0);
  for(int i=1;i<=r;i++){ vector<long long> nd(r+1, 0);
    for(int j=1;j<=i;j++){ long long x; cin>>x; nd[j]=max(dp[j-1], dp[j])+x; }
    dp=nd; }
  cout<<*max_element(dp.begin(), dp.end())<<"\n"; return 0; }
