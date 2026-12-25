# 97. Interleaving String



def isInterleave(s1,s2,s3):
    n_s1=len(s1)
    n_s2=len(s2)
    n_s3=len(s3)
    if n_s1+n_s2!=n_s3:
        return False
    memo=[[[[-1 for _ in range(n_s3+1)] for _ in range(n_s2+1)] for _ in range(n_s1+1)] for _ in range(2)]
    def solve(i,j,k,t):
        if i>=n_s1 and j>=n_s2 and k>=n_s3:
            return True
        if i>=n_s1 and t==0:
            return False
        if j>=n_s2 and t==1:
            return False
        if memo[t][i][j][k]!=-1:
            return memo[t][i][j][k]
        sub_s3=""
        ans=False
        for x in range(k,n_s3):
            sub_s3+=s3[x]
            if t==1:
                sub_s2=""
                for y in range(j,n_s2):
                    sub_s2+=s2[y]
                    if sub_s3==sub_s2:
                        ans=ans or solve(i,y+1,x+1,0)
            else:
                sub_s1=""
                for z in range(i,n_s1):
                    sub_s1+=s1[z]
                    if sub_s1==sub_s3:
                        ans=ans or solve(z+1,j,x+1,1)
        memo[t][i][j][k]=ans
        return memo[t][i][j][k]
    return solve(0,0,0,0) or solve(0,0,0,1)

a="aabcc"
b="dbbca"
c="aadbbcbcac"
print(isInterleave(a,b,c))