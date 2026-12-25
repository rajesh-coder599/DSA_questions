// https://codeforces.com/contest/2305/problem/B


#include<iostream>
#include<vector>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,m;
        cin>>n>>m;
        vector<string> s(n);
        for (int i=0;i<n;i++){
            cin>>s[i];
        }
        int ispossible=1;
        string prev;
        vector<int> a(n,-1);
        for (int x=0;x<n;x++){
            string curr;
            int mx_k=-1,idx;
            for (int i=0;i<n;i++){
                if (a[i]==1)
                continue;
                int k=0;
                for (int j=0;j<m;j++){
                    if (s[i][j]=='#')
                    k+=1;
                }
                if (mx_k<k){
                    mx_k=k;
                    curr=s[i];
                    idx=i;
                }
            }
            if (x==0){
                a[idx]=1;
                prev=curr;
            }
            else{
                for (int y=0;y<m;y++){
                    if (curr[y]=='#' && prev[y]=='.'){
                        ispossible=0;
                        break;
                    }
                }
                if (ispossible==0)
                break;
                else{
                    prev=curr;
                    a[idx]=1;
                }
            }
        }
        if (ispossible==1)
        cout<<"yes"<<endl;
        else
        cout<<"no"<<endl;
    }
}