# https://codeforces.com/problemset/problem/2272/B


t=int(input())
for _ in range(t):
    n=int(input())
    r1=input()
    r2=input()
    cnt1=0
    cnt2=0
    for i in range(n):
        if r1[i]=="f":
            cnt1+=1
        if r2[i]=="f":
            cnt2+=1
    print(abs(cnt1-cnt2)%2)