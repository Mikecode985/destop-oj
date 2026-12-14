# -*- coding: utf-8 -*-
"""经典题数据 C：难度 4（18 题）。来源见 src。"""

SPECS = []

def S(**kw):
    SPECS.append(kw)

S(id='cl-040', src='洛谷 P1020 [NOIP1999 提高组] 导弹拦截', title='导弹拦截', diff=4, tags=['贪心', 'LIS', '二分'],
  st='导弹拦截系统第一发任意高度，以后每发不能高于前一发。给定来袭顺序与高度：第一问一套系统最多拦截几发（最长不上升子序列）；第二问拦截全部至少需要几套系统（等于最长严格上升子序列长度，Dilworth 定理）。',
  inp='一行若干个整数，表示导弹高度，以输入结束为准。',
  outp='两行：第一行最多拦截数；第二行最少系统数。',
  con='高度为正整数且 ≤50000，导弹数 n ≤ 10^5。',
  samples=[('389 207 155 300 299 170 158 65', '6\n2')],
  gen=lambda r: ['1', '5 5 5 5', '1 2 3 4 5', '5 4 3 2 1'] +
                [' '.join(str(r.randint(1, 50000)) for _ in range(r.randint(1, 100000))) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  vector<int> a; int x; while(cin>>x) a.push_back(x);
  // 最长不上升子序列: 对 -a 求最长不下降? 直接用贪心 tails: 维护不升序列的 tails(递减), 找第一个 < x 的替换
  vector<int> t1;
  for(int v:a){ auto it=upper_bound(t1.begin(), t1.end(), v, greater<int>());
    if(it==t1.end()) t1.push_back(v); else *it=v; }
  // 最长严格上升子序列
  vector<int> t2;
  for(int v:a){ auto it=lower_bound(t2.begin(), t2.end(), v);
    if(it==t2.end()) t2.push_back(v); else *it=v; }
  cout<<t1.size()<<"\n"<<t2.size()<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ vector<int> a; int x; while(cin>>x) a.push_back(x); int n=a.size();
  vector<int> f(n,1), g(n,1);
  for(int i=0;i<n;i++) for(int j=0;j<i;j++){
    if(a[j]>=a[i]) f[i]=max(f[i], f[j]+1);
    if(a[j]<a[i]) g[i]=max(g[i], g[j]+1); }
  cout<<*max_element(f.begin(), f.end())<<"\n"<<*max_element(g.begin(), g.end())<<"\n";
  return 0; }''')

S(id='cl-041', src='洛谷 P1060 [NOIP2006 普及组] 开心的金明', title='开心的金明', diff=4, tags=['动态规划', '01背包'],
  st='总钱数 n 元，m 件物品各有价格 v 与重要度 w（1-5）。在不超过 n 元前提下使 sum(v×w) 最大，输出最大值。',
  inp='第一行 n, m（n<30000, m<25）；接下来 m 行每行两个整数 v, w（v≤10000, 1≤w≤5）。',
  outp='一行一个整数，最大值（不超过 200000）。',
  con='n < 30000，m < 25，v ≤ 10000，1 ≤ w ≤ 5。',
  samples=[('1000 5\n800 2\n400 5\n300 5\n400 3\n200 2', '3900')],
  gen=lambda r: ['1 1\n1 1', '100 3\n50 5\n50 5\n50 5'] +
                [(lambda n, m: '%d %d\n' % (n, m) + '\n'.join('%d %d' % (r.randint(1, 10000), r.randint(1, 5)) for _ in range(m)))(r.randint(1, 29999), r.randint(1, 24)) for _ in range(3)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m; vector<long long> dp(n+1, 0);
  for(int i=0;i<m;i++){ long long v,w; cin>>v>>w;
    for(int j=n;j>=v;j--) dp[j]=max(dp[j], dp[j-v]+v*w); }
  cout<<dp[n]<<"\n"; return 0; }''')

