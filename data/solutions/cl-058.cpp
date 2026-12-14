#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m;
  vector<int> v(m+1), w(m+1), q(m+1);
  for(int i=1;i<=m;i++) cin>>v[i]>>w[i]>>q[i];
  vector<vector<int>> att(m+1);
  for(int i=1;i<=m;i++) if(q[i]) att[q[i]].push_back(i);
  vector<long long> dp(n+1, 0);
  for(int i=1;i<=m;i++){
    if(q[i]) continue;
    vector<pair<int,long long>> choices;
    choices.push_back({v[i], 1LL*v[i]*w[i]});
    if(att[i].size()>=1) choices.push_back({v[i]+v[att[i][0]], 1LL*v[i]*w[i]+1LL*v[att[i][0]]*w[att[i][0]]});
    if(att[i].size()>=2){
      choices.push_back({v[i]+v[att[i][1]], 1LL*v[i]*w[i]+1LL*v[att[i][1]]*w[att[i][1]]});
      choices.push_back({v[i]+v[att[i][0]]+v[att[i][1]], 1LL*v[i]*w[i]+1LL*v[att[i][0]]*w[att[i][0]]+1LL*v[att[i][1]]*w[att[i][1]]});
    }
    for(int j=n;j>=0;j--){
      for(auto [cost,val]:choices) if(j>=cost) dp[j]=max(dp[j], dp[j-cost]+val);
    }
  }
  cout<<dp[n]<<"\n"; return 0; }
