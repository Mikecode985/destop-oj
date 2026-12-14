#include <bits/stdc++.h>
using namespace std;
vector<int> f;
int find(int x){ return f[x]==x?x:f[x]=find(f[x]); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,p; cin>>n>>m>>p; f.resize(n+1); iota(f.begin(), f.end(), 0);
  for(int i=0;i<m;i++){ int a,b; cin>>a>>b; f[find(a)]=find(b); }
  for(int i=0;i<p;i++){ int a,b; cin>>a>>b; cout<<(find(a)==find(b)?"Yes":"No")<<"\n"; }
  return 0; }
