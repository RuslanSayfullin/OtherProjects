# Дано целое число n.
# Верните общее количество запятых, используемых при записи всех целых чисел от 1 до n (включительно) в стандартном формате.
# В стандартном формате:
# Запятая ставится после каждых трех цифр, считая справа. 
# В числах, состоящих менее чем из 4 цифр, запятые не используются.

class Solution:
    def countCommas(self, n: int) -> int:
        result: int = 0
        d = 1        
        low = 1      

        while low <= n:
            high = min(n, low * 10 - 1)
            result += (high - low + 1) * ((d - 1) // 3)
            d += 1
            low *= 10

        return result


example = Solution()

n = 1002
result1 = example.countCommas(n)
# Explanation: The numbers "1,000", "1,001", and "1,002" each contain one comma, giving a total of 3.
print( "result1", result1)
assert result1 == 3