#include <bits/stdc++.h>
using namespace std;
typedef vector<int> Big; // base 1e9, little endian
Big fromInt(long long x){ Big b; if(x==0) b.push_back(0); while(x){ b.push_back(x%1000000000); x/=1000000000; } return b; }
void trim(Big&b){ while(b.size()>1 && b.back()==0) b.pop_back(); }
Big mulSmall(const Big&a, int m){ Big c; long long carry=0;
  for(int d:a){ long long cur=1LL*d*m+carry; c.push_back(cur%1000000000); carry=cur/1000000000; }
  while(carry){ c.push_back(carry%1000000000); carry/=1000000000; } trim(c); return c; }
Big divSmall(const Big&a, int m){ Big c(a.size()); long long rem=0;
  for(int i=(int)a.size()-1;i>=0;i--){ long long cur=rem*1000000000+a[i]; c[i]=cur/m; rem=cur%m; }
  trim(c); return c; }
int cmp(const Big&a,const Big&b){ if(a.size()!=b.size()) return a.size()<b.size()?-1:1;
  for(int i=(int)a.size()-1;i>=0;i--) if(a[i]!=b[i]) return a[i]<b[i]?-1:1; return 0; }
string str(const Big&b){ string s=to_string(b.back());
  for(int i=(int)b.size()-2;i>=0;i--){ string t=to_string(b[i]); s+=string(9-t.size(),'0')+t; } return s; }
int main(){ int n; cin>>n; int ka,kb; cin>>ka>>kb;
  vector<pair<int,int>> a(n); for(auto&p:a) cin>>p.first>>p.second;
  sort(a.begin(), a.end(), [](const pair<int,int>&x,const pair<int,int>&y){
    return 1LL*x.first*x.second < 1LL*y.first*y.second; });
  Big prefix=fromInt(ka), best=fromInt(0);
  for(auto [x,y]:a){ Big cur=divSmall(prefix, y); if(cmp(cur,best)>0) best=cur; prefix=mulSmall(prefix, x); }
  cout<<str(best)<<"\n"; return 0; }
