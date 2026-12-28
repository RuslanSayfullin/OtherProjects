# Дано целое число n. Верните true, если оно является степенью числа четыре, в противном случае верните false.
# Целое число n является степенью числа четыре, если существует такое целое число x, что n == 4^x.

class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n <= 0:
            return False
        while n % 4 == 0:
            n //= 4
        return n == 1

example = Solution()

n = 16
result1 = example.isPowerOfFour(n)
print( "result1", result1)
assert result1

n = 5
result2 = example.isPowerOfFour(n)
print( "result2", result2)
assert not result2

n = 1
result3 = example.isPowerOfFour(n)
print( "result3", result3)
assert result3