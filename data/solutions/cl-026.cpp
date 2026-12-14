#include <bits/stdc++.h>
using namespace std;
int main(){ long long n; int R; cin>>n>>R;
  string digits; long long t=n;
  if(t==0) digits="0";
  while(t!=0){
    long long rem=t%R; t/=R;
    if(rem<0){ rem-=R; t+=1; }
    digits+= rem<10 ? char('0'+rem) : char('A'+rem-10);
  }
  reverse(digits.begin(), digits.end());
  cout<<n<<"="<<digits<<"(base"<<R<<")\n"; return 0; }
