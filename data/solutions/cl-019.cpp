#include <bits/stdc++.h>
using namespace std;
int main(){ long long M; cin>>M; long long l=1, r=2, s=3;
  while(l<r && l<=M/2){
    if(s==M){ cout<<l<<" "<<r<<"\n"; s-=l; l++; }
    else if(s<M){ r++; s+=r; }
    else { s-=l; l++; }
  }
  return 0; }
