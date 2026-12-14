#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m; vector<long long> dp(n, 0); dp[0]=1;
  for(int t=0;t<m;t++){ vector<long long> nd(n, 0);
    for(int i=0;i<n;i++){ nd[(i+1)%n]+=dp[i]; nd[(i+n-1)%n]+=dp[i]; }
    dp=nd; }
  cout<<dp[0]<<"\n"; return 0; }
