# https://codeforces.com/problemset/problem/2276/B



t=int(input())
for _ in range(t):
    s=input()
    n=len(s)
    single=0
    large=0
    c=1
    for i in range(1,n):
        if s[i]==s[i-1]:
            c+=1
        else:
            if c>=3:
                large=1
            elif c==1 and i!=1:
                single=1
            c=1
    if c>=3:
        large=1
    print(1+single+large)