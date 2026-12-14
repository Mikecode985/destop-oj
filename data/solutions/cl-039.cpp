#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,q; cin>>n>>q;
  vector<bool> comp(n+1, false); vector<int> primes;
  for(int i=2;i<=n;i++){
    if(!comp[i]) primes.push_back(i);
    for(int p:primes){ if((long long)p*i>n) break; comp[p*i]=true; if(i%p==0) break; }
  }
  while(q--){ int k; cin>>k; cout<<primes[k-1]<<"\n"; }
  return 0; }
