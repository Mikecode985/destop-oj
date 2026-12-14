#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m; vector<long long> dp(n+1, 0);
  for(int i=0;i<m;i++){ long long v,w; cin>>v>>w;
    for(int j=n;j>=v;j--) dp[j]=max(dp[j], dp[j-v]+v*w); }
  cout<<dp[n]<<"\n"; return 0; }
