# https://codeforces.com/problemset/problem/2084/B


def gcd(a,b):
    while b>0:
        a,b=b,a%b
    return a
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    a.sort()
    if a[0]==a[1]:
        print("yes")
        continue
    mn=a[0]
    g=0
    for i in range(1,n):
        num=a[i]
        if num%mn==0:
            temp=gcd(g,num)
            g=temp
    if mn==g:
        print("yes")
    else:
        print("no")