#include <bits/stdc++.h>
using namespace std;
mt19937 rng(123456789);
struct Node{ int l, r, key, pri, cnt, sz; };
vector<Node> t; int root=0;
int newNode(int key){ t.push_back({0,0,key,(int)rng(),1,1}); return (int)t.size()-1; }
void pull(int x){ t[x].sz=t[x].cnt+t[t[x].l].sz+t[t[x].r].sz; }
void split(int x,int key,int &a,int &b){ // a: <key, b: >=key
  if(!x){ a=b=0; return; }
  if(t[x].key<key){ a=x; split(t[x].r, key, t[x].r, b); pull(x); }
  else { b=x; split(t[x].l, key, a, t[x].l); pull(x); } }
int merge(int a,int b){ if(!a||!b) return a+b;
  if(t[a].pri<t[b].pri){ t[a].r=merge(t[a].r, b); pull(a); return a; }
  t[b].l=merge(a, t[b].l); pull(b); return b; }
void insert(int key){ int a,b; split(root, key, a, b);
  int c,d; split(b, key+1, c, d);
  if(c) { t[c].cnt++; pull(c); } else c=newNode(key);
  root=merge(merge(a,c), d); }
void erase(int key){ int a,b; split(root, key, a, b);
  int c,d; split(b, key+1, c, d);
  if(c){ if(t[c].cnt>1){ t[c].cnt--; pull(c); } else c=0; }
  root=merge(merge(a,c), d); }
int rankOf(int key){ int a,b; split(root, key, a, b); int r=t[a].sz+1; root=merge(a,b); return r; }
int kth(int k){ int x=root;
  while(x){ if(k<=t[t[x].l].sz) x=t[x].l;
    else if(k<=t[t[x].l].sz+t[x].cnt) return t[x].key;
    else { k-=t[t[x].l].sz+t[x].cnt; x=t[x].r; } }
  return 0; }
int pred(int key){ int x=root, ans=INT_MIN;
  while(x){ if(t[x].key<key){ ans=t[x].key; x=t[x].r; } else x=t[x].l; } return ans; }
int succ(int key){ int x=root, ans=INT_MAX;
  while(x){ if(t[x].key>key){ ans=t[x].key; x=t[x].l; } else x=t[x].r; } return ans; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  t.push_back({0,0,0,0,0,0}); // 0 号空节点
  int n; cin>>n;
  while(n--){ int op,x; cin>>op>>x;
    if(op==1) insert(x);
    else if(op==2) erase(x);
    else if(op==3) cout<<rankOf(x)<<"\n";
    else if(op==4) cout<<kth(x)<<"\n";
    else if(op==5) cout<<pred(x)<<"\n";
    else cout<<succ(x)<<"\n"; }
  return 0; }
