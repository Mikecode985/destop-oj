#include <bits/stdc++.h>
using namespace std;
int R,C; vector<vector<int>> h, memo;
int dfs(int i,int j){ if(memo[i][j]) return memo[i][j];
  int best=1; int dx[4]={1,-1,0,0}, dy[4]={0,0,1,-1};
  for(int d=0;d<4;d++){ int ni=i+dx[d], nj=j+dy[d];
    if(ni>=0&&ni<R&&nj>=0&&nj<C&&h[ni][nj]<h[i][j]) best=max(best, 1+dfs(ni,nj)); }
  return memo[i][j]=best; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  cin>>R>>C; h.assign(R, vector<int>(C)); memo.assign(R, vector<int>(C, 0));
  for(auto&row:h) for(auto&x:row) cin>>x;
  int best=0; for(int i=0;i<R;i++) for(int j=0;j<C;j++) best=max(best, dfs(i,j));
  cout<<best<<"\n"; return 0; }
