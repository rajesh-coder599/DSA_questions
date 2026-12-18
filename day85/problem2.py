# 2076. Process Restricted Friend Requests



def friendRequests(n,restrictions,requests):
    friend=list(range(n))
    def find(x):
        if friend[x]==x:
            return x
        friend[x]=find(friend[x])
        return friend[x]
    def union(a,b):
        root_a=find(a)
        root_b=find(b)
        if root_a != root_b:
            friend[root_b]=root_a
    ans=[]
    for u,v in requests:
        a,b=find(u),find(v)
        if a==b:
            ans.append(True)
            continue
        check=True
        for x,y in restrictions:
            rx,ry=find(x),find(y)
            if (rx==a and ry==b) or (rx==b and ry==a):
                check=False
                break
        if check:
            union(a,b)
        ans.append(check)
    return ans