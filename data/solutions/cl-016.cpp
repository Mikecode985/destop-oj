#include <bits/stdc++.h>
using namespace std;
int main(){ long long n; cin>>n; bool neg=n<0; if(neg) n=-n;
  long long rev=0; while(n){ rev=rev*10+n%10; n/=10; }
  cout<<(neg?-rev:rev)<<"\n"; return 0; }
