/* Standalone exact checker for the supplied finite conditional original words. No search code, numerical normalisation, source proposal, SAT, or external library. Compile without -DNDEBUG. */
#undef NDEBUG
#include <array>
#include <bitset>
#include <cassert>
#include <iostream>
#include <vector>
#include <string>
using namespace std;
using Rel=array<bitset<1024>,1024>;static array<Rel,4> rel;
static long long clauses,heads,fin,improve,full,fund,cyc;static int A,P,strong;
void primitive(int i,int X,int Y){
 assert(0<=i&&i<4&&0<=X&&X<1024&&0<=Y&&Y<1024&&X!=Y);
 // Additivity: cancel common labels. Add every possible disjoint physical background.
 int common=X&Y;int a=X-common,b=Y-common;
 for(int u=0;u<1024;u++)if(!(u&(a|b)))rel[i][a+u].set(b+u);
}
static array<Rel,4> lifted;
void saturate(){if(!strong){for(auto &r:rel)for(int q=1023;q>=0;q--)for(auto &s:r)if(s[q])s|=r[q];return;}for(int i=0;i<4;i++){
 auto&r=rel[i];for(;;){for(int q=1023;q>=0;q--)for(auto&s:r)if(s[q])s|=r[q];bool more=false;
 // Derived X+Z >= Y+Z implies X>=Y by ordinary additivity. Independently visit every current comparison, cancel its shared atoms, and re-add all disjoint backgrounds.
 for(int x=1023;x>=0;x--)for(int y=1023;y>=0;y--)if(x!=y && r[x][y]){int k=x&y,a=x-k,b=y-k;if(!lifted[i][a][b]){lifted[i][a].set(b);int f=1023-a-b;for(int u=f;;u=(u-1)&f){if(!r[a+u][b+u]){r[a+u].set(b+u);more=true;}if(!u)break;}}}
 if(!more)break;}}}

#include <set>
#include <tuple>
using Atom=tuple<int,int,int>;
Atom key(int i,int a,int b){int both=a&b;return {i,a-both,b-both};}
int main(){ios::sync_with_stdio(false);int n,tot;cin>>A>>P>>n>>tot;assert(A>=0&&A<4&&P>0&&P<512&&tot>=0);strong=1;
 for(auto&r:rel)for(int x=0;x<1024;x++)r[x].set(x);
 for(int j=0;j<n;j++){int i,x,y;cin>>i>>x>>y;primitive(i,x,y);}saturate();
 for(int j=0;j<tot;j++){
  int kind;array<int,4>w;cin>>kind;assert(kind==0||kind==3||kind==4);int occupied=0,h=0;
  for(int&i:w){cin>>i;assert(i>0&&i<1024&&!(occupied&i));occupied|=i;h+=(i==512);}
  if(kind==0)assert(occupied==1023);else assert(h==1);
  if(kind==4)assert(w[A]!=P&&w[A]!=512);
  int k;cin>>k;assert(k>=0);set<Atom> claimed,occurs;for(int u=0;u<k;u++){int i,x,y;cin>>i>>x>>y;assert(x>=0&&x<1024&&y>=0&&y<1024&&!(x&y)&&x!=y&&i>=0&&i<4&&claimed.insert({i,x,y}).second);}
  vector<Atom> require; vector<int> credited[4];
  for(int i=0;i<4;i++){if(kind!=0&&w[i]==512)continue;if(kind)require.emplace_back(i,kind==4&&i==A?P:512,w[i]);
   for(int l=0;l<4;l++)if(i!=l)for(int g=0;g<10;g++)if(w[l]&(1<<g)){require.emplace_back(i,w[l]^(1<<g),w[i]);heads++;}}
  for(auto [i,head,own]:require)if(claimed.count(key(i,head,own))){occurs.insert(key(i,head,own));credited[i].push_back(head);}
  assert(occurs==claimed);
  for(int i=0;i<4;i++)if(kind&&w[i]!=512){
   int lb=kind==4&&i==A?P:512;bool ok=rel[i][w[i]][lb];for(int c:credited[i])if(rel[i][c][lb])ok=true;assert(ok);credited[i].push_back(lb);}
  for(auto [i,head,own]:require){
   bool ok=rel[i][own][head];for(int c:credited[i])if(rel[i][c][head])ok=true;assert(ok);}
 }assert(cin);cout<<tot<<" "<<heads<<"\n";
}
