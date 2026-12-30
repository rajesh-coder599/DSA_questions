// https://codeforces.com/contest/2301/problem/C

#include<iostream>
#include<vector>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,k;
        cin>>n>>k;
        vector<long long> a(n);
        for (int i=0;i<n;i++){
            cin>>a[i];
        }
        long long ans=0;
        vector<vector<long long>> grps(1,a);
        for (int b=19;b>=0;b--){
            long long w=1ll<<b;
            vector<vector<long long>> ngrp;
            bool grpf=false;
            for (auto grp:grps){
                vector<long long> o,z;
                for (auto x:grp){
                    if (x&w)
                    o.push_back(x);
                    else
                    z.push_back(x);
                }
                if (o.size()>=k){
                    ngrp.push_back(o);
                    grpf=true;
                }
                if (z.size()>=k){
                    ngrp.push_back(z);
                    grpf=true;
                }
            }
            if (grpf){
                grps=ngrp;
            }
            else{
                ans+=w;
            }
        }
        cout<<ans<<endl;
    }
}