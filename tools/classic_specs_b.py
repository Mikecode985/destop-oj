# -*- coding: utf-8 -*-
"""经典题数据 B：难度 3（18 题）。来源见 src。"""

SPECS = []

def S(**kw):
    SPECS.append(kw)

def _pawn_ok(hx, hy):
    if hx == 0 and hy == 0:
        return False
    for dx, dy in ((1, 2), (1, -2), (-1, 2), (-1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1)):
        if hx + dx == 0 and hy + dy == 0:
            return False
    return True


S(id='cl-022', src='洛谷 P1002 [NOIP2002 普及组] 过河卒', title='过河卒', diff=3, tags=['递推', '动态规划'],
  st='棋盘 A(0,0) 有卒，只能向下或向右走到 B(n,m)。C 点有对方马，马所在点与所有跳一步可达点为控制点，卒不能经过。求 A 到 B 的路径条数。',
  inp='一行四个正整数：B 点坐标 n, m 与马的坐标 x, y。',
  outp='一行一个整数，表示路径条数。',
  con='1 ≤ n, m ≤ 20，0 ≤ 马坐标 ≤ 20；保证起点不是控制点。答案可能超过 int。',
  samples=[('6 6 3 3', '6')],
  gen=lambda r: ['1 1 0 0', '1 1 1 1', '20 20 0 0', '20 20 10 10', '2 2 1 1'] +
                [(lambda nm: (lambda h: '%d %d %d %d' % (nm[0], nm[1], h[0], h[1]))(
                    next(h for h in iter(lambda: (r.randint(0, 20), r.randint(0, 20)), None) if _pawn_ok(*h))))(
                    (r.randint(1, 20), r.randint(1, 20))) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m,hx,hy; cin>>n>>m>>hx>>hy;
  vector<vector<long long>> dp(n+1, vector<long long>(m+1, 0));
  auto blocked=[&](int x,int y){
    if(x==hx&&y==hy) return true;
    int dx[8]={1,1,-1,-1,2,2,-2,-2}, dy[8]={2,-2,2,-2,1,-1,1,-1};
    for(int i=0;i<8;i++) if(x==hx+dx[i]&&y==hy+dy[i]) return true;
    return false; };
  for(int i=0;i<=n;i++) for(int j=0;j<=m;j++){
    if(blocked(i,j)) { dp[i][j]=0; continue; }
    if(i==0&&j==0){ dp[i][j]=1; continue; }
    dp[i][j]=(i?dp[i-1][j]:0)+(j?dp[i][j-1]:0);
  }
  cout<<dp[n][m]<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m,hx,hy; cin>>n>>m>>hx>>hy;
  vector<vector<long long>> dp(n+1, vector<long long>(m+1, 0));
  auto blocked=[&](int x,int y){ if(x==hx&&y==hy) return true;
    int dx[8]={1,1,-1,-1,2,2,-2,-2}, dy[8]={2,-2,2,-2,1,-1,1,-1};
    for(int i=0;i<8;i++) if(x==hx+dx[i]&&y==hy+dy[i]) return true; return false; };
  if(!blocked(0,0)) dp[0][0]=1;
  for(int i=0;i<=n;i++) for(int j=0;j<=m;j++){
    if(!dp[i][j]||blocked(i,j)) continue;
    if(i+1<=n&&!blocked(i+1,j)) dp[i+1][j]+=dp[i][j];
    if(j+1<=m&&!blocked(i,j+1)) dp[i][j+1]+=dp[i][j]; }
  cout<<dp[n][m]<<"\n"; return 0; }''')

S(id='cl-023', src='洛谷 P1004 [NOIP2000 提高组] 方格取数', title='方格取数', diff=3, tags=['动态规划', '多维状态'],
  st='N×N 方格，某些格有正整数其余为 0。从左上到右下走两次（只能向下或向右），取走经过格中的数（取后变 0）。求两条路径取数之和的最大值。',
  inp='第一行整数 N；接下来若干行每行三个整数 x, y, v 表示第 x 行第 y 列的数为 v；一行单独的 0（即 0 0 0）表示结束。',
  outp='一行一个整数，最大总和。',
  con='1 ≤ N ≤ 9，1 ≤ x, y ≤ N，1 ≤ v ≤ 30。',
  samples=[('8\n2 3 13\n2 6 6\n3 5 7\n4 4 14\n5 2 21\n5 6 4\n6 3 15\n7 2 14\n0 0 0', '67')],
  gen=lambda r: ['1\n1 1 5\n0 0 0', '2\n1 2 3\n2 1 4\n0 0 0'] +
                [(lambda n: '%d\n' % n + '\n'.join('%d %d %d' % (r.randint(1, n), r.randint(1, n), r.randint(1, 30)) for _ in range(r.randint(1, n*n))) + '\n0 0 0')(r.randint(2, 9)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<vector<int>> g(n+1, vector<int>(n+1, 0));
  int x,y,v; while(cin>>x>>y>>v && (x||y||v)) g[x][y]=v;
  // dp[k][i][j]: 两条路径共走 k 步(从2到2n)，第一条在第 i 行，第二条在第 j 行
  vector<vector<int>> dp(n+1, vector<int>(n+1, -1)), nd;
  dp[1][1]=g[1][1];
  for(int k=3;k<=2*n;k++){
    nd.assign(n+1, vector<int>(n+1, -1));
    for(int i=1;i<=n;i++) for(int j=1;j<=n;j++){
      if(dp[i][j]<0) continue;
      int c1=(k-1)-i, c2=(k-1)-j;
      if(c1<1||c1>n||c2<1||c2>n) continue;
      for(int di=0;di<=1;di++) for(int dj=0;dj<=1;dj++){
        int ni=i+di, nj=j+dj, nc1=c1+1-di, nc2=c2+1-dj;
        if(ni>n||nj>n||nc1<1||nc1>n||nc2<1||nc2>n) continue;
        int add=g[ni][nc1]+(ni==nj&&nc1==nc2?0:g[nj][nc2]);
        nd[ni][nj]=max(nd[ni][nj], dp[i][j]+add);
      }
    }
    dp=nd;
  }
  cout<<dp[n][n]<<"\n"; return 0; }''')

