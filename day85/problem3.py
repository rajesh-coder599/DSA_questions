# 1992. Find All Groups of Farmland


def findFarmland(land):
    from collections import deque
    n=len(land)
    m=len(land[0])
    visited=set()
    def find_corner(r1,c1):
        q=deque()
        q.append((r1,c1))
        r2,c2=r1,c1
        while q:
            l=len(q)
            for _ in range(l):
                r,c=q.popleft()
                for x,y in [(1,0),(0,1)]:
                    nr,nc=r+x,c+y
                    if 0<=nr<n and 0<=nc<m and land[nr][nc]==1 and (nr,nc) not in visited:
                            q.append((nr,nc))
                            visited.add((nr,nc))
                            if nr+nc>r2+c2:
                                r2,c2=nr,nc
        return r2,c2
    ans=[]
    for i in range(n):
        for j in range(m):
            if land[i][j]==1 and (i,j) not in visited:
                visited.add((i,j))
                i2,j2=find_corner(i,j)
                ans.append([i,j,i2,j2])
    return ans