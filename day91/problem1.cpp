// https://codeforces.com/contest/2304/problem/E



#include<iostream>
#include<vector>
using namespace std;
long long int solve(int i,int n,vector<long long int> &a,long long int prev,vector<vector<long long int>> &dp,int s){
    if (i>=n)
    return 0;
    if (dp[i][s]!=-1)
    return dp[i][s];
    long long int swap;
    if (i<n-1){
        if (prev==-1)
        swap=abs(a[i]-a[i+1])+solve(i+2,n,a,a[i],dp,1);
        else
        swap=abs(a[i]-a[i+1])+abs(prev-a[i+1])+solve(i+2,n,a,a[i],dp,1);
    }
    else
    swap=abs(prev-a[i]);
    long long int not_swap;
    if (prev==-1)
    not_swap=solve(i+1,n,a,a[i],dp,0);
    else
    not_swap=abs(prev-a[i])+solve(i+1,n,a,a[i],dp,0);
    long long int ans=swap;
    if (ans>not_swap)
    ans=not_swap;
    dp[i][s]=ans;
    return dp[i][s];
}
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<long long int> a(n);
        for (int i=0;i<n;i++){
            cin>>a[i];
        }
        vector<vector<long long int>> dp(n,vector<long long int>(2,-1));
        long long int ans=solve(0,n,a,-1,dp,0);
        cout<<ans<<endl;
    }
}