S(id='cl-024', src='洛谷 P1055 [NOIP2008 普及组] ISBN 号码', title='ISBN 号码', diff=3, tags=['字符串', '模拟'],
  st='ISBN 格式 x-xxx-xxxxx-x。识别码 = 前 9 位数字依次乘 1..9 求和 mod 11，余 10 记为大写 X。判断输入 ISBN 的识别码是否正确：正确输出 Right，否则输出正确的 ISBN（含分隔符）。',
  inp='一行一个符合格式要求的 ISBN 字符串。',
  outp='一行 Right 或正确的 ISBN。',
  con='输入保证符合 x-xxx-xxxxx-x 格式。',
  samples=[('0-670-82162-4', 'Right'), ('0-670-82162-0', '0-670-82162-4')],
  gen=lambda r: ['0-000-00000-0', '9-999-99999-X', '0-670-82162-4'] +
                [(lambda d: (lambda s: '%s-%s-%s-%s' % (s[0], s[1:4], s[4:9],
                    (lambda t: 'X' if t==10 else str(t))(sum((i+1)*int(s[i]) for i in range(9))%11)))(d))(
                    ''.join(str(r.randint(0, 9)) for _ in range(9))) for _ in range(4)] +
                [(lambda s: '%s-%s-%s-%c' % (s[0], s[1:4], s[4:9], r.choice('0123456789X')))(
                    ''.join(str(r.randint(0, 9)) for _ in range(9))) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ string s; cin>>s; string d; for(char c:s) if(c!='-') d+=c;
  int sum=0; for(int i=0;i<9;i++) sum+=(i+1)*(d[i]-'0');
  int r=sum%11; char code=r==10?'X':'0'+r;
  if(s[12]==code) cout<<"Right\n";
  else { s[12]=code; cout<<s<<"\n"; }
  return 0; }''')

S(id='cl-025', src='洛谷 P1012 [NOIP1998 提高组] 拼数', title='拼数', diff=3, tags=['贪心', '排序', '字符串'],
  st='n 个正整数连接成一排，相邻首尾相接，组成最大的整数。',
  inp='第一行整数 n；第二行 n 个正整数。',
  outp='一行一个正整数，表示能拼出的最大整数。',
  con='1 ≤ n ≤ 20，1 ≤ ai ≤ 10^9。',
  samples=[('3\n13 312 343', '34331213'), ('4\n7 13 4 246', '7424613')],
  gen=lambda r: ['1\n1', '2\n12 121', '3\n9 98 989'] +
                ['%d\n' % r.randint(1, 20) + ' '.join(str(r.randint(1, 10**9)) for _ in range(r.randint(1, 20))) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<string> a(n); for(auto&s:a) cin>>s;
  sort(a.begin(), a.end(), [](const string&x, const string&y){ return x+y>y+x; });
  for(auto&s:a) cout<<s;
  cout<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<string> a(n); for(auto&s:a) cin>>s;
  sort(a.begin(), a.end()); string best;
  do{ string cur; for(auto&s:a) cur+=s; best=max(best, cur); }while(next_permutation(a.begin(), a.end()));
  cout<<best<<"\n"; return 0; }''',
  brute_gen=lambda r: [(lambda n: '%d\n' % n + ' '.join(str(r.randint(1, 999)) for _ in range(n)))(r.randint(1, 7)) for _ in range(6)])

