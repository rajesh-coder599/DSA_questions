# https://codeforces.com/problemset/problem/1954/C


t=int(input())
for _ in range(t):
    x=int(input())
    y=int(input())
    a=b=0
    while x>0:
        a=a*10+x%10
        b=b*10+y%10
        x//=10
        y//=10
    c=1
    while a>0:
        n1=a%10
        n2=b%10
        if n1==n2:
            x=x*10+n1
            y=y*10+n2
        else:
            if c==1:
                x=x*10+max(n1,n2)
                y=y*10+min(n1,n2)
                c=0
            else:
                y=y*10+max(n1,n2)
                x=x*10+min(n1,n2)
        a//=10
        b//=10
    print(x)
    print(y)