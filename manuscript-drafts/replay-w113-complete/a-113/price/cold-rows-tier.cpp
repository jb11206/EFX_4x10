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
static void word(int kind,const array<int,4>&own,int ci=-1,int L=0,int R=0){
 assert(0<=kind&&kind<=4);int inventory=0;
 for(int q:own){assert(q>0&&q<1024&&!(inventory&q));inventory|=q;}
 if(kind==0)assert(inventory==1023);
 if(kind>=3){int h=0;for(auto q:own)h+=int(q==512);assert(h==1);}
 if(kind==2||kind==4)assert(A>=0&&A<4&&own[A]!=P&&own[A]!=512); // differs physically, hence in price at the stipulated subset-generic marker
 auto ge=[&](int i,int x,int y){return rel[i][x][y]||(i==ci&&rel[i][x][L]&&rel[i][R][y]);};
 for(int i=0;i<4;i++){
  if(kind)assert(ge(i,own[i],((kind==2||kind==4)&&i==A)?P:512));
  if(kind>=3 && own[i]==512)continue;
  for(int j=0;j<4;j++)if(i!=j)for(int g=0;g<10;g++)if(own[j]&(1<<g)){
   assert(ge(i,own[i],own[j]^(1<<g)));heads++;
  }
 }clauses++;
}
int main(){ios::sync_with_stdio(false);int jobs;cin>>jobs;assert(jobs>=0);
 for(int job=0;job<jobs;job++){
  int n,k;cin>>strong>>A>>P>>n>>k;assert(strong==0||strong==1);assert(n>0&&k>0);for(auto&r:lifted)for(auto&u:r)u.reset();for(auto&r:rel)for(int v=0;v<1024;v++){r[v].reset();r[v][v]=true;}
  for(int a=0;a<n;a++){int i,x,y;cin>>i>>x>>y;primitive(i,x,y);}
  vector<array<int,3>> pending;int previous=-1;bool done=false;
  for(int step=0;step<k;step++){
   string ty;int dep;cin>>ty>>dep;assert(dep>=0&&dep>=previous&&!done);
   if(previous!=dep){for(auto p:pending)primitive(p[0],p[1],p[2]);pending.clear();saturate();previous=dep;}
   if(ty=="CYCLE"){int i,x,y;cin>>i>>x>>y;assert(x!=y&&i>=0&&i<4&&x>=0&&x<1024&&y>=0&&y<1024&&rel[i][x][y]&&rel[i][y][x]);cyc++;done=true;}
   else if(ty=="ADD"){
    int i,x,y,kind;array<int,4>w;cin>>i>>x>>y>>kind;for(int &v:w)cin>>v;assert(x!=y&&i>=0&&i<4&&x>=0&&x<1024&&y>=0&&y<1024);
    word(kind,w,i,y,x);pending.push_back({i,x,y});
   }else{assert(ty=="END");int kind;cin>>kind;array<int,4>w;for(int&v:w)cin>>v;word(kind,w);fin++;if(kind==0)full++;else if(kind==1||kind==3)fund++;else improve++;done=true;}
  }assert(done&&cin);
 }cout<<jobs<<" "<<clauses<<" "<<heads<<" "<<fin<<" "<<full<<" "<<fund<<" "<<improve<<" "<<cyc<<"\n";
}
