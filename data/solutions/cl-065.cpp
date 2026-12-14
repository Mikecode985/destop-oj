#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,s; cin>>n>>m>>s;
  vector<vector<int>> g(n+1);
  for(int i=0;i<n-1;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  const int LOG=18;
  vector<vector<int>> up(LOG, vector<int>(n+1, 0));
  vector<int> dep(n+1, 0), order; order.reserve(n);
  vector<char> vis(n+1, 0);
  queue<int> q; q.push(s); vis[s]=1; up[0][s]=s;
  while(!q.empty()){ int u=q.front(); q.pop(); order.push_back(u);
    for(int v:g[u]) if(!vis[v]){ vis[v]=1; up[0][v]=u; dep[v]=dep[u]+1; q.push(v); } }
  for(int k=1;k<LOG;k++) for(int u=1;u<=n;u++) up[k][u]=up[k-1][up[k-1][u]];
  auto lca=[&](int a,int b){
    if(dep[a]<dep[b]) swap(a,b);
    int diff=dep[a]-dep[b];
    for(int k=0;k<LOG;k++) if(diff>>k&1) a=up[k][a];
    if(a==b) return a;
    for(int k=LOG-1;k>=0;k--) if(up[k][a]!=up[k][b]){ a=up[k][a]; b=up[k][b]; }
    return up[0][a]; };
  while(m--){ int a,b; cin>>a>>b; cout<<lca(a,b)<<"\n"; }
  return 0; }
