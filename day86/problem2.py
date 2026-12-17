# https://codeforces.com/contest/2297/problem/C



t=int(input())
for _ in range(t):
    n=int(input())
    n-=1
    x=n%4
    if n==0:
        print(1)
    elif x==0:
        print(2)
    elif x==1:
        print(2)
    elif x==2:
        print(0)
    else:
        print(1)