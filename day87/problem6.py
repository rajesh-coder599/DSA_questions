# https://codeforces.com/problemset/problem/1933/D


t=int(input())
for _ in range(t):
    n=int(input())
    a=sorted(map(int,input().split()))
    if a[0]!=a[1]:
        print("yes")
        continue
    x=a[0]
    ispossible=0
    for v in a:
        if v%x!=0:
            ispossible=1
            break
    if ispossible==1:
        print("yes")
    else:
        print("no")