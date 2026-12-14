#include <bits/stdc++.h>
using namespace std;
vector<int> f, sz;
int find(int x){ while(f[x]!=x){ f[x]=f[f[x]]; x=f[x]; } return x; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; f.resize(n+1); sz.assign(n+1,1); iota(f.begin(), f.end(), 0);
  for(int i=0;i<m;i++){ int z,x,y; cin>>z>>x>>y; int a=find(x), b=find(y);
    if(z==1){ if(a!=b){ if(sz[a]<sz[b]) swap(a,b); f[b]=a; sz[a]+=sz[b]; } }
    else cout<<(a==b?'Y':'N')<<"\n";
  }
  return 0; }
