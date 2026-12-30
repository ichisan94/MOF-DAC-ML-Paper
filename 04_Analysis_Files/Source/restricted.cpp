#include<bits/stdc++.h>
using namespace std;
int main(){
mt19937 rng(1847);vector<double> c,w;vector<int>g,u,idx,st; double a,b;int h,j,id;
while(cin>>a>>b>>h>>j>>id){if(g.empty()||h!=g.back())st.push_back(g.size());g.push_back(h);c.push_back(a);w.push_back(b);u.push_back(j);idx.push_back(id);}
int n=g.size();st.push_back(n);vector<pair<double,int>> z(n);cout<<"overlap\n";
for(int t=0;t<10000;t++){for(int i=1;i<st.size();i++)shuffle(w.begin()+st[i-1],w.begin()+st[i],rng);
for(int i=0;i<n;i++)z[i]={-c[i]/w[i],idx[i]};
nth_element(z.begin(),z.begin()+((n+99)/100),z.end());int k=0;static vector<int> flags(n);if(!t)for(int i=0;i<n;i++)flags[idx[i]]=u[i];
for(int i=0;i<((n+99)/100);i++)k+=flags[z[i].second];cout<<k<<"\n";}
}
