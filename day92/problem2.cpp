// https://codeforces.com/contest/2305/problem/E



#include<iostream>
#include<map>
#include<tuple>
using namespace std;
int main(){
    int t;
    cin>>t;
    while (t--){
        int n;
        cin>>n;
        long long a=2,b=3,ans=0;
        map<tuple<long long, long long,int>,int> freq;
        int sw=0;
        freq[{a,b,sw}]=1;
        while (n--){
            char comand;
            cin>>comand;
            if (comand=='S'){
                a+=b;
                b=a-b;
                a=a-b;
                sw^=1;
            }
            else{
                long long x;
                cin>>x;
                a+=x;
                b-=x;
            }
            ans+=freq[{a,b,sw}]++;
        }
        cout<<ans<<endl;
    }
}