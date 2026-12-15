# https://codeforces.com/problemset/problem/2284/B


t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    a.sort()
    if n==k:
        print("yes")
        print(*a)
        continue
    if a[n-1]==a[n-k-1]:
        print("no")
        continue
    result=a[n-k:]
    for i in range(n-k-1,-1,-1):
        result.append(a[i])
    print("yes")
    print(*result)