S(id='cl-026', src='洛谷 P1017 [NOIP2000 提高组] 进制转换', title='负进制转换', diff=3, tags=['数学', '进制'],
  st='读入十进制数 n 与负进制基数 R（-20≤R≤-2），将 n 转换为 R 进制表示。数码大于 9 时用 A, B, C… 表示。输出格式见样例。',
  inp='一行两个整数 n, R。',
  outp='一行：n=转换结果(baseR)，例如 30000=11011010101110000(base-2)。',
  con='-20 ≤ R ≤ -2，|n| ≤ 37336。',
  samples=[('30000 -2', '30000=11011010101110000(base-2)'), ('-20000 -2', '-20000=1111011000100000(base-2)'),
           ('28800 -16', '28800=19180(base-16)'), ('-25000 -16', '-25000=7FB8(base-16)')],
  gen=lambda r: ['0 -2', '1 -2', '-1 -2', '37336 -20', '-37336 -20'] +
                ['%d %d' % (r.randint(-37336, 37336), -r.randint(2, 20)) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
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
  cout<<n<<"="<<digits<<"(base"<<R<<")\n"; return 0; }''')

S(id='cl-027', src='洛谷 P1029 [NOIP2001 普及组] 最大公约数和最小公倍数问题', title='最大公约数和最小公倍数问题', diff=3, tags=['数学', '枚举'],
  st='输入正整数 x0, y0，求满足 gcd(P,Q)=x0 且 lcm(P,Q)=y0 的正整数对 (P,Q) 的个数（顺序不同算不同对）。',
  inp='一行两个正整数 x0, y0。',
  outp='一行一个整数，表示个数。',
  con='2 ≤ x0, y0 ≤ 10^5。',
  samples=[('3 60', '4')],
  gen=lambda r: ['2 2', '2 3', '6 6', '100000 100000'] +
                ['%d %d' % (r.randint(2, 1000), r.randint(2, 1000)*r.randint(1, 100)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
long long gcd(long long a,long long b){ return b?gcd(b,a%b):a; }
int main(){ long long x,y; cin>>x>>y;
  if(y%x){ cout<<0<<"\n"; return 0; }
  long long k=y/x; int cnt=0;
  for(long long d=1;d*d<=k;d++){
    if(k%d==0){ long long e=k/d; if(gcd(d,e)==1) cnt+= (d==e?1:2); }
  }
  cout<<cnt<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
long long gcd(long long a,long long b){ return b?gcd(b,a%b):a; }
int main(){ long long x,y; cin>>x>>y; int cnt=0;
  for(long long P=x;P<=y;P+=x) for(long long Q=x;Q<=y;Q+=x)
    if(gcd(P,Q)==x && P/gcd(P,Q)*Q==y) cnt++;
  cout<<cnt<<"\n"; return 0; }''')

