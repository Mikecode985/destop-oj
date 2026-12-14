#include <bits/stdc++.h>
using namespace std;
int main(){
    long long cnt=0;
    for(long long x=1;x<=20250412;x++){
        int c[10]={0}; long long t=x;
        while(t){ c[t%10]++; t/=10; }
        if(c[0]>=1 && c[2]>=2 && c[5]>=1) cnt++;
    }
    printf("2025count %lld\n", cnt);
    // 进制：找 11..36 中表示不含字母的进制
    for(int b=11;b<=36;b++){
        unsigned long long n=8100178706957568ULL; bool ok=true;
        while(n){ if(n%b>=10){ok=false;break;} n/=b; }
        if(ok) printf("base %d ok\n", b);
    }
    return 0;
}
