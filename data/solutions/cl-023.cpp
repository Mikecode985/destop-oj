#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<vector<int>> g(n+1, vector<int>(n+1, 0));
  int x,y,v; while(cin>>x>>y>>v && (x||y||v)) g[x][y]=v;
  // dp[k][i][j]: 两条路径共走 k 步(从2到2n)，第一条在第 i 行，第二条在第 j 行
  vector<vector<int>> dp(n+1, vector<int>(n+1, -1)), nd;
  dp[1][1]=g[1][1];
  for(int k=3;k<=2*n;k++){
    nd.assign(n+1, vector<int>(n+1, -1));
    for(int i=1;i<=n;i++) for(int j=1;j<=n;j++){
      if(dp[i][j]<0) continue;
      int c1=(k-1)-i, c2=(k-1)-j;
      if(c1<1||c1>n||c2<1||c2>n) continue;
      for(int di=0;di<=1;di++) for(int dj=0;dj<=1;dj++){
        int ni=i+di, nj=j+dj, nc1=c1+1-di, nc2=c2+1-dj;
        if(ni>n||nj>n||nc1<1||nc1>n||nc2<1||nc2>n) continue;
        int add=g[ni][nc1]+(ni==nj&&nc1==nc2?0:g[nj][nc2]);
        nd[ni][nj]=max(nd[ni][nj], dp[i][j]+add);
      }
    }
    dp=nd;
  }
  cout<<dp[n][n]<<"\n"; return 0; }
