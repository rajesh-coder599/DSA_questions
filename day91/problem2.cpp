// https://codeforces.com/contest/2304/problem/F1


#include<iostream>
#include<vector>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<long long> a(n);
        for (int i=0;i<n;i++){
            int x,h;
            cin>>x>>h;
            a[i]=x+h;
        }
        long long mn=a[n-1];
        for (int i=n-2;i>=0;i--){
            if (mn<=a[i]+1)
            mn=min(mn,a[i]);
        }
        if (mn<=a[0]+1){
            int ans=a[n-1]-a[0];
            if (ans<0)
            ans=0;
            cout<<ans<<endl;
        }
        else
        cout<<-1<<endl;

    }
}