S(id='cl-042', src='洛谷 P1091 [NOIP2004 提高组] 合唱队形', title='合唱队形', diff=4, tags=['动态规划', 'LIS'],
  st='N 位同学站成一排，请出 N-K 位后剩下 K 位满足：存在 i 使 T1<…<Ti 且 Ti>…>TK（严格先升后降，峰顶唯一）。求最少请出几位。',
  inp='第一行 N（2≤N≤100）；第二行 N 个整数身高 Ti（130≤Ti≤230）。',
  outp='一行一个整数，最少出列人数。',
  con='2 ≤ N ≤ 100，130 ≤ Ti ≤ 230。',
  samples=[('8\n186 186 150 200 160 130 197 220', '4')],
  gen=lambda r: ['2\n150 150', '3\n150 160 170', '3\n170 160 150', '5\n160 160 160 160 160'] +
                [(lambda n: '%d\n' % n + ' '.join(str(r.randint(130, 230)) for _ in range(n)))(r.randint(2, 100)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<int> a(n); for(auto&x:a) cin>>x;
  vector<int> f(n,1), g(n,1);
  for(int i=0;i<n;i++) for(int j=0;j<i;j++) if(a[j]<a[i]) f[i]=max(f[i], f[j]+1);
  for(int i=n-1;i>=0;i--) for(int j=n-1;j>i;j--) if(a[j]<a[i]) g[i]=max(g[i], g[j]+1);
  int best=0; for(int i=0;i<n;i++) best=max(best, f[i]+g[i]-1);
  cout<<n-best<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<int> a(n); for(auto&x:a) cin>>x;
  // 枚举保留子集( n<=12 时 ) 检查先升后降
  int best=0;
  for(int mask=0;mask<(1<<n);mask++){ vector<int> s;
    for(int i=0;i<n;i++) if(mask>>i&1) s.push_back(a[i]);
    int k=s.size(); if(k==0) continue; bool ok=true; int peak=0;
    while(peak+1<k && s[peak]<s[peak+1]) peak++;
    for(int i=0;i<peak;i++) if(s[i]>=s[i+1]) ok=false;
    for(int i=peak;i+1<k;i++) if(s[i]<=s[i+1]) ok=false;
    if(ok) best=max(best, k); }
  cout<<n-best<<"\n"; return 0; }''',
  brute_gen=lambda r: ['%d\n' % r.randint(2, 12) + ' '.join(str(r.randint(130, 230)) for _ in range(r.randint(2, 12))) for _ in range(6)])

S(id='cl-043', src='洛谷 P1106 删数问题', title='删数问题', diff=4, tags=['贪心', '字符串'],
  st='键盘输入一个不超过 250 位的正整数 n，去掉其中任意 k 个数字后剩下的数字按原次序组成新正整数，求最小的新数（去掉前导零后输出；全删完输出 0）。',
  inp='第一行数字串 n；第二行正整数 k（k ≤ len(n)）。',
  outp='一行一个整数，最小新数。',
  con='n 不超过 250 位，1 ≤ k ≤ len(n)。',
  samples=[('175438\n4', '13')],
  gen=lambda r: ['10\n1', '100\n1', '9\n1', '12345\n5', '54321\n2'] +
                [(lambda s, k: s + '\n' + str(k))(''.join(str(r.randint(0, 9)) for _ in range(r.randint(1, 250))), r.randint(1, 250)) for _ in range(0)] +
                [ (lambda s: s + '\n' + str(r.randint(1, len(s))))(''.join(str(r.randint(0, 9)) for _ in range(r.randint(1, 250)))) for _ in range(5)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ string s; int k; cin>>s>>k;
  string st;
  for(char c:s){ while(!st.empty() && k>0 && st.back()>c){ st.pop_back(); k--; } st+=c; }
  while(k>0 && !st.empty()){ st.pop_back(); k--; }
  int i=0; while(i+1<(int)st.size() && st[i]=='0') i++;
  cout<<st.substr(i)<<"\n"; return 0; }''')

S(id='cl-044', src='洛谷 P1182 数列分段 Section II', title='数列分段', diff=4, tags=['二分答案', '贪心'],
  st='把 N 个正整数的数列分成 M 段，每段连续，使每段和的最大值最小，输出该最小值。',
  inp='第一行 N, M；第二行 N 个非负整数 Ai（和不超过 10^9）。',
  outp='一行一个正整数，每段和最大值的最小值。',
  con='1 ≤ N ≤ 10^5，1 ≤ M ≤ N，Ai ≤ 10^4。',
  samples=[('5 3\n4 2 4 5 1', '6')],
  gen=lambda r: ['1 1\n0', '3 3\n1 2 3', '5 1\n1 2 3 4 5'] +
                ['%d %d\n' % (r.randint(1, 100000), r.randint(1, 100000)) + ' '.join(str(r.randint(0, 10000)) for _ in range(r.randint(1, 100000))) for _ in range(0)] +
                [ (lambda n: '%d %d\n' % (n, r.randint(1, n)) + ' '.join(str(r.randint(0, 10000)) for _ in range(n)))(r.randint(1, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<long long> a(n); long long lo=0, hi=0;
  for(auto&x:a){ cin>>x; lo=max(lo, x); hi+=x; }
  auto ok=[&](long long lim){ int seg=1; long long s=0;
    for(long long x:a){ if(s+x>lim){ seg++; s=x; } else s+=x; }
    return seg<=m; };
  while(lo<hi){ long long mid=(lo+hi)/2; if(ok(mid)) hi=mid; else lo=mid+1; }
  cout<<lo<<"\n"; return 0; }''')

S(id='cl-045', src='洛谷 P1057 [NOIP2008 普及组] 传球游戏', title='传球游戏', diff=4, tags=['动态规划', '环形'],
  st='n 个同学围成一圈，从蛮蛮（位置 1）开始每次只能传给左右相邻之一，传 m 次后回到蛮蛮手里的传球方法数。',
  inp='一行 n, m（3≤n≤30, 1≤m≤30）。',
  outp='一行一个整数，方法数。',
  con='3 ≤ n ≤ 30，1 ≤ m ≤ 30。',
  samples=[('3 3', '2')],
  gen=lambda r: ['3 1', '3 2', '4 4', '30 30'] +
                ['%d %d' % (r.randint(3, 30), r.randint(1, 30)) for _ in range(4)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n,m; cin>>n>>m; vector<long long> dp(n, 0); dp[0]=1;
  for(int t=0;t<m;t++){ vector<long long> nd(n, 0);
    for(int i=0;i<n;i++){ nd[(i+1)%n]+=dp[i]; nd[(i+n-1)%n]+=dp[i]; }
    dp=nd; }
  cout<<dp[0]<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int n,m; long long cnt=0;
void dfs(int pos,int t){ if(t==m){ if(pos==0) cnt++; return; }
  dfs((pos+1)%n, t+1); dfs((pos+n-1)%n, t+1); }
int main(){ cin>>n>>m; dfs(0,0); cout<<cnt<<"\n"; return 0; }''')

S(id='cl-046', src='洛谷 P1083 [NOIP2012 提高组] 借教室', title='借教室', diff=4, tags=['二分答案', '差分'],
  st='n 天教室数量 ri。m 份订单按序处理，每份 dj, sj, tj 表示第 sj 到 tj 天每天借 dj 间（不可拆分，一旦某天不足则该订单及之后全部停止）。若全部满足输出 0；否则输出 -1 与第一个需要修改的订单编号。',
  inp='第一行 n, m；第二行 n 个整数 ri；接下来 m 行每行三个整数 dj, sj, tj。',
  outp='一行 0；或两行：第一行 -1，第二行第一个不满足的订单编号。',
  con='1 ≤ n, m ≤ 10^6（本地测试最大 2×10^5），0 ≤ ri, dj ≤ 10^9，1 ≤ sj ≤ tj ≤ n。',
  samples=[('4 3\n2 5 4 3\n2 1 3\n3 2 4\n4 2 4', '-1\n2')],
  gen=lambda r: ['1 1\n1\n1 1 1', '2 2\n1 1\n1 1 1\n1 2 2', '3 1\n0 0 0\n1 1 3'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + ' '.join(str(r.randint(0, 100)) for _ in range(n)) + '\n' +
                    '\n'.join((lambda a, b: '%d %d %d' % (r.randint(0, 100), a, b))(*sorted((r.randint(1, n), r.randint(1, n)))) for _ in range(m))
                  )(r.randint(1, 200000), r.randint(1, 200000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<long long> r(n+1);
  for(int i=1;i<=n;i++) cin>>r[i];
  vector<long long> d(m+1); vector<int> s(m+1), t(m+1);
  for(int i=1;i<=m;i++) cin>>d[i]>>s[i]>>t[i];
  auto ok=[&](int upto){
    vector<long long> diff(n+2, 0);
    for(int i=1;i<=upto;i++){ diff[s[i]]+=d[i]; diff[t[i]+1]-=d[i]; }
    long long cur=0;
    for(int i=1;i<=n;i++){ cur+=diff[i]; if(cur>r[i]) return false; }
    return true; };
  if(ok(m)){ cout<<0<<"\n"; return 0; }
  int lo=1, hi=m;
  while(lo<hi){ int mid=(lo+hi)/2; if(ok(mid)) lo=mid+1; else hi=mid; }
  cout<<-1<<"\n"<<lo<<"\n"; return 0; }''')

S(id='cl-047', src='洛谷 P1144 最短路计数', title='最短路计数', diff=4, tags=['图论', 'BFS', '计数'],
  st='N 个点 M 条边的无向无权图（可能有自环重边），求从 1 到每个点的最短路条数 mod 100003；不可达输出 0。',
  inp='第一行 N, M；接下来 M 行每行两个正整数 x, y。',
  outp='N 行，第 i 行一个非负整数。',
  con='1 ≤ N ≤ 10^6（本地测试最大 2×10^5），1 ≤ M ≤ 2×10^6（本地最大 4×10^5）。',
  samples=[('5 7\n1 2\n1 3\n2 4\n3 4\n2 3\n4 5\n4 5', '1\n1\n1\n2\n4')],
  gen=lambda r: ['1 0', '2 1\n1 1', '3 3\n1 2\n2 3\n1 3'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + '\n'.join('%d %d' % (r.randint(1, n), r.randint(1, n)) for _ in range(m)))(r.randint(1, 200000), r.randint(0, 400000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
const int MOD=100003;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<vector<int>> g(n+1);
  for(int i=0;i<m;i++){ int x,y; cin>>x>>y; g[x].push_back(y); g[y].push_back(x); }
  vector<int> dist(n+1, -1); vector<long long> cnt(n+1, 0);
  queue<int> q; dist[1]=0; cnt[1]=1; q.push(1);
  while(!q.empty()){ int u=q.front(); q.pop();
    for(int v:g[u]){
      if(dist[v]<0){ dist[v]=dist[u]+1; cnt[v]=cnt[u]; q.push(v); }
      else if(dist[v]==dist[u]+1) cnt[v]=(cnt[v]+cnt[u])%MOD;
    } }
  for(int i=1;i<=n;i++) cout<<cnt[i]%MOD<<"\n";
  return 0; }''')

S(id='cl-048', src='洛谷 P1352 没有上司的舞会', title='没有上司的舞会', diff=4, tags=['树形DP'],
  st='n 个职员构成以校长为根的树，每人快乐指数 ri（可为负）。若某人的直接上司参加舞会则该人绝不参加。求邀请方案的最大快乐指数和。',
  inp='第一行 n；接下来 n 行第 i 行表示 i 号职员的 ri；接下来 n-1 行每行 l, k 表示 k 是 l 的直接上司。',
  outp='一行一个整数，最大快乐指数。',
  con='1 ≤ n ≤ 6000，-128 ≤ ri ≤ 127，关系保证是一棵树。',
  samples=[('7\n1\n1\n1\n1\n1\n1\n1\n1 3\n2 3\n6 4\n7 4\n4 5\n3 5', '5')],
  gen=lambda r: ['1\n-5', '2\n-1\n-2\n1 2', '3\n5\n5\n5\n1 3\n2 3'] +
                [ (lambda n: '%d\n' % n + '\n'.join(str(r.randint(-128, 127)) for _ in range(n)) + '\n' +
                    '\n'.join('%d %d' % (i+1, r.randint(1, i)) for i in range(1, n)))(r.randint(1, 6000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> r(n+1); for(int i=1;i<=n;i++) cin>>r[i];
  vector<vector<int>> ch(n+1); vector<bool> hasParent(n+1, false);
  for(int i=0;i<n-1;i++){ int l,k; cin>>l>>k; ch[k].push_back(l); hasParent[l]=true; }
  int root=1; while(hasParent[root]) root++;
  // 迭代后序
  vector<int> order; order.reserve(n);
  vector<int> stk{root};
  while(!stk.empty()){ int u=stk.back(); stk.pop_back(); order.push_back(u);
    for(int v:ch[u]) stk.push_back(v); }
  vector<long long> take(n+1, 0), skip(n+1, 0);
  for(int i=(int)order.size()-1;i>=0;i--){ int u=order[i];
    take[u]=r[u]; skip[u]=0;
    for(int v:ch[u]){ take[u]+=skip[v]; skip[u]+=max(take[v], skip[v]); } }
  cout<<max(take[root], skip[root])<<"\n"; return 0; }''')

S(id='cl-049', src='洛谷 P1434 [SHOI2002] 滑雪', title='滑雪', diff=4, tags=['记忆化搜索', '动态规划'],
  st='R×C 的高度矩阵，每步可滑向上下左右相邻且高度严格减小的点。求最长滑坡长度（经过的点数）。',
  inp='第一行 R, C；接下来 R 行每行 C 个整数高度。',
  outp='一行一个整数，最长滑坡长度。',
  con='1 ≤ R, C ≤ 100，0 ≤ h ≤ 10000。',
  samples=[('5 5\n1 2 3 4 5\n16 17 18 19 6\n15 24 25 20 7\n14 23 22 21 8\n13 12 11 10 9', '25')],
  gen=lambda r: ['1 1\n0', '1 3\n3 2 1', '2 2\n1 1\n1 1'] +
                [ (lambda R, C: '%d %d\n' % (R, C) + '\n'.join(' '.join(str(r.randint(0, 10000)) for _ in range(C)) for _ in range(R)))(r.randint(1, 100), r.randint(1, 100)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int R,C; vector<vector<int>> h, memo;
int dfs(int i,int j){ if(memo[i][j]) return memo[i][j];
  int best=1; int dx[4]={1,-1,0,0}, dy[4]={0,0,1,-1};
  for(int d=0;d<4;d++){ int ni=i+dx[d], nj=j+dy[d];
    if(ni>=0&&ni<R&&nj>=0&&nj<C&&h[ni][nj]<h[i][j]) best=max(best, 1+dfs(ni,nj)); }
  return memo[i][j]=best; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  cin>>R>>C; h.assign(R, vector<int>(C)); memo.assign(R, vector<int>(C, 0));
  for(auto&row:h) for(auto&x:row) cin>>x;
  int best=0; for(int i=0;i<R;i++) for(int j=0;j<C;j++) best=max(best, dfs(i,j));
  cout<<best<<"\n"; return 0; }''')

S(id='cl-050', src='洛谷 P1886 【模板】单调队列 / 滑动窗口', title='滑动窗口', diff=4, tags=['单调队列', '模板'],
  st='长 n 的序列 a 与大小 k 的窗口从左向右每次滑一格，输出每个位置窗口内的最小值与最大值。',
  inp='第一行 n, k；第二行 n 个整数 ai。',
  outp='两行：第一行各窗口最小值；第二行各窗口最大值；空格隔开。',
  con='1 ≤ k ≤ n ≤ 10^6，ai 在 int 范围（-2^31 ≤ ai < 2^31）。',
  samples=[('8 3\n1 3 -1 -3 5 3 6 7', '-1 -3 -3 -3 3 3\n3 3 5 5 6 7')],
  gen=lambda r: ['1 1\n5', '3 3\n1 2 3', '5 1\n5 4 3 2 1'] +
                ['%d %d\n' % (r.randint(1, 1000000), r.randint(1, 1000000)) + ' '.join(str(r.randint(-2**31, 2**31-1)) for _ in range(r.randint(1, 1000000))) for _ in range(0)] +
                [ (lambda n: '%d %d\n' % (n, r.randint(1, n)) + ' '.join(str(r.randint(-2**31, 2**31-1)) for _ in range(n)))(r.randint(1, 1000000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,k; cin>>n>>k; vector<long long> a(n); for(auto&x:a) cin>>x;
  deque<int> qmin, qmax;
  string out1, out2;
  for(int i=0;i<n;i++){
    while(!qmin.empty() && qmin.front()<=i-k) qmin.pop_front();
    while(!qmax.empty() && qmax.front()<=i-k) qmax.pop_front();
    while(!qmin.empty() && a[qmin.back()]>=a[i]) qmin.pop_back();
    while(!qmax.empty() && a[qmax.back()]<=a[i]) qmax.pop_back();
    qmin.push_back(i); qmax.push_back(i);
    if(i>=k-1){ out1+=to_string(a[qmin.front()]); out1+=' ';
                out2+=to_string(a[qmax.front()]); out2+=' '; }
  }
  if(!out1.empty()){ out1.pop_back(); out2.pop_back(); }
  cout<<out1<<"\n"<<out2<<"\n"; return 0; }''')

S(id='cl-051', src='洛谷 P1908 逆序对', title='逆序对', diff=4, tags=['树状数组', '离散化'],
  st='给定正整数序列（可能有重复），求满足 i<j 且 ai>aj 的有序对数目。',
  inp='第一行 n；第二行 n 个数，每个不超过 10^9。',
  outp='一行一个整数，逆序对数目。',
  con='1 ≤ n ≤ 5×10^5（本地测试最大 2×10^5）。',
  samples=[('6\n5 4 2 6 3 1', '11')],
  gen=lambda r: ['1\n1', '3\n1 1 1', '4\n4 3 2 1'] +
                [(lambda n: '%d\n' % n + ' '.join(str(r.randint(1, 10**9)) for _ in range(n)))(r.randint(1, 200000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; cin>>n; vector<int> a(n); for(auto&x:a) cin>>x;
  vector<int> vals=a; sort(vals.begin(), vals.end()); vals.erase(unique(vals.begin(), vals.end()), vals.end());
  int m=vals.size(); vector<long long> bit(m+1, 0);
  auto add=[&](int i){ for(;i<=m;i+=i&-i) bit[i]++; };
  auto pre=[&](int i){ long long s=0; for(;i>0;i-=i&-i) s+=bit[i]; return s; };
  long long ans=0;
  for(int i=0;i<n;i++){ int r=lower_bound(vals.begin(), vals.end(), a[i])-vals.begin()+1;
    ans+= i - pre(r); add(r); }
  cout<<ans<<"\n"; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ int n; cin>>n; vector<long long> a(n); for(auto&x:a) cin>>x;
  long long cnt=0; for(int i=0;i<n;i++) for(int j=i+1;j<n;j++) if(a[i]>a[j]) cnt++;
  cout<<cnt<<"\n"; return 0; }''')

S(id='cl-052', src='洛谷 P3375 【模板】KMP', title='KMP 字符串匹配模板', diff=4, tags=['字符串', 'KMP', '模板'],
  st='求 s2 在 s1 中所有出现位置（1 起始，升序）；再对 s2 的每个前缀求最长 border（既是前缀又是后缀、不等于自身的子串）长度。',
  inp='第一行 s1；第二行 s2；均只含大写字母。',
  outp='若干行出现位置；最后一行 |s2| 个整数表示各前缀最长 border 长度。',
  con='1 ≤ |s1|, |s2| ≤ 10^6（本地测试最大 2×10^5）。',
  samples=[('ABABABC\nABA', '1\n3\n0 0 1')],
  gen=lambda r: ['A\nA', 'AAA\nAA', 'AB\nBA'] +
                [ (lambda n, m: ''.join(r.choice('AB') for _ in range(n)) + '\n' + ''.join(r.choice('AB') for _ in range(m)))(r.randint(1, 200000), r.randint(1, 1000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  string s1,s2; cin>>s1>>s2; int n=s1.size(), m=s2.size();
  vector<int> pi(m, 0);
  for(int i=1;i<m;i++){ int j=pi[i-1];
    while(j>0 && s2[i]!=s2[j]) j=pi[j-1];
    if(s2[i]==s2[j]) j++;
    pi[i]=j; }
  int j=0;
  for(int i=0;i<n;i++){
    while(j>0 && s1[i]!=s2[j]) j=pi[j-1];
    if(s1[i]==s2[j]) j++;
    if(j==m){ cout<<i-m+2<<"\n"; j=pi[j-1]; }
  }
  for(int i=0;i<m;i++) cout<<pi[i]<<" \n"[i==m-1];
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ string s1,s2; cin>>s1>>s2; int n=s1.size(), m=s2.size();
  for(int i=0;i+m<=n;i++) if(s1.compare(i, m, s2)==0) cout<<i+1<<"\n";
  for(int len=1;len<=m;len++){ int best=0;
    for(int b=1;b<len;b++) if(s2.compare(0, b, s2, len-b, b)==0) best=max(best, b);
    cout<<best<<" \n"[len==m]; }
  return 0; }''')

S(id='cl-053', src='洛谷 P3366 【模板】最小生成树', title='最小生成树模板', diff=4, tags=['图论', '并查集', '模板'],
  st='无向带权图求最小生成树边权和；不连通输出 orz。',
  inp='第一行 N, M；接下来 M 行每行 Xi, Yi, Zi。',
  outp='一行整数或 orz。',
  con='1 ≤ N ≤ 5000，1 ≤ M ≤ 2×10^5，1 ≤ Zi ≤ 10^4。',
  samples=[('4 5\n1 2 2\n1 3 2\n1 4 3\n2 3 4\n3 4 3', '7')],
  gen=lambda r: ['1 0', '2 0', '2 1\n1 2 5', '3 2\n1 2 1\n2 3 1'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + '\n'.join('%d %d %d' % (r.randint(1, n), r.randint(1, n), r.randint(1, 10000)) for _ in range(m)))(r.randint(1, 5000), r.randint(0, 200000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
vector<int> f;
int find(int x){ return f[x]==x?x:f[x]=find(f[x]); }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<array<int,3>> e(m);
  for(auto&t:e) cin>>t[1]>>t[2]>>t[0];
  sort(e.begin(), e.end());
  f.resize(n+1); iota(f.begin(), f.end(), 0);
  long long sum=0; int used=0;
  for(auto&t:e){ int a=find(t[1]), b=find(t[2]);
    if(a!=b){ f[a]=b; sum+=t[0]; used++; } }
  if(used==n-1) cout<<sum<<"\n"; else cout<<"orz\n";
  return 0; }''')

S(id='cl-054', src='洛谷 P3371 【模板】单源最短路径（弱化版）', title='单源最短路径模板', diff=4, tags=['图论', '最短路', '模板'],
  st='有向带权图（边权非负，可能有重边），输出从 s 到所有点的最短路长度；不可达输出 2147483647。',
  inp='第一行 n, m, s；接下来 m 行每行 u, v, w。',
  outp='一行 n 个整数，空格隔开。',
  con='1 ≤ n ≤ 10^4，1 ≤ m ≤ 5×10^5，w ≥ 0，∑w < 2^31。',
  samples=[('4 6 1\n1 2 2\n2 3 2\n2 4 1\n1 3 5\n3 4 3\n1 4 4', '0 2 4 3')],
  gen=lambda r: ['1 0 1', '2 1 2\n1 2 3', '3 2 1\n1 2 1\n2 3 1'] +
                [ (lambda n, m: '%d %d %d\n' % (n, m, r.randint(1, n)) + '\n'.join('%d %d %d' % (r.randint(1, n), r.randint(1, n), r.randint(0, 10000)) for _ in range(m)))(r.randint(1, 10000), r.randint(0, 500000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m,s; cin>>n>>m>>s; vector<vector<pair<int,int>>> g(n+1);
  for(int i=0;i<m;i++){ int u,v,w; cin>>u>>v>>w; g[u].push_back({v,w}); }
  const long long INF=2147483647LL;
  vector<long long> dist(n+1, INF); dist[s]=0;
  priority_queue<pair<long long,int>, vector<pair<long long,int>>, greater<pair<long long,int>>> pq;
  pq.push({0, s});
  while(!pq.empty()){ auto [d,u]=pq.top(); pq.pop();
    if(d!=dist[u]) continue;
    for(auto [v,w]:g[u]) if(dist[v]>d+w){ dist[v]=d+w; pq.push({dist[v], v}); } }
  for(int i=1;i<=n;i++) cout<<dist[i]<<" \n"[i==n];
  return 0; }''')

S(id='cl-055', src='洛谷 P3372 【模板】线段树 1', title='线段树模板', diff=4, tags=['线段树', '懒标记', '模板'],
  st='维护数列：操作 1 x y k 将区间 [x,y] 每个数加 k；操作 2 x y 输出区间和。',
  inp='第一行 n, m；第二行 n 个正整数；接下来 m 行每行 3 或 4 个整数表示操作。',
  outp='若干行，所有操作 2 的结果。',
  con='1 ≤ n, m ≤ 10^5，ai, k 为正数，任意时刻数列和不超过 2×10^18。',
  samples=[('5 5\n1 5 4 2 3\n2 2 4\n1 2 3 2\n2 3 4\n1 1 5 1\n2 1 4', '11\n8\n20')],
  gen=lambda r: ['1 1\n1\n2 1 1', '3 3\n1 2 3\n1 1 3 1\n2 1 3'] +
                [ (lambda n, m: '%d %d\n' % (n, m) + ' '.join(str(r.randint(1, 1000)) for _ in range(n)) + '\n' +
                    '\n'.join((lambda t: (lambda a, b: ('1 %d %d %d' % (a, b, r.randint(1, 1000))) if t==1 else ('2 %d %d' % (a, b)))(*sorted((r.randint(1, n), r.randint(1, n)))))(r.randint(1, 2)) for _ in range(m))
                  )(r.randint(1, 100000), r.randint(1, 100000)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int n; vector<long long> tr, lz;
void build(int o,int l,int r, const vector<long long>&a){
  if(l==r){ tr[o]=a[l]; return; }
  int mid=(l+r)/2; build(o*2,l,mid,a); build(o*2+1,mid+1,r,a); tr[o]=tr[o*2]+tr[o*2+1]; }
void push(int o,int l,int r){ if(lz[o]){ int mid=(l+r)/2;
  tr[o*2]+=lz[o]*(mid-l+1); lz[o*2]+=lz[o];
  tr[o*2+1]+=lz[o]*(r-mid); lz[o*2+1]+=lz[o]; lz[o]=0; } }
void upd(int o,int l,int r,int ql,int qr,long long k){
  if(ql<=l&&r<=qr){ tr[o]+=k*(r-l+1); lz[o]+=k; return; }
  push(o,l,r); int mid=(l+r)/2;
  if(ql<=mid) upd(o*2,l,mid,ql,qr,k);
  if(qr>mid) upd(o*2+1,mid+1,r,ql,qr,k);
  tr[o]=tr[o*2]+tr[o*2+1]; }
long long qry(int o,int l,int r,int ql,int qr){
  if(ql<=l&&r<=qr) return tr[o];
  push(o,l,r); int mid=(l+r)/2; long long s=0;
  if(ql<=mid) s+=qry(o*2,l,mid,ql,qr);
  if(qr>mid) s+=qry(o*2+1,mid+1,r,ql,qr);
  return s; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int m; cin>>n>>m; vector<long long> a(n+1); for(int i=1;i<=n;i++) cin>>a[i];
  tr.assign(4*n+4, 0); lz.assign(4*n+4, 0); build(1,1,n,a);
  for(int i=0;i<m;i++){ int op; cin>>op;
    if(op==1){ int x,y; long long k; cin>>x>>y>>k; upd(1,1,n,x,y,k); }
    else { int x,y; cin>>x>>y; cout<<qry(1,1,n,x,y)<<"\n"; } }
  return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n,m; cin>>n>>m; vector<long long> a(n+1); for(int i=1;i<=n;i++) cin>>a[i];
  for(int i=0;i<m;i++){ int op; cin>>op;
    if(op==1){ int x,y; long long k; cin>>x>>y>>k; for(int j=x;j<=y;j++) a[j]+=k; }
    else { int x,y; cin>>x>>y; long long s=0; for(int j=x;j<=y;j++) s+=a[j]; cout<<s<<"\n"; } }
  return 0; }''')

S(id='cl-056', src='洛谷 P3811 【模板】模意义下的乘法逆元', title='乘法逆元模板', diff=4, tags=['数论', '逆元', '模板'],
  st='给定 n, p（p 为质数，n<p），求 1..n 每个整数在模 p 意义下的乘法逆元。',
  inp='一行两个正整数 n, p。',
  outp='n 行，第 i 行表示 i 的逆元。',
  con='1 ≤ n ≤ 3×10^6（本地测试最大 10^6），n < p < 20000528，p 为质数。',
  samples=[('10 13', '1\n7\n9\n10\n8\n11\n2\n5\n3\n4')],
  gen=lambda r: ['1 2', '5 7', '20 23'] +
                ['%d %d' % (r.randint(1, 1000000), 20000507) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int n; long long p; cin>>n>>p;
  vector<long long> inv(n+1); inv[1]=1;
  for(int i=2;i<=n;i++) inv[i]=(p - p/i)*inv[p%i]%p;
  string out; out.reserve(n*9);
  for(int i=1;i<=n;i++){ out+=to_string(inv[i]); out+='\n'; }
  cout<<out; return 0; }''',
  brute=r'''#include <bits/stdc++.h>
using namespace std;
long long pw(long long a,long long b,long long p){ long long r=1; a%=p;
  while(b){ if(b&1) r=r*a%p; a=a*a%p; b>>=1; } return r; }
int main(){ int n; long long p; cin>>n>>p;
  for(int i=1;i<=n;i++) cout<<pw(i, p-2, p)<<"\n";
  return 0; }''')

S(id='cl-057', src='洛谷 P1939 矩阵加速（数列）', title='矩阵加速数列', diff=4, tags=['矩阵快速幂', '递推'],
  st='数列 a 满足 a1=a2=a3=1，ax = a(x-1) + a(x-3)（x≥4）。求 an mod (10^9+7)。',
  inp='第一行 T；接下来 T 行每行一个正整数 n。',
  outp='T 行，每行一个非负整数。',
  con='1 ≤ T ≤ 100，1 ≤ n ≤ 2×10^9。',
  samples=[('3\n6\n8\n10', '4\n9\n19')],
  gen=lambda r: ['1\n1', '1\n2', '1\n3', '1\n4', '1\n2000000000'] +
                [(lambda T: '%d\n' % T + '\n'.join(str(r.randint(1, 2*10**9)) for _ in range(T)))(r.randint(1, 100)) for _ in range(2)],
  sol=r'''#include <bits/stdc++.h>
using namespace std;
const long long MOD=1000000007;
typedef array<array<long long,3>,3> Mat;
Mat mul(const Mat&A,const Mat&B){ Mat C{};
  for(int i=0;i<3;i++) for(int k=0;k<3;k++) if(A[i][k])
    for(int j=0;j<3;j++) C[i][j]=(C[i][j]+A[i][k]*B[k][j])%MOD;
  return C; }
int main(){ ios::sync_with_stdio(false); cin.tie(nullptr);
  int T; cin>>T;
  Mat base{}; base[0][0]=1; base[0][2]=1; base[1][0]=1; base[2][1]=1;
  while(T--){ long long n; cin>>n;
    if(n<=3){ cout<<1<<"\n"; continue; }
    Mat R{}; for(int i=0;i<3;i++) R[i][i]=1;
    long long e=n-3; Mat B=base;
    while(e){ if(e&1) R=mul(R,B); B=mul(B,B); e>>=1; }
    // 状态向量 (a3,a2,a1)=(1,1,1)
    long long ans=(R[0][0]+R[0][1]+R[0][2])%MOD;
    cout<<ans<<"\n"; }
  return 0; }''')
