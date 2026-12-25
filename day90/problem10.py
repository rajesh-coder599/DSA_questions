# https://codeforces.com/contest/2304/problem/B



t=int(input())
for _ in range(t):
    s=input()
    if s[-1]=="L":
        print(-1)
        continue
    m=len(s)
    n=1
    for i in range(m-1,-1,-1):
        if s[i]=="S":
            n=n*2+1
        else:
            n+=1
    print(n)