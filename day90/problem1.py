# 3545. Minimum Deletions for At Most K Distinct Characters



def minDeletion(s,k):
    freq=[0]*26
    for ch in s:
        freq[ord(ch)-97]+=1
    freq.sort()
    ans=sum(freq[:26-k])
    return ans