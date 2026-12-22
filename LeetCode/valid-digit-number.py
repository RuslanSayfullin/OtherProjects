# Даны целое число n и цифра x.
# Число считается допустимым, если:
# Оно содержит хотя бы одно вхождение цифры x, и оно не начинается с цифры x.
# Верните true, если число n является допустимым, в противном случае верните false.

class Solution:
    def validDigit(self, n: int, x: int) -> bool:
        result: bool = False

        tmp: str = str(n)

        if tmp[0] != str(x):
            if str(x) in tmp:
                result = True

        return result


example = Solution()

n = 101
x = 0
result1 = example.validDigit(n, x)
# Explanation: The number contains digit 0 at index 1. It does not start with 0, so it satisfies both conditions. Thus, the answer is true​​​​​​​.
print( "result1", result1)
assert result1

n = 232
x = 2
result2 = example.validDigit(n, x)
# Explanation: The number starts with 2, which violates the condition. Thus, the answer is false.
print( "result2", result2)
assert not result2