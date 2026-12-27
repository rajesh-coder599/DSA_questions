// https://codeforces.com/contest/2300/problem/C


#include<iostream>
#include<vector>
#include<algorithm>
#include<set>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n,q;
        cin>>n>>q;
        vector<long long> a(n);
        set<pair<long long,int>> s;
        for (int i=0;i<n;i++){
            cin>>a[i];
            s.insert({a[i],i});
        }
        for (int i=0;i<q;i++){
            int op;
            cin>>op;
            if (op==1){
                int p;
                long long v;
                cin>>p>>v;
                p--;
                s.erase({a[p],p});
                s.insert({v,p});
                a[p]=v;
            }
            else{
                long long x;
                cin>>x;
                int mn=s.begin()->second;
                int mx=s.rbegin()->second;
                if (x>a[mx] || x<a[mn])
                cout<<-1<<endl;
                else{
                    if (a[mn]==a[mx]){
                        cout<<max(1,mx)<<endl;
                    }
                    else{
                        int l=min(mx,mn),r=max(mx,mn);
                        if (a[l]<a[r]){
                            while (l<r){
                                int mid=(l+r)/2;
                                if (a[mid]>x)
                                r=mid;
                                else
                                l=mid+1;
                            }
                        }
                        else{
                            while (l<r){
                                int mid=(l+r)/2;
                                if (a[mid]<x)
                                r=mid;
                                else
                                l=mid+1;
                            }
                        }
                        cout<<max(1,r)<<endl;
                    }
                }
            }
        }
    }
}