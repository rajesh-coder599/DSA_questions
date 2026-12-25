# https://codeforces.com/problemset/problem/2280/B



import sys
def ask(l,r):
    print(f"? {l} {r}")
    sys.stdout.flush()
    a=int(input())
    return a
t=int(input())
for _ in range(t):
    n=int(input())
    x=ask(1,n)
    if x==0:
        print("! NO")
        continue
    y=ask(1,x)
    if x==y:
        print("! NO")
    else:
        print("! YES")
    