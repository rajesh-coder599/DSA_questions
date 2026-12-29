// https://codeforces.com/contest/2300/problem/D


#include<iostream>
#include<algorithm>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,m;
        cin>>n>>m;
        int mod=998244353;
        long long ans=1;
        for (int i=1;i<=n;i++){
            int x;
            cin>>x;
            ans=ans*min(i,m-x+1)%mod;
        }
        cout<<ans%mod<<endl;
    }
}