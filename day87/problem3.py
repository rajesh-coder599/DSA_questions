# https://codeforces.com/problemset/problem/2037/C


t=int(input())
for _ in range(t):
    n=int(input())
    if n<=4:
        print(-1)
        continue
    result=[]
    for i in range(1,n+1,2):
        if i==5:
            continue
        result.append(i)
    result.append(5)
    result.append(4)
    for i in range(2,n+1,2):
        if i==4:
            continue
        result.append(i)
    print(*result)