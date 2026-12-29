class Solution:
    def climbStairs(self, n: int) -> int:
        # dp = (n+1) * [0]
        a , b = 1,1
        for i in range(2 , n+1):
            c = a+b
            a = b
            b=c

        return b
        

        
        
        