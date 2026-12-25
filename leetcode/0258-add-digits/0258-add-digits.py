class Solution:
    def addDigits(self, num: int) -> int:
        if num < 10:
            return num
        dsum = 0 
        while num > 0:
            dsum += num % 10
            num//= 10
        return self.addDigits(dsum)
        