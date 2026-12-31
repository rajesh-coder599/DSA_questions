// https://codeforces.com/problemset/problem/2293/C

#include<iostream>
#include<vector>
#include<map>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        vector<int> a(n);
        for (int i=0;i<n;i++){
            cin>>a[i];
        }
        int ans=0,j=0;
        map<int,int> freq;
        for(int i=0;i<n;i++){
            if (freq.find(a[i])!=freq.end() && freq[a[i]]>0){
                while (a[j]!=a[i]){
                    freq[a[j]]--;
                    j++;
                }
                ans+=freq[a[j]];
                if (freq[a[j]]==2){
                    freq[a[j]]--;
                    j++;
                    while (a[j]!=a[i]){
                        freq[a[j]]--;
                        j++;
                    }
                }
            }
            freq[a[i]]++;
        }
        cout<<ans<<endl; 
    }
}