# https://codeforces.com/problemset/problem/2275/C


t=int(input())
for _ in range(t):
    from collections import defaultdict
    n=int(input())
    a=list(map(int,input().split()))
    e=defaultdict(int)
    o=defaultdict(int)
    ans=0
    eligible_e=defaultdict(int)
    eligible_o=defaultdict(int)
    for i in range(n-4):
        temp=a[i]+a[i+2]-a[i+4]
        if i>=6:
            temp2=a[i-6]+a[i-4]-a[i-2]
            if i%2==0:
                eligible_e[temp2]+=1
            else:
                eligible_o[temp2]+=1
        if i%2==0:
            e[temp]+=1
            if temp in eligible_e:
                ans+=eligible_e[temp]
        else:
            o[temp]+=1
            if temp in eligible_o:
                ans+=eligible_o[temp]
    for k,v in e.items():
        if k in o:
            ans+=o[k]*v
    print(ans)