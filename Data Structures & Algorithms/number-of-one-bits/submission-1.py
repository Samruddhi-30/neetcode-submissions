class Solution:
    def hammingWeight(self, n: int) -> int:
        binary = str(format(n , 'b'))
        print(binary.count('1'))
        return binary.count('1')
        