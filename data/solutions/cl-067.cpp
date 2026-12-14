#include <bits/stdc++.h>
using namespace std;
int n, P; vector<vector<int>> g;
vector<int> par, dep, sz, heavy, head, dfn, rdfn, w;
vector<long long> tr, lz;
void build(int o,int l,int r){ if(l==r){ tr[o]=w[rdfn[l]]%P; return; }
  int mid=(l+r)/2; build(o*2,l,mid); build(o*2+1,mid+1,r); tr[o]=(tr[o*2]+tr[o*2+1])%P; }
void push(int o,int l,int r){ if(lz[o]){ int mid=(l+r)/2;
  tr[o*2]=(tr[o*2]+lz[o]*(mid-l+1))%P; lz[o*2]=(lz[o*2]+lz[o])%P;
  tr[o*2+1]=(tr[o*2+1]+lz[o]*(r-mid))%P; lz[o*2+1]=(lz[o*2+1]+lz[o])%P; lz[o]=0; } }
void upd(int o,int l,int r,int ql,int qr,long long k){
  if(ql<=l&&r<=qr){ tr[o]=(tr[o]+k*(r-l+1))%P; lz[o]=(lz[o]+k)%P; return; }
  push(o,l,r); int mid=(l+r)/2;
  if(ql<=mid) upd(o*2,l,mid,ql,qr,k);
  if(qr>mid) upd(o*2+1,mid+1,r,ql,qr,k);
  tr[o]=(tr[o*2]+tr[o*2+1])%P; }
long long qry(int o,int l,int r,int ql,int qr){
  if(ql<=l&&r<=qr) return tr[o];
  push(o,l,r); int mid=(l+r)/2; long long s=0;
  if(ql<=mid) s+=qry(o*2,l,mid,ql,qr);
  if(qr>mid) s+=qry(o*2+1,mid+1,r,ql,qr);
  return s%P; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int m, root; cin>>n>>m>>root>>P;
  w.resize(n+1); for(int i=1;i<=n;i++) cin>>w[i];
  g.assign(n+1, {});
  for(int i=0;i<n-1;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  par.assign(n+1,0); dep.assign(n+1,0); sz.assign(n+1,1); heavy.assign(n+1,0);
  vector<int> order; order.reserve(n); vector<char> vis(n+1,0);
  queue<int> q; q.push(root); vis[root]=1;
  while(!q.empty()){ int u=q.front(); q.pop(); order.push_back(u);
    for(int v:g[u]) if(!vis[v]){ vis[v]=1; par[v]=u; dep[v]=dep[u]+1; q.push(v); } }
  for(int i=(int)order.size()-1;i>=0;i--){ int u=order[i];
    if(par[u]) sz[par[u]]+=sz[u];
    for(int v:g[u]) if(v!=par[u] && (heavy[u]==0 || sz[v]>sz[heavy[u]])) heavy[u]=v; }
  head.assign(n+1,0); dfn.assign(n+1,0); rdfn.assign(n+1,0);
  int timer=0;
  vector<pair<int,int>> stk{{root, root}};
  while(!stk.empty()){ auto [u,h]=stk.back(); stk.pop_back();
    for(int x=u; x; x=heavy[x]){ head[x]=h; dfn[x]=++timer; rdfn[timer]=x;
      for(int v:g[x]) if(v!=par[x] && v!=heavy[x]) stk.push_back({v, v}); } }
  tr.assign(4*n+4, 0); lz.assign(4*n+4, 0); build(1,1,n);
  auto pathUpd=[&](int x,int y,long long k){ k%=P;
    while(head[x]!=head[y]){ if(dep[head[x]]<dep[head[y]]) swap(x,y);
      upd(1,1,n,dfn[head[x]],dfn[x],k); x=par[head[x]]; }
    if(dep[x]>dep[y]) swap(x,y); upd(1,1,n,dfn[x],dfn[y],k); };
  auto pathQry=[&](int x,int y){ long long s=0;
    while(head[x]!=head[y]){ if(dep[head[x]]<dep[head[y]]) swap(x,y);
      s+=qry(1,1,n,dfn[head[x]],dfn[x]); x=par[head[x]]; }
    if(dep[x]>dep[y]) swap(x,y); s+=qry(1,1,n,dfn[x],dfn[y]); return s%P; };
  while(m--){ int op; cin>>op;
    if(op==1){ int x,y; long long z; cin>>x>>y>>z; pathUpd(x,y,z); }
    else if(op==2){ int x,y; cin>>x>>y; cout<<pathQry(x,y)<<"\n"; }
    else if(op==3){ int x; long long z; cin>>x>>z; upd(1,1,n,dfn[x],dfn[x]+sz[x]-1,z%P); }
    else { int x; cin>>x; cout<<qry(1,1,n,dfn[x],dfn[x]+sz[x]-1)<<"\n"; } }
  return 0; }
