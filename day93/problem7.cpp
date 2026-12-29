// https://codeforces.com/contest/2301/problem/B


#include<iostream>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,m,x,y;
        cin>>n>>m;
        cin>>x>>y;
        if (x==1 || x==n || y==1 || y==m || (n*m)%2==0)
        cout<<"Alice"<<endl;
        else
        cout<<"Bob"<<endl;
    }
}