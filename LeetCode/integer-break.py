# Дано целое число n. Разбейте его на сумму k положительных целых чисел (где k >= 2) так,
# чтобы произведение этих чисел было максимальным.
# Верните максимально возможное произведение.
class Solution:
    def integerBreak(self, n: int) -> int:
        # dp[i] — максимальное произведение при разбиении числа i
        # (i разрешено не разбивать, поэтому dp[i] >= i при i >= 2)
        dp: list[int] = [0] * (n + 1)
        dp[1] = 1

        for i in range(2, n + 1):
            for j in range(1, i):
                # либо берём пару (j, i-j) целиком,
                # либо продолжаем дробить i-j — берём максимум
                dp[i] = max(dp[i], j * (i - j), j * dp[i - j])
        return dp[n]

example = Solution()

n = 2
result1 = example.integerBreak(n)
# Explanation: 2 = 1 + 1, 1 × 1 = 1.
print( "result1", result1)
assert result1 == 1

n = 10
result2 = example.integerBreak(n)
# Explanation: 10 = 3 + 3 + 4, 3 × 3 × 4 = 36.
print( "result2", result2)
assert result2 == 36