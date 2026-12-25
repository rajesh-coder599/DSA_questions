# https://codeforces.com/problemset/problem/2278/C



t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    sm=sum(a)
    if n==sm:
        print(-1)
    else:
        if sm-a[0]-a[n-1]+2==n:
            print(a[0]+a[n-1]-1)
        else:
            print(sm-1)