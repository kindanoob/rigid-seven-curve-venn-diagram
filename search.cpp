// Search by OpenAI Codex for rigid seven-curve Venn diagrams with 21 meeting points and sevenfold symmetry.
// It looks at one family of drawings only, so it doesn't find every possible diagram.
//   g++ -std=c++20 -O3 -o search search.cpp
//   ./search hits.txt        (about half a minute; on Windows .\search hits.txt)
// Every line of hits.txt is one hit: three rows of 14 region labels, the third row written backwards
// compared with diagrams.txt. Many hits are the same diagram, see classes.cpp.
// The output was changed by Claude: all hits go to a file instead of the first two to the screen.
#include <fstream>
#include <iostream>
#include <vector>
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <ctime>
using namespace std;
using P=vector<int>;
ofstream out;
const int n=7, all=127;
int orb[128],popc[128],B[15],A[9],d[8],b,c,a,r,s,t;
long long trials,basecycles,bridges,tails1,solutions;
bool strict=true;P fa,fb,fc;
int roll(int x,int k){k=(k+n)%n;return ((x<<k)&127)|(x>>(7-k));}
bool valid(P &p,bool complete=true){
 if(p.size()!=14)return false;
 int m[7]={};for(int i=0;i<14;i++){
   int u=p[i]^p[(i+1)%14];if(popc[u]!=1)return false;
   if(++m[__builtin_ctz(u)]>2)return false;
   for(int j=0;j<i-1;j++){
     int l=min(i-j,14-i+j);
     if(l==1)continue;
     int h=popc[p[i]^p[j]];
     if(!h||(h==1&&(strict||l>=5)))return false;
   }
 }
 return true;
}
bool conn(){
 P nb[128];
 for(P *fp:{&fa,&fb,&fc})for(int k=0;k<7;k++)for(int j=0;j<14;j++){
  int x=roll((*fp)[j],k),y=roll((*fp)[(j+1)%14],k);
  nb[x].push_back(y);nb[y].push_back(x);
 }
 for(int z=0;z<=1;z++){
   bool seen[128]={};int q[128]={z},size=1;seen[z]=true;
   for(int i=0;i<size;i++)for(int y:nb[q[i]])if((y&1)==z&&!seen[y])seen[y]=1,q[size++]=y;
   if(size!=64)return false;
 }
 return true;
}
void tail(const P&f,int idx,int e,int left,int mask,P&branch){
 int x=branch.back();
 if(popc[x^e]>left)return;
 if(left){
   for(int i=0;i<7;i++){
     int y=x^(1<<i);if(mask&orb[y])continue;
     if(y==0||y==127){if(left!=1||y!=e)continue;}
     branch.push_back(y);tail(f,idx,e,left-1,mask|orb[y],branch);branch.pop_back();
   }
   return;
 }
 P g;for(int j=0;j<idx;j++)g.push_back(f[j]);
 g.insert(g.end(),branch.begin(),branch.end());
 for(int j=int(branch.size())-2;j>=0;j--)g.push_back(roll(branch[j],-t));
 for(int j=idx+1;j<int(f.size())-1;j++)g.push_back(roll(f[j],-t));
 if(!valid(g))return;
 if(e==0){
   tails1++;fb=g;P h(A,A+a+1);
   for(int j=b+1;j<=14;j++)h.push_back(roll(B[j],t));
   for(int j=0;j<int(h.size())-1;j++)if(popc[h[j]^all]<=s){
    P l{h[j]};tail(h,j,all,s,mask,l);
   }
 }else{
   fc=g;if(!conn())return;
   ++solutions;for(P *v:{&fa,&fb,&fc})for(int j:*v)out<<j<<" ";out<<"\n";
 }
}
void bridge(int i,int mask){
 int y=roll(B[b],t);
 if(popc[A[i]^y]>a-i)return;
 if(i==a-1){
   A[a]=y;bridges++;P f(A,A+a+1);
   for(int j=b-1;j>=0;j--)f.push_back(roll(B[j],t));
   for(int j=0;j<int(f.size())-1;j++)if(popc[f[j]]<=r){
     P p{f[j]};tail(f,j,0,r,mask,p);
   }
   return;
 }
 for(int j=0;j<7;j++){
   int x=A[i]^(1<<j);if(mask&orb[x]||!x||x==127)continue;
   A[i+1]=x;bridge(i+1,mask|orb[x]);
 }
}
void cycle(int i,int mask){
 trials++;
 if(i==13){
    if(popc[B[i]^B[0]]!=1)return;
    B[14]=B[0];fa=P(B,B+14);if(!valid(fa))return;
    basecycles++; A[0]=B[0];
    for(r=1;r<=5;r++)for(s=1;s<=6-r;s++){
       a=7-r-s;b=7-r+s;c=14-b;
       for(t=1;t<=6;t++)bridge(0,mask);
    }
    return;
 }
 for(int j=0;j<7;j++){
   if(d[j]==2)continue;
   int x=B[i]^(1<<j);if(!x||x==127||orb[x]&mask)continue;
   if(popc[x^B[0]]>13-i)continue;
   bool good=true;
   for(int k=0;k<i;k++){int len=min(i+1-k,13-i+k);if(len>1&&(strict||len>=5)&&popc[x^B[k]]==1){good=false;break;}}
   if(!good)continue;
   B[i+1]=x;d[j]++;cycle(i+1,mask|orb[x]);d[j]--;
 }
}
int main(int argc,char**argv){
 if(argc!=2){cout<<"usage: search hits.txt"<<endl;return 1;}out.open(argv[1]);int m=0;
 for(int x=0;x<=127;x++){popc[x]=__builtin_popcount(x);if(orb[x])continue;
 for(int k=0;k<7;k++)orb[roll(x,k)]=1<<m;m++;}
 for(int x=1;x<127;x++){
  if(popc[x]>3)continue;
  bool small=true;for(int k=1;k<7;k++)if(roll(x,k)<x)small=false;
  if(small){B[0]=x;cycle(0,orb[x]);cout<<x<<" "<<trials<<" "<<basecycles<<" "<<bridges<<" "<<tails1<<" "<<solutions<<" "<<double(clock())/CLOCKS_PER_SEC<<endl;}
 }
}
