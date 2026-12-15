# https://codeforces.com/contest/2290/problem/C



t=int(input())
for _ in range(t):
    n=int(input())
    h=list(map(int,input().split()))
    if n<=2:
        print(n)
        print(*h)
        continue
    h.sort()
    ans=2
    arr=[-1]*n
    arr[0]=h[0]
    arr[n-1]=h[1]
    l=1
    r=n-2
    store=[]
    for i in range(2,n):
        hei=h[i]
        if arr[l-1]<hei:
            arr[l]=hei
            ans+=1
            l+=1
        elif arr[r+1]<hei:
            arr[r]=hei
            ans+=1
            r-=1
        else:
            store.append(hei)
    if l<=r:
        for i in store:
            arr[l]=i
            l+=1
    print(ans)
    print(*arr)