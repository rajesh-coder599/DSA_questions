# 4148. Total Character Score



def calculateScore(word,chars,limits):
    from collections import defaultdict
    n=len(chars)
    freq=defaultdict(int)
    for w in word:
        freq[w]+=1
    ans=0
    for i in range(n):
        ans+=min(freq[chars[i]],limits[i])
    return ans