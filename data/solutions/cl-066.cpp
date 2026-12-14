#include <bits/stdc++.h>
using namespace std;
int n,m; vector<vector<int>> g; vector<int> matchR; vector<char> used;
bool dfs(int u){ for(int v:g[u]) if(!used[v]){ used[v]=1;
    if(matchR[v]==0 || dfs(matchR[v])){ matchR[v]=u; return true; } }
  return false; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int e; cin>>n>>m>>e; g.assign(n+1, {});
  for(int i=0;i<e;i++){ int u,v; cin>>u>>v; g[u].push_back(v); }
  matchR.assign(m+1, 0); int ans=0;
  for(int u=1;u<=n;u++){ used.assign(m+1, 0); if(dfs(u)) ans++; }
  cout<<ans<<"\n"; return 0; }
