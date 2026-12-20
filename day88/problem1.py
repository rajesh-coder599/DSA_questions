# 1961. Check If String Is a Prefix of Array



def isPrefixString(s,words):
    temp=""
    for w in words:
        temp+=w
        if temp==s:
            return True
    return False