# https://codeforces.com/contest/2304/problem/A


t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    ans=0
    for i in range(n):
        if i==0 or i==n-1:
            ans=max(ans,a[i]-1)
        else:
            ans=max(ans,a[i]-2)
    print(ans)