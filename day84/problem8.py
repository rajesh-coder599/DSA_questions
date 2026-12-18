# 1352. Product of the Last K Numbers



class ProductOfNumbers:

    def __init__(self):
        self.arr=[]
        self.suffix_prod=[]
        self.n=0
        self.last_zero=None

    def add(self,num):
        if self.n==0 or self.suffix_prod[self.n-1]==0:
            self.suffix_prod.append(num)
        else:
            self.suffix_prod.append(self.suffix_prod[self.n-1]*num)
        if num==0:
            self.last_zero=self.n+1
        self.arr.append(num)
        self.n+=1
        

    def getProduct(self, k):
        if self.n-self.last_zero<k:
            return 0
        if self.suffix_prod[self.n-k-1]==0:
            return self.suffix_prod[self.n-1]
        return self.suffix_prod[self.n-1]//self.suffix_prod[self.n-k-1]