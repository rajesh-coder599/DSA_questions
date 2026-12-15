# https://codeforces.com/contest/2292/problem/B



t=int(input())
for _ in range(t):
    n,k,p=map(int,input().split())
    grap=list(map(int,input().split()))
    grap.sort()
    curr_joy=0
    curr_count=0
    ans=0
    for i in grap:
        curr_count+=1
        curr_joy+=i
        if curr_count==k:
            if curr_joy<=p:
                ans+=p
            else:
                ans+=curr_joy
            curr_joy=0
            curr_count=0
    ans+=curr_joy
    print(ans)