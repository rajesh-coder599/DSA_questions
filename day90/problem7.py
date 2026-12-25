# https://codeforces.com/problemset/problem/2284/C1


m=200000
isprime=[1]*(m+1)
isprime[0],isprime[1]=0,0
for i in range(2,int(m**0.5)+1):
    if isprime[i]:
        for j in range(i*i,m+1,i):
            isprime[j]=0
nxt_prime=[-1]*(100000+1)
x=2
for i in range(2,100000+1):
    while  x<i or isprime[x]==0:
        x+=1
    nxt_prime[i]=x
t=int(input())
for _ in range(t):
    n=int(input())
    a=list(map(int,input().split()))
    result=[]
    for v in a:
        result.append(nxt_prime[v])
    print(*result)