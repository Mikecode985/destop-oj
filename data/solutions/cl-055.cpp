#include <bits/stdc++.h>
using namespace std;
int n; vector<long long> tr, lz;
void build(int o,int l,int r, const vector<long long>&a){
  if(l==r){ tr[o]=a[l]; return; }
  int mid=(l+r)/2; build(o*2,l,mid,a); build(o*2+1,mid+1,r,a); tr[o]=tr[o*2]+tr[o*2+1]; }
void push(int o,int l,int r){ if(lz[o]){ int mid=(l+r)/2;
  tr[o*2]+=lz[o]*(mid-l+1); lz[o*2]+=lz[o];
  tr[o*2+1]+=lz[o]*(r-mid); lz[o*2+1]+=lz[o]; lz[o]=0; } }
void upd(int o,int l,int r,int ql,int qr,long long k){
  if(ql<=l&&r<=qr){ tr[o]+=k*(r-l+1); lz[o]+=k; return; }
  push(o,l,r); int mid=(l+r)/2;
  if(ql<=mid) upd(o*2,l,mid,ql,qr,k);
  if(qr>mid) upd(o*2+1,mid+1,r,ql,qr,k);
  tr[o]=tr[o*2]+tr[o*2+1]; }
long long qry(int o,int l,int r,int ql,int qr){
  if(ql<=l&&r<=qr) return tr[o];
  push(o,l,r); int mid=(l+r)/2; long long s=0;
  if(ql<=mid) s+=qry(o*2,l,mid,ql,qr);
  if(qr>mid) s+=qry(o*2+1,mid+1,r,ql,qr);
  return s; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int m; cin>>n>>m; vector<long long> a(n+1); for(int i=1;i<=n;i++) cin>>a[i];
  tr.assign(4*n+4, 0); lz.assign(4*n+4, 0); build(1,1,n,a);
  for(int i=0;i<m;i++){ int op; cin>>op;
    if(op==1){ int x,y; long long k; cin>>x>>y>>k; upd(1,1,n,x,y,k); }
    else { int x,y; cin>>x>>y; cout<<qry(1,1,n,x,y)<<"\n"; } }
  return 0; }
