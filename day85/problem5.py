# https://codeforces.com/problemset/problem/2278/D


t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    min_cost=0
    min_op=0
    for i in range(1,n):
        dif=a[i]-a[i-1]
        k=min(n-i,i)
        min_cost+=k*dif
        if dif>0:
            min_op+=dif
    print(min_cost,min_op)