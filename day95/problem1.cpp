// https://codeforces.com/problemset/problem/2295/E


#include<iostream>
#include<vector>
#include<algorithm>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<pair<int,int>> a;
        for (int i=0;i<n;i++){
            int x,y;
            cin>>x>>y;
            a.push_back({x,y});
        }
        sort(a.begin(),a.end());
        vector<int> d;
        for (int i=0;i<n;i++){
            int l=0,r=d.size()-1,tg=a[i].second,ub=d.size();
            while (l<=r){
                int mid=(l+r)/2;
                if (d[mid]<=tg){
                    l=mid+1;
                }
                else{
                    ub=mid;
                    r=mid-1;
                }
            }
            if (ub==d.size()){
                d.push_back(a[i].second);
            }
            else{
                d[ub]=a[i].second;
            }
        }
        cout<<d.size()<<endl;
    }
}