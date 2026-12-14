#include <bits/stdc++.h>
using namespace std;
mt19937 rng(987654321);
struct Node{ int l, r, sz, val, pri; bool rev; };
vector<Node> t; int root=0;
int newNode(int v){ t.push_back({0,0,1,v,(int)rng(),false}); return (int)t.size()-1; }
void pull(int x){ t[x].sz=1+t[t[x].l].sz+t[t[x].r].sz; }
void push(int x){ if(x && t[x].rev){ swap(t[x].l, t[x].r);
    if(t[x].l) t[t[x].l].rev^=1; if(t[x].r) t[t[x].r].rev^=1; t[x].rev=false; } }
int merge(int a,int b){ if(!a||!b) return a+b;
  if(t[a].pri<t[b].pri){ push(a); t[a].r=merge(t[a].r, b); pull(a); return a; }
  push(b); t[b].l=merge(a, t[b].l); pull(b); return b; }
void split(int x,int k,int &a,int &b){ // a: 前 k 个
  if(!x){ a=b=0; return; }
  push(x);
  if(t[t[x].l].sz>=k){ b=x; split(t[x].l, k, a, t[x].l); pull(x); }
  else { a=x; split(t[x].r, k-t[t[x].l].sz-1, t[x].r, b); pull(x); } }
void out(int x, string &s){ if(!x) return; push(x);
  out(t[x].l, s); s+=to_string(t[x].val); s+=' '; out(t[x].r, s); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  t.push_back({0,0,0,0,0,false});
  int n,m; cin>>n>>m;
  for(int i=1;i<=n;i++) root=merge(root, newNode(i));
  while(m--){ int l,r; cin>>l>>r;
    int a,b,c; split(root, l-1, a, b); split(b, r-l+1, b, c);
    if(b) t[b].rev^=1;
    root=merge(merge(a,b), c); }
  string s; out(root, s); if(!s.empty()) s.pop_back();
  cout<<s<<"\n"; return 0; }
