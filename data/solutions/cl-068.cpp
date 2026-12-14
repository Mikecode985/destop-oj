#include <bits/stdc++.h>
using namespace std;
struct Dinic{
  struct E{ int to; long long cap; int rev; };
  vector<vector<E>> g; vector<int> level, iter;
  Dinic(int n): g(n), level(n), iter(n) {}
  void add(int u,int v,long long c){ g[u].push_back({v,c,(int)g[v].size()}); g[v].push_back({u,0,(int)g[u].size()-1}); }
  bool bfs(int s,int t){ fill(level.begin(), level.end(), -1); queue<int> q; level[s]=0; q.push(s);
    while(!q.empty()){ int u=q.front(); q.pop();
      for(auto&e:g[u]) if(e.cap>0 && level[e.to]<0){ level[e.to]=level[u]+1; q.push(e.to); } }
    return level[t]>=0; }
  long long dfs(int u,int t,long long f){ if(u==t) return f;
    for(int &i=iter[u]; i<(int)g[u].size(); i++){ E&e=g[u][i];
      if(e.cap>0 && level[e.to]==level[u]+1){ long long d=dfs(e.to,t,min(f,e.cap));
        if(d>0){ e.cap-=d; g[e.to][e.rev].cap+=d; return d; } } }
    return 0; }
  long long maxflow(int s,int t){ long long flow=0;
    while(bfs(s,t)){ fill(iter.begin(), iter.end(), 0);
      long long f; while((f=dfs(s,t,LLONG_MAX/4))>0) flow+=f; }
    return flow; }
};
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,s,t; cin>>n>>m>>s>>t; Dinic din(n+1);
  if(s==t){ cout<<0<<"\n"; return 0; }
  for(int i=0;i<m;i++){ int u,v; long long w; cin>>u>>v>>w; din.add(u,v,w); }
  cout<<din.maxflow(s,t)<<"\n"; return 0; }
