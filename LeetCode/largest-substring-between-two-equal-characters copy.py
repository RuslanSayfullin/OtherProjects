# Дана строка s. Необходимо найти длину самой длинной подстроки, расположенной между двумя одинаковыми символами (сами эти символы в расчет не берутся).
# Если такой подстроки не существует, следует вернуть -1.
# Подстрока — это непрерывная последовательность символов внутри строки.

class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        result: int = -1

        for k in range(len(s)-1):

            tmp = s[k+1:]
            if s[k] in tmp:
                rst = (tmp.index(s[k]) + k) - k


                if rst > result:
                    result = rst

        return result

example = Solution()

s = "aa"
result1 = example.maxLengthBetweenEqualCharacters(s)
# Explanation: The optimal substring here is an empty substring between the two 'a's.
print( "result1", result1)
assert result1 == 0

s = "abca"
result2 = example.maxLengthBetweenEqualCharacters(s)
# Explanation: The optimal substring here is "bc".
print( "result2", result2)
assert result2 == 2

s = "scayofdzca"
result3 = example.maxLengthBetweenEqualCharacters(s)
print( "result3", result3)
assert result3 == 6

s = "ojdncpvyneq"
result4 = example.maxLengthBetweenEqualCharacters(s)
print( "result4", result4)
assert result4 == 4