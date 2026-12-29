// https://codeforces.com/contest/2301/problem/A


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
        for (int i=0;i<n;i++){
            cin>>a[i];
        }
        int ans=0;
        for (int i=n-1;i>=0;i--){
            for (int j=0;j<i;j++){
                int check=0;
                for (int k=0;k<i;k++){
                    if (a[i]==a[j]+a[k]){
                        check=1;
                        ans++;
                        break;
                    }
                }
                if (check==1)
                break;
            }
        }
        cout<<ans<<endl;
    }
}