#include <bits/stdc++.h>
using namespace std;
int main(){ vector<long long> a; long long x;
  while(cin>>x && x!=0) a.push_back(x);
  for(int i=(int)a.size()-1;i>=0;i--) cout<<a[i]<<" \n"[i==0];
  return 0; }
