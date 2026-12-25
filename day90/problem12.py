# https://codeforces.com/contest/2304/problem/D


t=int(input())
for _ in range(t):
    n,k=map(int,input().split())
    s=input()
    l=-1
    for i in range(n-1,-1,-1):
        if s[i]=="l":
            l=i
            break
    best=0
    o=0
    for i in range(n-1):
        c=(s[i]!="w")+(i>=l)
        if c<=k:
            temp=min(i,o+k-c)
            if temp>=1:
                best=max(best,temp+2)
        if s[i]=="o":
            o+=1
    print(best)