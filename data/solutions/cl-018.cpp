#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<long long> a(n); long long sum=0;
  for(auto&x:a){ cin>>x; sum+=x; }
  long long avg=sum/n, moves=0;
  for(int i=0;i<n-1;i++){ if(a[i]!=avg){ a[i+1]+=a[i]-avg; moves++; } }
  cout<<moves<<"\n"; return 0; }
