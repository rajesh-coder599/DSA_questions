// https://codeforces.com/contest/2301/problem/D


#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,m;
        cin>>n>>m;
        vector<long long> a(n);
        vector<long long> b(m);
        for (int i=0;i<n;i++)
        cin>>a[i];
        for (int i=0;i<m;i++)
        cin>>b[i];
        sort(a.rbegin(),a.rend());
        sort(b.rbegin(),b.rend());
        long long ans=-1e18;
        long long v=0;
        for (int i=0;i<min(n,m);i++){
            v+=2*(a[i]+b[i]);
            ans=max(ans,v-min(a[i],b[i]));
            if (i+1<n)
            ans=max(ans,v+a[i+1]);
            if (i+1<m)
            ans=max(ans,v+b[i+1]);
        }
        cout<<ans<<endl;
    }
}