#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m,hx,hy; cin>>n>>m>>hx>>hy;
  vector<vector<long long>> dp(n+1, vector<long long>(m+1, 0));
  auto blocked=[&](int x,int y){
    if(x==hx&&y==hy) return true;
    int dx[8]={1,1,-1,-1,2,2,-2,-2}, dy[8]={2,-2,2,-2,1,-1,1,-1};
    for(int i=0;i<8;i++) if(x==hx+dx[i]&&y==hy+dy[i]) return true;
    return false; };
  for(int i=0;i<=n;i++) for(int j=0;j<=m;j++){
    if(blocked(i,j)) { dp[i][j]=0; continue; }
    if(i==0&&j==0){ dp[i][j]=1; continue; }
    dp[i][j]=(i?dp[i-1][j]:0)+(j?dp[i][j-1]:0);
  }
  cout<<dp[n][m]<<"\n"; return 0; }
