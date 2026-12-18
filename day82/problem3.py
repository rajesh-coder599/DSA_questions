# 4106. Find Mismatched Segments Between Two Strings



def findMismatchedSegments(s1,s2):
    n=len(s1)
    ans=[]
    sub1=""
    sub2=""
    for i in range(n):
        if s1[i]!=s2[i]:
            sub1+=s1[i]
            sub2+=s2[i]
        elif sub1!="" and sub2!="":
            ans.append([sub1,sub2])
            sub1=sub2=""
    if sub1!="" and sub2!="":
        ans.append([sub1,sub2])
    return ans