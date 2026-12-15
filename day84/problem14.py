# https://codeforces.com/contest/2292/problem/0


t=int(input())
for _ in range(t):
    l,a,b=map(int,input().split())
    na=a
    nb=b
    s={0}
    bb={0}
    while a%l not in s:
        s.add(a%l)
        a+=na
    while b%l not in bb:
        bb.add(b%l)
        b+=nb
    print(len(s&bb))