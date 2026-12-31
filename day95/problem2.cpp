// https://codeforces.com/problemset/problem/2296/E


#include<iostream>
#include<string>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        string s;
        cin>>s;
        int n=s.size(),v=0;
        for (int i=0;i<n;i++){
            char ch=s[i];
            if (ch=='A' || ch=='E' || ch=='I' || ch=='O' || ch=='U')
            v++;
        }
        if (v==0){
            cout<<s<<endl;
            continue;
        }
        if (!(s[0]=='A' || s[0]=='E' || s[0]=='I' || s[0]=='O' || s[0]=='U')){
            cout<<-1<<endl;
            continue;
        }
        string ans="";
        int i=0,j=n-1;
        while (!(s[j]=='A' || s[j]=='E' || s[j]=='I' || s[j]=='O' || s[j]=='U')){
            ans+=s[j];
            j--;
        }
        int f=1;
        while (v--){
            if (f==1){
                ans+=s[i];
                i++;
                while (i<=j && !(s[i]=='A' || s[i]=='E' || s[i]=='I' || s[i]=='O' || s[i]=='U')){
                    ans+=s[i];
                    i++;
                }
                f=0;
            }
            else{
                ans+=s[j];
                j--;
                while (i<=j && !(s[j]=='A' || s[j]=='E' || s[j]=='I' || s[j]=='O' || s[j]=='U')){
                    ans+=s[j];
                    j--;
                }
                f=1;
            }
        }
        i=0;
        j=n-1;
        while (i<j){
            char temp=ans[i];
            ans[i]=ans[j];
            ans[j]=temp;
            i++;
            j--;
        }
        cout<<ans<<endl;
    }
}