// https://codeforces.com/contest/2301/problem/E


#include<iostream>
#include<vector>
#include<set>
#include<algorithm>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,m;
        cin>>n>>m;
        vector<long long> mook(n+1);
        long long mx=0;
        for (int i=1;i<=n;i++){
            cin>>mook[i];
            mx=max(mx,mook[i]);
        }
        vector<vector<int>> adj(n+1);
        for (int i=0;i<m;i++){
            long long u,v;
            cin>>u>>v;
            adj[u].push_back(v);
            adj[v].push_back(u);
        }
        vector<int> seen(n+1,-1);
        set<pair<long long,long long>> s;
        for (int i=1;i<=n;i++){
            if (mook[i]==mx)
            s.insert({0,i});
        }
        long long ans=0;
        while (!s.empty()){
            pair<long long,long long> p=*s.begin();
            s.erase(s.begin());
            long long d=p.first;
            long long node=p.second;
            if (seen[node]==1)
            continue;
            seen[node]=1;
            ans=max(ans,d);
            for (auto child:adj[node]){
                if (seen[child]==1)
                continue;
                long long nd=max(d+1,mx-mook[child]);
                s.insert({nd,child});
            }
        }
        cout<<ans<<endl;
    }
}