// https://codeforces.com/contest/2301/problem/C


#include<iostream>
#include<vector>
#include<algorithm>
#include<cmath>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,k;
        cin>>n>>k;
        vector<int> a(n);
        for (int i=0;i<n;i++)
        cin>>a[i];
        sort(a.begin(),a.end());
        vector<int> bits(21,0);
        int ans=3e5;
        for (int i=0;i<n;i++){
            int temp=a[i];
            for (int j=0;j<21 && temp>0;j++){
                bits[j]+=temp%2;
                temp/=2;
            }
            if (i+1>=k){
                int x=0,y=0;
                for (int p=0;p<21;p++){
                    if (bits[p]>0)
                    x+=pow(2,p);
                    if (bits[p]==k)
                    y+=pow(2,p);
                }
                ans=min(ans,x-y);
                int temp=a[i+1-k];
                for (int j=0;j<21 && temp>0;j++){
                    bits[j]-=temp%2;
                    temp/=2;
                }
            }
        }
        cout<<ans<<endl;
    }
}