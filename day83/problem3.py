# https://codeforces.com/contest/2290/problem/B


t=int(input())
for _ in range(t):
    n=int(input())
    s=input()
    colour=1
    switch=0
    for i in s:
        if i=="R":
            if colour==1:
                colour=0
            else:
                switch+=1
        else:
            if colour==1:
                switch+=1
            else:
                colour=1
    print(switch)