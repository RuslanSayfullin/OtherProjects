# Дано положительное число n.
# Верните наименьшее число x, большее или равное n, такое, что в двоичной записи числа x присутствуют только установленные биты (единицы).

class Solution:
    def smallestNumber(self, n: int) -> int:
        resutl: int = 0

        start = n

        while True:
            int_to_bin = str(bin(start))[2:]

            if '0' in int_to_bin:
                start += 1
                continue
            else:
                resutl = start
                break

        return resutl


example = Solution()

n = 5
result1 = example.smallestNumber(n)
# Explanation: The binary representation of 7 is "111".
print( "result1", result1)
assert result1 == 7