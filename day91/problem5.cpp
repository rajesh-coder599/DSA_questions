// https://codeforces.com/contest/2305/problem/A


#include<iostream>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int a,d,l,r,k;
        cin>>a>>d>>l>>r>>k;
        if (a>=l && a<=r)
        a=r+1;
        if (a>r || a+d*(k-1)<l)
        cout<<a+d*(k-1)<<endl;
        else{
        int x=(l-a+d-1)/d;
        int extra=0;
        if (a+d*x>=l && a+d*x<=r)
        extra=r+1-(a+d*x);
        cout<<a+d*(k-1)+extra<<endl;}
    }
}