#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,k; cin>>n>>k; vector<long long> a(n); for(auto&x:a) cin>>x;
  deque<int> qmin, qmax;
  string out1, out2;
  for(int i=0;i<n;i++){
    while(!qmin.empty() && qmin.front()<=i-k) qmin.pop_front();
    while(!qmax.empty() && qmax.front()<=i-k) qmax.pop_front();
    while(!qmin.empty() && a[qmin.back()]>=a[i]) qmin.pop_back();
    while(!qmax.empty() && a[qmax.back()]<=a[i]) qmax.pop_back();
    qmin.push_back(i); qmax.push_back(i);
    if(i>=k-1){ out1+=to_string(a[qmin.front()]); out1+=' ';
                out2+=to_string(a[qmax.front()]); out2+=' '; }
  }
  if(!out1.empty()){ out1.pop_back(); out2.pop_back(); }
  cout<<out1<<"\n"<<out2<<"\n"; return 0; }
