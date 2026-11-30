# Дано целое число n.
# Определим его «зеркальное расстояние» как abs(n - reverse(n)), где reverse(n) — целое число, полученное путем записи цифр числа n в обратном порядке.
# Верните целое число, представляющее зеркальное расстояние для n.
# abs(x) обозначает абсолютное значение (модуль) числа x.

class Solution:
    def mirrorDistance(self, n: int) -> int:
        result: int = 0

        n_str = str(n)
        n_to_int = int(n_str[::-1])

        result = abs(n - n_to_int)

        return result


example = Solution()

n = 25
result1 = example.mirrorDistance(n)
# Explanation: reverse(25) = 52. Thus, the answer is abs(25 - 52) = 27.
print( "result1", result1)
assert result1 == 27