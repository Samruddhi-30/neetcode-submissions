class Solution:
    def countBits(self, n: int) -> List[int]:
        ans =[]
        for i in range(n+1):
            num = format(i , 'b')
            ans.append(num.count('1'))

        return ans
        