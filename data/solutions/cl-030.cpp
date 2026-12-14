#include <bits/stdc++.h>
using namespace std;
int main(){ int V,n; cin>>V>>n; vector<bool> dp(V+1, false); dp[0]=true;
  for(int i=0;i<n;i++){ int v; cin>>v; for(int j=V;j>=v;j--) if(dp[j-v]) dp[j]=true; }
  for(int j=V;j>=0;j--) if(dp[j]){ cout<<V-j<<"\n"; return 0; }
  return 0; }
