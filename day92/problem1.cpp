// https://codeforces.com/contest/2305/problem/D



#include<iostream>
#include<map>
#include<algorithm>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        map<long long,long long> freq;
        for (int i=0;i<n;i++){
            long long temp;
            cin>>temp;
            freq[temp]+=1;
        }
        long long ans=0;
        for ( auto iter=freq.begin();iter!=freq.end();iter++){
            long long key=(*iter).first,val=(*iter).second;
            if (key>=(1LL<<30))
            ans+=val*(val-1)/2;
            else{
                ans+=val-1;
                long long x=1;
                while (key%2==0){
                    x=x*2;
                    key/=2;
                }
                if (val>1){
                    freq[(*iter).first+x]+=val-1;
                }
            }
        }
        cout<<ans<<endl;
    }
}