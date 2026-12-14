# Дан массив целых чисел `nums`. Также дано целое число `original` — первое число, которое нужно найти в массиве `nums`.
# Далее выполняются следующие действия:
# Если число `original` найдено в массиве `nums`, умножьте его на два (то есть присвойте `original = 2 * original`). 
# В противном случае остановите процесс. 
# Повторяйте этот процесс с новым значением `original` до тех пор, пока число удается найти в массиве.
# Верните итоговое значение `original`.

class Solution:
    def findFinalValue(self, nums: list[int], original: int) -> int:

        flag = True

        while flag:
            if original in nums:
                original *= 2
            else:
                flag = False

        return original

example = Solution()

nums = [5,3,6,1,12]
original = 3
result1 = example.findFinalValue(nums, original)
# Explanation: - 3 is found in nums. 3 is multiplied by 2 to obtain 6.
# - 6 is found in nums. 6 is multiplied by 2 to obtain 12.
# - 12 is found in nums. 12 is multiplied by 2 to obtain 24.
# - 24 is not found in nums. Thus, 24 is returned.
print( "result1", result1)
assert result1 == 24