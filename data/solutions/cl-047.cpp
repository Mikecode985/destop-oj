#include <bits/stdc++.h>
using namespace std;
const int MOD=100003;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<vector<int>> g(n+1);
  for(int i=0;i<m;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  vector<int> dist(n+1, -1); vector<long long> cnt(n+1, 0);
  queue<int> q; dist[1]=0; cnt[1]=1; q.push(1);
  while(!q.empty()){ int u=q.front(); q.pop();
    for(int v:g[u]){
      if(dist[v]<0){ dist[v]=dist[u]+1; cnt[v]=cnt[u]; q.push(v); }
      else if(dist[v]==dist[u]+1) cnt[v]=(cnt[v]+cnt[u])%MOD;
    } }
  for(int i=1;i<=n;i++) cout<<cnt[i]%MOD<<"\n";
  return 0; }
