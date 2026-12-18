# https://codeforces.com/problemset/problem/2244/C

def gcd(a,b):
    while b>0:
        a,b=b,a%b
    return a
t=int(input())
for _ in range(t):
    n,x,y=map(int,input().split())
    p=list(map(int,input().split()))
    if x==1 or y==1:
        print("yes")
        continue
    ispossible=1
    g=gcd(x,y)
    for i in range(n):
        dis=abs(i-p[i]+1)
        if dis%g!=0:
            ispossible=0
            break
    if ispossible==1:
        print("yes")
    else:
        print("no")