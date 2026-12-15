# https://codeforces.com/contest/2285/problem/B


t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    s=input()
    one=0
    zero=0
    for i in s:
        if i=="1":
            one+=1
        else:
            zero+=1
    if k>=min(one,zero):
        print(1+(n*(n+1))//2)
        continue
    a=min(one,zero)-k
    b=max(one,zero)+k
    print((a*(a+1))//2+(b*(b+1))//2+1)