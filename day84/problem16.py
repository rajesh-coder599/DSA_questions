# https://codeforces.com/contest/2292/problem/C



t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    if n%2==1:
        print("no")
        continue
    x=int(s[0])
    check=True
    for i in range(1,n):
        if s[i]!=str((x+1)%2):
            check=False
            break
        x=(x+1)%2
    if check:
        print("no")
    else:
        print("yes")