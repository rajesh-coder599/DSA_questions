# https://codeforces.com/contest/2304/problem/C


t=int(input())
for _ in range(t):
    n,s=map(int,input().split())
    l=(n*(n+1))//2
    if s<l:
        print(-1)
    elif s==l:
        a=list(range(1,n+1))
        print(*a)
    else:
        x=s//n
        a=[-1]*n
        y=-(n//2)
        sm=0
        for i in range(n):
            a[i]=x+y
            sm+=x+y
            y+=1
        if sm<s:
            for i in range(s-sm):
                a[n-1-i]+=1
        else:
            for i in range(sm-s):
                a[i]+=1
        print(*a)