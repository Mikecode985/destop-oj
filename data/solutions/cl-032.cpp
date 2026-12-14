#include <bits/stdc++.h>
using namespace std;
int main(){ int n,M; cin>>n>>M; vector<long long> dp(M+1, 0); dp[0]=1;
  for(int i=0;i<n;i++){ int a; cin>>a; for(int j=M;j>=a;j--) dp[j]+=dp[j-a]; }
  cout<<dp[M]<<"\n"; return 0; }
