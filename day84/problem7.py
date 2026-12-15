



# def earliestActivationTimes(n,edges,requiredSignals):
#     import heapq
#     adj=[[] for _ in range(n)]
#     for u,v,d in edges:
#         adj[u].append((v,d))
#     ans=[-1]*(n)
#     ans[0]=0
#     prev_arival_time={}
#     visited=[False]*(n)
#     visited[0]=True
#     arrived_signal=[(0,-1)]*n
#     hq=[]
#     heapq.heappush(hq,(0,0))
#     while hq:
#         t,node=heapq.heappop(hq)
#         for child,ti in adj[node]:
#             nt=t+ti
#             arrived_signal[child]+=1

#             if arrived_signal[child]>=requiredSignals[child] and not visited[child]:
#                 ans[child]=nt
#                 heapq.heappush(hq,(nt,child))
#                 visited[child]=True
#     return ans
print([(1,2)]*5)