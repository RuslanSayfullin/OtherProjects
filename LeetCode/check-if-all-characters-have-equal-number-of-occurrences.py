# Дана строка s. Верните true, если s является «хорошей» строкой, и false в противном случае.
# Строка s считается «хорошей», если все присутствующие в ней символы встречаются одинаковое количество раз (то есть имеют одинаковую частоту).
from collections import Counter

class Solution:
    def areOccurrencesEqual(self, s: str) -> bool:
        result: bool = True

        cnt_s = dict(Counter(s))

        template = cnt_s[s[0]]

        for _, value in cnt_s.items():
            if value != template:
                result = False

        return result


example = Solution()

s = "abacbc"
result1 = example.areOccurrencesEqual(s)
# Explanation: The characters that appear in s are 'a', 'b', and 'c'. All characters occur 2 times in s.
print( "result1", result1)
assert result1


s = "aaabb"
result2 = example.areOccurrencesEqual(s)
# Explanation: The characters that appear in s are 'a' and 'b'. 'a' occurs 3 times while 'b' occurs 2 times, which is not the same number of times.
print( "result2", result2)
assert not result2