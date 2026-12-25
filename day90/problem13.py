# 2262. Total Appeal of A String



def appealSum(s):
    n=len(s)
    last_apearance=[-1]*26
    appeal=0
    for i in range(n):
        ch=s[i]
        last_apearance[ord(ch)-97]=i
        temp=last_apearance.copy()
        temp.sort(reverse=True)
        unique=1
        prev_idx=temp[0]
        for j in range(1,26):
            appeal+=unique*(prev_idx-temp[j])
            unique+=1
            prev_idx=temp[j]
            if prev_idx==-1:
                break
        if prev_idx!=-1:
            appeal+=unique*(prev_idx+1)
    return appeal