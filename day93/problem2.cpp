// https://codeforces.com/problemset/problem/2277/C

#include<iostream>
#include<vector>
#include<queue>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,m;
        cin>>n>>m;
        vector<vector<int>> adj(n+1);
        for (int i=1;i<n;i++){
            int x,y;
            cin>>x>>y;
            adj[x].push_back(y);
            adj[y].push_back(x);
        }
        queue<int> q;
        int curr_dis=0;
        q.push(n);
        vector<int> dist(n+1,-1);
        vector<int> seen(n+1,false);
        seen[n]=true;
        while (!q.empty()){
            int l=q.size();
            while (l--){
                int u=q.front();
                q.pop();
                dist[u]=curr_dis;
                if (u==1)
                continue;
                for (int i=0;i<adj[u].size();i++){
                    if (seen[adj[u][i]]==false){
                        q.push(adj[u][i]);
                        seen[adj[u][i]]=true;
                    }
                }
            }
            curr_dis++;
        }
        int ans=dist[1];
        for (int i=0;i<m;i++){
            int v;
            cin>>v;
            ans=max(ans,dist[v]+1);
        }
        cout<<ans<<endl;
    }
}