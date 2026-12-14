#include <bits/stdc++.h>
using namespace std;
int n,k; vector<long long> a; long long cnt=0;
bool prime(long long x){ if(x<2) return false; for(long long i=2;i*i<=x;i++) if(x%i==0) return false; return true; }
void dfs(int i,int chosen,long long sum){
  if(chosen==k){ if(prime(sum)) cnt++; return; }
  if(i==n) return;
  if(n-i < k-chosen) return;
  dfs(i+1, chosen+1, sum+a[i]);
  dfs(i+1, chosen, sum);
}
int main(){ cin>>n>>k; a.resize(n); for(auto&x:a) cin>>x; dfs(0,0,0); cout<<cnt<<"\n"; return 0; }
