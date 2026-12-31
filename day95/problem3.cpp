// https://codeforces.com/problemset/problem/2295/D

#include<iostream>
#include<string>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        string s;
        cin>>s;
        if (n==0){
            cout<<0<<endl;
            continue;
        }
        long long ans=0;
        int x=0,y=0;
        if (s[0]=='L' || s[0]=='R')
        x=1;
        else
        y=1;
        for (int i=1;i<n;i++){
            char ch=s[i];
            if (ch=='R' || ch=='L'){
                if (s[i-1]=='U' || s[i-1]=='D' || s[i-1]==ch)
                x++;
                else
                ans+=x++;
                y=0;
            }
            else{
                if (s[i-1]=='R' || s[i-1]=='L' || s[i-1]==ch)
                y++;
                else
                ans+=y++;
                x=0;
            }
        }
        cout<<ans<<endl;
    }
}