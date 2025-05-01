class math:
    def __init__(self , num):
        self.num = num
    def addtonum(self, n):
        self.num = self.num + n #self.num+=n
    def add(self,*num):
        sum = 0
        for i in num:
            sum = sum + i
        return sum
a = math(8)
print(a.num)
a.addtonum(9)
print(a.num)
print(a.add(5,65,6,5,6)) 