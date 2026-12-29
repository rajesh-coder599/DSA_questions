// https://codeforces.com/problemset/problem/2294/C

#include<iostream>
#include<vector>
#include<map>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<int>a(n),prefix(n,0);
        for (int i=0;i<n;i++){
            cin>>a[i];
            if (i==0)
            prefix[0]=a[0];
            else
            prefix[i]=prefix[i-1]+a[i];
        }
        map<long long,long long>cnt;
        long long ans=0,sm=prefix[n-1];
        for (int j=1;j<n-1;j++){
            cnt[prefix[j-1]]++;
            long long s=sm-prefix[j];
            if (s+1==0){
                if (sm+1==0)
                ans+=j;
            }
            else if ((sm+1)%(s+1)==0){
                auto it=cnt.find((sm+1)/(s+1)-1);
                if (it != cnt.end())
                ans+=(*it).second;
            }
        }
        cout<<ans<<endl;
    }
}