// https://codeforces.com/contest/2300/problem/A


#include<iostream>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        string s;
        cin>>s;
        int ans=0,freq=0;
        for (int i=0;i<n;i++){
            if (s[i]=='R'){
                freq+=1;
            }
            else{
                ans+=1+freq/2;
                freq=0;
            }
        }
        ans+=freq/2;
        cout<<ans<<endl;
    }
}