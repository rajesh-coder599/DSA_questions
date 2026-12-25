# https://codeforces.com/problemset/problem/2283/C



t=int(input())
for _ in range(t):
    n=int(input())
    xor=[n,1,n+1,0][n%4]
    x=0
    c=n
    while c>0:
        x+=1
        c//=2
    result=[0]*n
    for i in range(x,0,-1):
        if (xor>>i)%2==0:
            t=(1<<(i))^(1<<(i-1))
            xor=xor^t
            result[(1<<(i-1))-1]=1
    print(*result)