S(id='cl-028', src='洛谷 P1036 [NOIP2002 普及组] 选数', title='选数', diff=3, tags=['搜索', '素数'],
  st='n 个整数中任选 k 个相加，求和为素数的组合种数。',
  inp='第一行 n, k（1≤n≤20, k<n）；第二行 n 个整数 xi（1≤xi≤5×10^6）。',
  outp='一行一个整数，种数。',
  con='1 ≤ n ≤ 20，k < n，xi ≤ 5×10^6。',
  samples=[('4 3\n3 7 12 19', '1')],
  gen=lambda r: ['1 0\n2', '2 1\n1 1', '5 2\n1 2 3 4 5'] +
                ['%d %d\n' % (r.randint(2, 16), r.randint(1, 8)) + ' '.join(str(r.randint(1, 5*10**6)) for _ in range(r.randint(2, 16))) for _ in range(0)] +
                [ (lambda n, k: '%d %d\n' % (n, k) + ' '.join(str(r.randint(1, 5*10**6)) for _ in range(n)))(
                    (lambda n: (n, r.randint(1, n-1)))(r.randint(2, 18))[0], (lambda n: (n, r.randint(1, n-1)))(r.randint(2, 18))[1]) for _ in range(0)] +
                [ (lambda nk: '%d %d\n' % nk + ' '.join(str(r.randint(1, 5*10**6)) for _ in range(nk[0])))(
                    (lambda n: (n, r.randint(1, n-1)))(r.randint(2, 18))) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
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
int main(){ cin>>n>>k; a.resize(n); for(auto&x:a) cin>>x; dfs(0,0,0); cout<<cnt<<"\n"; return 0; }''')

S(id='cl-029', src='洛谷 P1048 [NOIP2005 普及组] 采药', title='采药', diff=3, tags=['动态规划', '01背包'],
  st='山洞里有 M 株草药，采每株需要时间 ti、有价值 vi。总时间 T 内采到的草药总价值最大是多少。',
  inp='第一行 T, M（1≤T≤1000, 1≤M≤100）；接下来 M 行每行两个 1-100 的整数：采摘时间、价值。',
  outp='一行一个整数，最大总价值。',
  con='1 ≤ T ≤ 1000，1 ≤ M ≤ 100，时间与价值 1-100。',
  samples=[('70 3\n71 100\n69 1\n1 2', '3')],
  gen=lambda r: ['1 1\n1 1', '10 3\n5 10\n5 10\n5 10', '1000 1\n100 100'] +
                [(lambda T, M: '%d %d\n' % (T, M) + '\n'.join('%d %d' % (r.randint(1, 100), r.randint(1, 100)) for _ in range(M)))(r.randint(1, 1000), r.randint(1, 100)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int T,M; cin>>T>>M; vector<int> dp(T+1, 0);
  for(int i=0;i<M;i++){ int t,v; cin>>t>>v;
    for(int j=T;j>=t;j--) dp[j]=max(dp[j], dp[j-t]+v); }
  cout<<dp[T]<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int T,M; cin>>T>>M; vector<int> t(M), v(M);
  for(int i=0;i<M;i++) cin>>t[i]>>v[i];
  int best=0;
  for(int mask=0;mask<(1<<M);mask++){ int tt=0, vv=0;
    for(int i=0;i<M;i++) if(mask>>i&1){ tt+=t[i]; vv+=v[i]; }
    if(tt<=T) best=max(best, vv); }
  cout<<best<<"\n"; return 0; }''',
  brute_gen=lambda r: [(lambda T, M: '%d %d\n' % (T, M) + '\n'.join('%d %d' % (r.randint(1, 100), r.randint(1, 100)) for _ in range(M)))(r.randint(1, 100), r.randint(1, 16)) for _ in range(6)])

S(id='cl-030', src='洛谷 P1049 [NOIP2001 普及组] 装箱问题', title='装箱问题', diff=3, tags=['动态规划', '01背包'],
  st='箱子容量 V，n 个物品各有一个体积。任取若干个装入箱内，使剩余空间最小，输出最小剩余空间。',
  inp='第一行 V；第二行 n；接下来 n 行每行一个正整数表示物品体积。',
  outp='一行一个整数，最小剩余空间。',
  con='0 < n ≤ 30，1 ≤ V ≤ 20000。',
  samples=[('24\n6\n8\n3\n12\n7\n9\n7', '0')],
  gen=lambda r: ['1\n1\n1', '10\n3\n6\n6\n6', '20000\n1\n20000'] +
                [(lambda V, n: '%d\n%d\n' % (V, n) + '\n'.join(str(r.randint(1, V)) for _ in range(n)))(r.randint(1, 20000), r.randint(1, 30)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int V,n; cin>>V>>n; vector<bool> dp(V+1, false); dp[0]=true;
  for(int i=0;i<n;i++){ int v; cin>>v; for(int j=V;j>=v;j--) if(dp[j-v]) dp[j]=true; }
  for(int j=V;j>=0;j--) if(dp[j]){ cout<<V-j<<"\n"; return 0; }
  return 0; }''')

S(id='cl-031', src='洛谷 P1115 最大子段和', title='最大子段和', diff=3, tags=['动态规划', '贪心'],
  st='长度为 n 的序列 a，选出连续且非空的一段使和最大，输出最大和。',
  inp='第一行 n；第二行 n 个整数 ai。',
  outp='一行一个整数，答案。',
  con='1 ≤ n ≤ 2×10^5，-10^4 ≤ ai ≤ 10^4。',
  samples=[('7\n2 -4 3 -1 2 -4 3', '4')],
  gen=lambda r: ['1\n-5', '3\n-1 -2 -3', '5\n1 2 3 4 5'] +
                [(lambda n: '%d\n' % n + ' '.join(str(r.randint(-10000, 10000)) for _ in range(n)))(r.randint(1, 200000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; long long best=LLONG_MIN, cur=0;
  for(int i=0;i<n;i++){ long long x; cin>>x; cur = cur>0 ? cur+x : x; best=max(best, cur); }
  cout<<best<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<long long> a(n); for(auto&x:a) cin>>x;
  long long best=LLONG_MIN;
  for(int i=0;i<n;i++){ long long s=0; for(int j=i;j<n;j++){ s+=a[j]; best=max(best, s); } }
  cout<<best<<"\n"; return 0; }''')

S(id='cl-032', src='洛谷 P1164 小A点菜', title='小A点菜', diff=3, tags=['动态规划', '计数'],
  st='uim 剩 M 元，餐馆 N 种菜每种一份、价格 ai。小A要点单刚好花完所有钱，求点菜方案数。',
  inp='第一行 N, M（1≤N≤100, 0<M≤10000）；第二行 N 个正整数 ai（0<ai≤1000，可能重复）。',
  outp='一行一个整数，方案数（保证在 int 范围内）。',
  con='1 ≤ N ≤ 100，1 ≤ M ≤ 10000，1 ≤ ai ≤ 1000。',
  samples=[('4 4\n1 1 2 2', '3')],
  gen=lambda r: ['1 1\n1', '1 1\n2', '3 10\n5 5 5'] +
                [(lambda n, M: '%d %d\n' % (n, M) + ' '.join(str(r.randint(1, 1000)) for _ in range(n)))(r.randint(1, 100), r.randint(1, 10000)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,M; cin>>n>>M; vector<long long> dp(M+1, 0); dp[0]=1;
  for(int i=0;i<n;i++){ int a; cin>>a; for(int j=M;j>=a;j--) dp[j]+=dp[j-a]; }
  cout<<dp[M]<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int n,M; vector<int> a; long long cnt=0;
void dfs(int i,int s){ if(s==M){ cnt++; return; } if(i==n||s>M) return;
  dfs(i+1, s+a[i]); dfs(i+1, s); }
int main(){ cin>>n>>M; a.resize(n); for(auto&x:a) cin>>x; dfs(0,0); cout<<cnt<<"\n"; return 0; }''',
  brute_gen=lambda r: [(lambda n, M: '%d %d\n' % (n, M) + ' '.join(str(r.randint(1, 30)) for _ in range(n)))(r.randint(1, 18), r.randint(1, 60)) for _ in range(6)])

S(id='cl-033', src='洛谷 P1216 [IOI1994/USACO1.5] 数字三角形', title='数字三角形', diff=3, tags=['动态规划'],
  st='数字金字塔，从最高点出发每步可走到左下或右下的点，到底部任意处结束，求路径数字和的最大值。',
  inp='第一行行数 r；接下来 r 行，第 i 行 i 个整数。',
  outp='一行一个整数，最大和。',
  con='1 ≤ r ≤ 1000，其余输入在 [0, 100]。',
  samples=[('5\n7\n3 8\n8 1 0\n2 7 4 4\n4 5 2 6 5', '30')],
  gen=lambda r: ['1\n0', '2\n1\n2 3'] +
                [(lambda n: '%d\n' % n + '\n'.join(' '.join(str(r.randint(0, 100)) for _ in range(i+1)) for i in range(n)))(r.randint(2, 1000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int r; cin>>r; vector<long long> dp(r+1, 0);
  for(int i=1;i<=r;i++){ vector<long long> nd(r+1, 0);
    for(int j=1;j<=i;j++){ long long x; cin>>x; nd[j]=max(dp[j-1], dp[j])+x; }
    dp=nd; }
  cout<<*max_element(dp.begin(), dp.end())<<"\n"; return 0; }''')

S(id='cl-034', src='洛谷 P1226 【模板】快速幂', title='快速幂取余', diff=3, tags=['数学', '快速幂'],
  st='给三个整数 a, b, p，求 a^b mod p，并按格式输出整个等式。',
  inp='一行三个整数 a, b, p。',
  outp='一行字符串 a^b mod p=s，其中 a, b, p 为给定值，s 为结果。',
  con='0 ≤ a, b < 2^31，a+b>0，2 ≤ p < 2^31。',
  samples=[('2 10 9', '2^10 mod 9=7')],
  gen=lambda r: ['0 5 7', '5 0 7', '1 1 2', '2147483647 2147483647 2147483647'] +
                ['%d %d %d' % (r.randint(0, 2**31-1), r.randint(0, 2**31-1), r.randint(2, 2**31-1)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ long long a,b,p; cin>>a>>b>>p; long long ob=b;
  long long res=1%p, base=a%p;
  while(b){ if(b&1) res=res*base%p; base=base*base%p; b>>=1; }
  cout<<a<<"^"<<ob<<" mod "<<p<<"="<<res<<"\n"; return 0; }''')

S(id='cl-035', src='洛谷 P1803 凌乱的yyy / 线段覆盖', title='线段覆盖', diff=3, tags=['贪心', '排序'],
  st='n 个比赛各有开始结束时间 ai<bi。参加必须善始善终且不能同时参加两个（结束时刻可以接下一个开始时刻）。求最多参加几个。',
  inp='第一行 n；接下来 n 行每行两个整数 ai, bi。',
  outp='一行一个整数，最多参加的比赛数。',
  con='1 ≤ n ≤ 10^6（本地测试最大 2×10^5），0 ≤ ai < bi ≤ 10^6。',
  samples=[('3\n0 2\n2 4\n1 3', '2')],
  gen=lambda r: ['1\n0 1', '2\n0 2\n1 3', '3\n0 1\n1 2\n2 3'] +
                ['%d\n' % r.randint(1, 200000) + '\n'.join(
                    (lambda a, b: '%d %d' % (a, b))(*sorted((r.randint(0, 999999), r.randint(0, 999999)))) for _ in range(r.randint(1, 200000))) for _ in range(0)] +
                [ (lambda n: '%d\n' % n + '\n'.join(
                    (lambda ab: '%d %d' % ab)((lambda a, b: (a, b) if a!=b else (a, b+1))(r.randint(0, 999999), r.randint(0, 999999)))))(r.randint(1, 200000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<pair<int,int>> a(n);
  for(auto&p:a) cin>>p.second>>p.first; // sort by end
  sort(a.begin(), a.end());
  int cnt=0, last=-1;
  for(auto&p:a){ if(p.second>=last){ cnt++; last=p.first; } }
  cout<<cnt<<"\n"; return 0; }''')

S(id='cl-036', src='洛谷 P1090 [NOIP2004 提高组] 合并果子', title='合并果子', diff=3, tags=['贪心', '堆'],
  st='n 堆果子，每次合并两堆消耗体力等于两堆重量之和，n-1 次后剩一堆。求最小总体力消耗。',
  inp='第一行 n（1≤n≤10^4）；第二行 n 个整数 ai（1≤ai≤2×10^4）。',
  outp='一行一个整数，最小体力耗费（保证小于 2^31）。',
  con='1 ≤ n ≤ 10^4，1 ≤ ai ≤ 2×10^4。n=1 时答案为 0。',
  samples=[('3\n1 2 9', '15')],
  gen=lambda r: ['1\n5', '2\n1 1', '4\n1 1 1 1'] +
                [(lambda n: '%d\n' % n + ' '.join(str(r.randint(1, 20000)) for _ in range(n)))(r.randint(1, 10000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; priority_queue<long long, vector<long long>, greater<long long>> q;
  for(int i=0;i<n;i++){ long long x; cin>>x; q.push(x); }
  long long cost=0;
  while(q.size()>1){ long long a=q.top(); q.pop(); long long b=q.top(); q.pop(); cost+=a+b; q.push(a+b); }
  cout<<cost<<"\n"; return 0; }''')

S(id='cl-037', src='洛谷 P1135 奇怪的电梯', title='奇怪的电梯', diff=3, tags=['搜索', 'BFS'],
  st='大楼 N 层，第 i 层有数字 Ki。电梯只有上/下按钮，移动层数等于当前层的 Ki，越界则按钮失灵。求从 A 楼到 B 楼最少按几次按钮，无法到达输出 -1。',
  inp='第一行 N, A, B（1≤N≤200）；第二行 N 个非负整数 Ki（0≤Ki≤N）。',
  outp='一行一个整数，最少按键次数或 -1。',
  con='1 ≤ N ≤ 200，1 ≤ A, B ≤ N，0 ≤ Ki ≤ N。',
  samples=[('5 1 5\n3 3 1 2 5', '3')],
  gen=lambda r: ['1 1 1\n0', '2 1 2\n0 0', '3 1 3\n1 1 1'] +
                [(lambda n: '%d %d %d\n' % (n, r.randint(1, n), r.randint(1, n)) + ' '.join(str(r.randint(0, n)) for _ in range(n)))(r.randint(1, 200)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,A,B; cin>>n>>A>>B; vector<int> k(n+1);
  for(int i=1;i<=n;i++) cin>>k[i];
  vector<int> dist(n+1, -1); queue<int> q; dist[A]=0; q.push(A);
  while(!q.empty()){ int u=q.front(); q.pop();
    for(int d : {u+k[u], u-k[u]}) if(d>=1&&d<=n&&dist[d]<0){ dist[d]=dist[u]+1; q.push(d); } }
  cout<<dist[B]<<"\n"; return 0; }''')

S(id='cl-038', src='洛谷 P3374 【模板】树状数组 1', title='树状数组模板', diff=3, tags=['树状数组', '模板'],
  st='维护数列：操作 1 x k 将第 x 个数加 k；操作 2 x y 输出区间 [x,y] 的和。',
  inp='第一行 n, m；第二行 n 个整数初始值；接下来 m 行每行三个整数表示操作。',
  outp='若干行，所有操作 2 的结果。',
  con='1 ≤ n, m ≤ 5×10^5（本地测试最大 10^5），1 ≤ x ≤ y ≤ n，k 与任意时刻区间和在 int 范围内（用 long long 更稳）。',
  samples=[('5 5\n1 5 4 2 3\n1 1 3\n2 2 5\n1 3 -1\n1 4 2\n2 1 4', '14\n16')],
  gen=lambda r: ['1 1\n2 1 1', '2 2\n-5 5\n2 1 2'] +
                [(lambda n, m: '%d %d\n' % (n, m) + ' '.join(str(r.randint(-1000, 1000)) for _ in range(n)) + '\n' +
                  '\n'.join((lambda t: ('1 %d %d' % (r.randint(1, n), r.randint(-1000, 1000))) if t==1 else
                    (lambda a, b: '2 %d %d' % (a, b))(*sorted((r.randint(1, n), r.randint(1, n)))))(r.randint(1, 2)) for _ in range(m))
                 )(r.randint(1, 100000), r.randint(1, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int n; vector<long long> bit;
void add(int i,long long v){ for(;i<=n;i+=i&-i) bit[i]+=v; }
long long pre(int i){ long long s=0; for(;i>0;i-=i&-i) s+=bit[i]; return s; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int m; cin>>n>>m; bit.assign(n+1, 0);
  for(int i=1;i<=n;i++){ long long x; cin>>x; add(i, x); }
  for(int i=0;i<m;i++){ int op; cin>>op;
    if(op==1){ int x; long long k; cin>>x>>k; add(x, k); }
    else { int x,y; cin>>x>>y; cout<<pre(y)-pre(x-1)<<"\n"; } }
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<long long> a(n+1);
  for(int i=1;i<=n;i++) cin>>a[i];
  for(int i=0;i<m;i++){ int op; cin>>op;
    if(op==1){ int x; long long k; cin>>x>>k; a[x]+=k; }
    else { int x,y; cin>>x>>y; long long s=0; for(int j=x;j<=y;j++) s+=a[j]; cout<<s<<"\n"; } }
  return 0; }''')

S(id='cl-039', src='洛谷 P3383 【模板】线性筛素数', title='线性筛素数模板', diff=3, tags=['数论', '筛法', '模板'],
  st='给定范围 n 与 q 个询问，每次输出第 k 小的素数（保证不超过 n）。',
  inp='第一行 n, q；接下来 q 行每行一个正整数 k。',
  outp='q 行，每行一个素数。',
  con='原题 n=10^8, q≤10^6；本地测试 n ≤ 10^7, q ≤ 10^5。保证查询的素数不大于 n。',
  samples=[('100 5\n1\n2\n3\n4\n5', '2\n3\n5\n7\n11')],
  gen=lambda r: ['2 1\n1', '10 4\n1\n2\n3\n4', '1000000 3\n1\n1000\n78498'] +
                [(lambda n, q: '%d %d\n' % (n, q) + '\n'.join(str(r.randint(1, 664579)) for _ in range(q)))(10000000, 100000)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,q; cin>>n>>q;
  vector<bool> comp(n+1, false); vector<int> primes;
  for(int i=2;i<=n;i++){
    if(!comp[i]) primes.push_back(i);
    for(int p:primes){ if((long long)p*i>n) break; comp[p*i]=true; if(i%p==0) break; }
  }
  while(q--){ int k; cin>>k; cout<<primes[k-1]<<"\n"; }
  return 0; }''')
