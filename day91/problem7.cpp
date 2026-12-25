// https://codeforces.com/contest/2305/problem/C


#include<iostream>
#include<vector>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<int> a(n);
        int check=1;
        for (int i=0;i<n;i++){
            cin>>a[i];
            if (i>0 && abs(a[i]-a[i-1])>=2)
            check=0;
        }
        if (check==0){
            cout<<-1<<endl;
            continue;
        }
        if (n==1){
            cout<<1<<endl;
            continue;
        }
        int ans=0;
        if (a[0]<=a[1])
        ans+=1;
        if (a[n-1]<=a[n-2])
        ans+=1;
        for (int i=1;i<n-1;i++){
            if (a[i]<=a[i-1] && a[i]<=a[i+1])
            ans+=1;
        }
        cout<<ans<<endl;
    }
}