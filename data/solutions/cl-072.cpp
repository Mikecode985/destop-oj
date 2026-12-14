#include <bits/stdc++.h>
using namespace std;
struct Node{ int l, r, cnt; };
vector<Node> tr; vector<int> roots;
int build(int l,int r){ int id=tr.size(); tr.push_back({0,0,0});
  if(l<r){ int mid=(l+r)/2; tr[id].l=build(l,mid); tr[id].r=build(mid+1,r); }
  return id; }
int update(int prev,int l,int r,int pos){ int id=tr.size(); tr.push_back(tr[prev]); tr[id].cnt++;
  if(l<r){ int mid=(l+r)/2;
    if(pos<=mid) tr[id].l=update(tr[prev].l,l,mid,pos);
    else tr[id].r=update(tr[prev].r,mid+1,r,pos); }
  return id; }
int query(int u,int v,int l,int r,int k){ if(l==r) return l;
  int mid=(l+r)/2; int lc=tr[tr[v].l].cnt-tr[tr[u].l].cnt;
  if(k<=lc) return query(tr[u].l, tr[v].l, l, mid, k);
  return query(tr[u].r, tr[v].r, mid+1, r, k-lc); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<int> a(n); for(auto&x:a) cin>>x;
  vector<int> vals=a; sort(vals.begin(), vals.end()); vals.erase(unique(vals.begin(), vals.end()), vals.end());
  int M=vals.size();
  tr.reserve((n+1)*20); roots.assign(n+1, 0);
  roots[0]=build(1, M);
  for(int i=1;i<=n;i++){ int pos=lower_bound(vals.begin(), vals.end(), a[i-1])-vals.begin()+1;
    roots[i]=update(roots[i-1], 1, M, pos); }
  while(m--){ int l,r,k; cin>>l>>r>>k;
    int idx=query(roots[l-1], roots[r], 1, M, k);
    cout<<vals[idx-1]<<"\n"; }
  return 0; }
