#include <bits/stdc++.h>
using namespace std;
int main(){
 ios::sync_with_stdio(false);cin.tie(nullptr);
 int N,Q,lam,e,k;cin>>N>>Q>>lam>>e>>k;
 if(!cin || k>40 || N<1 || Q<2) return 2;
 vector<vector<int>> mul(Q,vector<int>(Q));for(auto&r:mul)for(int &x:r)cin>>x;
 vector<int> q(N),qi(N),neg(N),v(N);for(int&x:q)cin>>x;for(int&x:qi)cin>>x;for(int&x:neg)cin>>x;
 vector<vector<int>> sub(N,vector<int>(N)),chi(N,vector<int>(N));for(auto&r:sub)for(int &x:r)cin>>x;for(auto&r:chi)for(int &x:r)cin>>x;
 for(int&x:v)cin>>x;
 vector<vector<int>> kb(k,vector<int>(N));for(auto&r:kb)for(int &x:r)cin>>x;
 uint64_t num=1ULL<<k, reflection=0,points=0;int C=mul[lam][e];
 vector<vector<int>> sols;
 for(uint64_t z=0;z<num;z++){
  if(z){int j=__builtin_ctzll(z);for(int x=0;x<N;x++)v[x]^=kb[j][x];}
  bool ok=true;for(int x=1;x<N;x++)if(mul[v[x]][v[neg[x]]]!=qi[x]){ok=false;break;}
  if(!ok)continue;reflection++;
  for(int x=0;x<N&&ok;x++)for(int y=0;y<N;y++){
   int a=0;for(int t=0;t<N;t++)a^=mul[q[t]][mul[v[sub[x][t]]][mul[v[t]][v[sub[y][t]]]]];
   if((a^C)!=mul[chi[x][y]][mul[v[x]][v[y]]]){ok=false;break;}
  }
  if(ok){points++;sols.push_back(v);}
 }
 cout<<"{\"tested\":"<<num<<",\"reflection\":"<<reflection<<",\"count\":"<<points<<",\"points\":[";
 for(size_t i=0;i<sols.size();i++){if(i)cout<<",";cout<<"[";for(int j=0;j<N;j++){if(j)cout<<",";cout<<sols[i][j];}cout<<"]";}cout<<"]}\n";
}
