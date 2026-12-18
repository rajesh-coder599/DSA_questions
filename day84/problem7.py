# 4122. Earliest Signal Activation Times




def earliestActivationTimes(n,edges,requiredSignals):
    import heapq
    adj=[[] for _ in range(n)]
    for u,v,d in edges:
        adj[u].append((v,d))
    ans=[-1]*(n)
    ans[0]=0
    count=[0]*n
    hq=[]
    for i in range(n):
        if i==0 or requiredSignals[i]==0:
            ans[i]=0
            for v,d in adj[i]:
                heapq.heappush(hq,(d,v))
    while hq:
        t,node=heapq.heappop(hq)
        if ans[node]!=-1:
            continue
        count[node]+=1
        if count[node]==requiredSignals[node]:
            ans[node]=t
            for v,d in adj[node]:
                heapq.heappush(hq,(t+d,v))
    return ans