# https://codeforces.com/contest/2297/problem/A


t=int(input())
for _ in range(t):
    n,x=map(int,input().split())
    a=list(map(int,input().split()))
    result=[]
    curr_mx=0
    p=x
    q=0
    curr_mx=0
    for i in range(n):
        curr_mx=max(curr_mx,a[i])
        q+=curr_mx
        p+=max(curr_mx,x)
        result.append(max(p,q+max(curr_mx,x)))
    print(*result)