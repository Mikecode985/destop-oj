#include <bits/stdc++.h>
using namespace std;
bool leap(int y){ return (y%4==0&&y%100!=0)||y%400==0; }
int main(){ int n; cin>>n; int cnt[7]={0}; int dow=0; // 0=Monday, day offset of month start
  int md[12]={31,28,31,30,31,30,31,31,30,31,30,31};
  for(int y=1900;y<1900+n;y++){
    for(int m=0;m<12;m++){
      int d13=(dow+12)%7; cnt[d13]++;
      int days=md[m]+((m==1&&leap(y))?1:0);
      dow=(dow+days)%7;
    }
  }
  int order[7]={5,6,0,1,2,3,4};
  for(int i=0;i<7;i++) cout<<cnt[order[i]]<<" \n"[i==6];
  return 0; }
