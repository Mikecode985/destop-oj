#include <bits/stdc++.h>
using namespace std;
int main(){ int n,c; cin>>n>>c; vector<int> pos(n+1), w(n+1);
  for(int i=1;i<=n;i++) cin>>pos[i]>>w[i];
  vector<int> pre(n+1, 0); for(int i=1;i<=n;i++) pre[i]=pre[i-1]+w[i];
  const long long INF=LLONG_MAX/4;
  vector<vector<array<long long,2>>> dp(n+1, vector<array<long long,2>>(n+1, {INF, INF}));
  dp[c][c][0]=dp[c][c][1]=0;
  auto remain=[&](int l,int r){ return pre[n]-(pre[r]-pre[l-1]); };
  for(int len=2;len<=n;len++)
    for(int l=1;l+len-1<=n;l++){ int r=l+len-1;
      // 站在 l：上一步区间 [l+1,r]，人在 l+1(0) 或 r(1)
      if(l+1<=r){
        dp[l][r][0]=min(dp[l+1][r][0]+1LL*(pos[l+1]-pos[l])*remain(l+1,r),
                        dp[l+1][r][1]+1LL*(pos[r]-pos[l])*remain(l+1,r));
        dp[l][r][1]=min(dp[l][r-1][0]+1LL*(pos[r]-pos[l])*remain(l,r-1),
                        dp[l][r-1][1]+1LL*(pos[r]-pos[r-1])*remain(l,r-1));
      }
    }
  cout<<min(dp[1][n][0], dp[1][n][1])<<"\n"; return 0; }
