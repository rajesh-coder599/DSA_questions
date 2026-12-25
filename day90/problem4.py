# https://codeforces.com/problemset/problem/2280/A



t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    a=list(map(int,input().split()))
    b=list(map(int,input().split()))
    oa=0
    ea=0
    ob=0
    eb=0
    for i in range(n):
        if a[i]%2==0:
            ea+=1
        else:
            oa+=1
        if b[i]%2==0:
            eb+=1
        else:
            ob+=1
    if k%2==0:
        if oa>=ob:
            print("yes")
        else:
            print("no")
    else:
        if ea>=eb:
            print("yes")
        else:
            print("no")