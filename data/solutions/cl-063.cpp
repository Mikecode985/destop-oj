#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<double> x(n), y(n);
  for(int i=0;i<n;i++) cin>>x[i]>>y[i];
  vector<vector<double>> d(n, vector<double>(n));
  vector<double> d0(n);
  for(int i=0;i<n;i++){ d0[i]=hypot(x[i], y[i]);
    for(int j=0;j<n;j++) d[i][j]=hypot(x[i]-x[j], y[i]-y[j]); }
  int full=1<<n; const double INF=1e18;
  vector<vector<double>> dp(full, vector<double>(n, INF));
  for(int i=0;i<n;i++) dp[1<<i][i]=d0[i];
  for(int mask=1;mask<full;mask++)
    for(int i=0;i<n;i++) if(mask>>i&1 && dp[mask][i]<INF/2)
      for(int j=0;j<n;j++) if(!(mask>>j&1))
        dp[mask|1<<j][j]=min(dp[mask|1<<j][j], dp[mask][i]+d[i][j]);
  double best=INF; for(int i=0;i<n;i++) best=min(best, dp[full-1][i]);
  cout<<fixed<<setprecision(2)<<best<<"\n"; return 0; }
