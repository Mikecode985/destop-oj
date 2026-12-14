#include <bits/stdc++.h>
using namespace std;
int n,m; vector<vector<int>> g; vector<int> dfn, low; vector<char> cut; int timer=0;
void tarjan(int u,int root){ dfn[u]=low[u]=++timer; int child=0;
  for(int v:g[u]){
    if(!dfn[v]){ child++; tarjan(v, root); low[u]=min(low[u], low[v]);
      if(u!=root && low[v]>=dfn[u]) cut[u]=1; }
    else low[u]=min(low[u], dfn[v]); }
  if(u==root && child>=2) cut[u]=1; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  cin>>n>>m; g.assign(n+1, {}); dfn.assign(n+1, 0); low.assign(n+1, 0); cut.assign(n+1, 0);
  for(int i=0;i<m;i++){ int x,y; cin>>x>>y; if(x==y) continue; g[x].push_back(y); g[y].push_back(x); }
  for(int i=1;i<=n;i++) if(!dfn[i]) tarjan(i, i);
  vector<int> ans; for(int i=1;i<=n;i++) if(cut[i]) ans.push_back(i);
  cout<<ans.size()<<"\n";
  for(size_t i=0;i<ans.size();i++) cout<<ans[i]<<" \n"[i+1==ans.size()];
  return 0; }
