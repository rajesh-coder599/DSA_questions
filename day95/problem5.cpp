// https://codeforces.com/problemset/problem/2290/E

#include<iostream>
#include<vector>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,k;
        cin>>n>>k;
        vector<int> a(n);
        for (int i=0;i<n;i++){
            cin>>a[i];
        }
        int x=0;
        for (int i=n-1;i>=0;i--){
            if (i%(k+1)==0)
            x+=a[i];
        }
        if (x%2==0)
        cout<<"Bob"<<endl;
        else
        cout<<"Alice"<<endl;
    }
}