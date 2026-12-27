// https://codeforces.com/contest/2300/problem/B


#include<iostream>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        long long n,m,l1,r1,l2,r2;
        cin>>n>>m>>l1>>r1>>l2>>r2;
        if (l1==l2){
            if (n<=m+l1)
            cout<<"Cat";
            else
            cout<<"Fish";
        }
        else if (l1>l2){
            cout<<"Cat";
        }
        else{
            if (n<=l1)
            cout<<"Cat";
            else
            cout<<"Fish";
        }
        cout<<endl;
    }
}