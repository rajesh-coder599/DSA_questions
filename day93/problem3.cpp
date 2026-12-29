// https://codeforces.com/problemset/problem/2275/D


#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        long long n,k;
        cin>>n>>k;
        vector<long long> s(n),extra(n,0);
        long long cap=3e18;
        for (int i=0;i<n;i++){
            long long a,b,c;
            cin>>a>>b>>c;
            s[i]=a+b+c;
            if (a==b && b==c)
            cap=min(cap,s[i]);
            if (a<=b && b<=c){
                extra[i]=2*(min(b-a,c-b)+1);
            }
        }
        long long lo=-3e9,hi=cap,ans=lo;
        while (lo<=hi){
            long long mid=(lo+hi)/2,op=0;
            for (int i=0;i<n && op<=k;i++){
                if (s[i]<mid)
                op+=mid-s[i]+extra[i];
            }
            if (op<=k){
                ans=mid;
                lo=mid+1;
            }
            else
            hi=mid-1;
        }
        cout<<ans<<endl;
    }
}