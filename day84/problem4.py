# 2124. Check if All A's Appears Before All B's



def checkString(s):
    b=False
    for i in s:
        if i=="b":
            b=True
        else:
            if b:
                return False
    return True