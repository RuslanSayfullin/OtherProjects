# Дана строка s, состоящая из строчных латинских букв. 
# Удаление дубликатов заключается в выборе двух одинаковых соседних букв и их удалении.
# Мы продолжаем выполнять такие удаления в строке s до тех пор, пока это возможно.
# Верните итоговую строку после того, как все подобные удаления будут выполнены. 
# Можно доказать, что результат всегда будет единственным.

class Solution:
    def removeDuplicates(self, s: str) -> str:
        result: str = ""

        result = s

        iteration = True

        while iteration:
            if len(result) > 1:
                for i in range(1, len(result)):

                    if result[i-1] == result[i]:
                        iteration = True
                        result = result[:i-1] + result[i+1:]
                        break
                    else:
                        iteration = False
            else:
                iteration = False
                break

                
        return result

example = Solution()

s = "abbaca"
result1 = example.removeDuplicates(s)
# Explanation: For example, in "abbaca" we could remove "bb" since the letters are adjacent and equal,
# and this is the only possible move.  
# The result of this move is that the string is "aaca", of which only "aa" is possible, so the final string is "ca".
print( "result1", result1)
assert result1 == "ca"

s = "azxxzy"
result2 = example.removeDuplicates(s)
print( "result2", result2)
assert result2 == "ay"