/* Standard watched-literal RUP checker.  Input n,m,k, m authenticated physical/arithmetic clauses and k claimed RUP additions in signed dimacs. Deletion hints are safely ignored, i.e. we retain the stronger established formula. */
#undef NDEBUG
#include <cassert>
#include <vector>
#include <iostream>
#include <algorithm>
#include <cstdlib>
using namespace std;
struct Check{
 int N; bool falseF=false; vector<vector<int>> db,wt;vector<int>unit,trail,v;
 Check(int n):N(n),wt(2*n),v(n+1,0){}
 int ix(int l){return 2*(abs(l)-1)+(l<0);}
 int value(int l){return (l>0?1:-1)*v[abs(l)];}
 bool assign(int l){if(value(l)<0)return false;if(!value(l)){v[abs(l)]=l>0?1:-1;trail.push_back(l);}return true;}
 void add(vector<int> a){if(a.empty()){falseF=true;return;}if(a.size()==1){unit.push_back(a.front());return;}int k=db.size();db.push_back(a);wt[ix(a[0])].push_back(k);wt[ix(a[1])].push_back(k);}
 bool conflict(const vector<int>&a){if(falseF)return true;for(int l:trail)v[abs(l)]=0;trail.clear();
 for(int l:unit)if(!assign(l))return true;for(int l:a)if(!assign(-l))return true;
 for(size_t p=0;p<trail.size();p++){int bad=-trail[p];auto&w=wt[ix(bad)];for(size_t z=0;z<w.size();){auto& c=db[w[z]];if(c[0]!=bad){assert(c[1]==bad);swap(c[0],c[1]);}if(value(c[1])>0){z++;continue;}
 size_t j=2;for(;j<c.size();j++)if(value(c[j])>=0)break;if(j<c.size()){swap(c[0],c[j]);wt[ix(c[0])].push_back(w[z]);w[z]=w.back();w.pop_back();continue;}
 if(!assign(c[1]))return true;z++;}}return false;}
};
int main(){ios::sync_with_stdio(false);int n,m,k;assert(cin>>n>>m>>k);assert(n>=0&&m>=0&&k>0);Check c(n);bool terminal=false;
for(int j=0;j<m+k;j++){vector<int>a;int l;while(true){assert(cin>>l);if(!l)break;assert(abs(l)<=n&&find(a.begin(),a.end(),l)==a.end());a.push_back(l);}if(j>=m){assert(c.conflict(a));terminal|=a.empty();}c.add(a);}assert(terminal);cout<<"RUP PASS "<<k<<"\n";}
