// https://codeforces.com/problemset/problem/2293/C

#include<iostream>
#include<set>
#include<vector>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<int> a(n);
        set<int> s;
        int j=0,ans=0,prev=-1;
        for (int i=0;i<n;i++){
            cin>>a[i];
            auto it=s.find(a[i]);
            if (it!=s.end()){
                if (a[j]==prev && a[i]!=prev)
                j++;
                while (a[j]!=a[i]){
                    s.erase(a[j]);
                    j++;
                }
                if (prev==a[j]){
                    ans+=2;
                    j++;
                }
                else{
                    ans++;
                    prev=a[j];
                }
            }
            s.insert(a[i]);
        }
        cout<<ans<<endl;
    }
}