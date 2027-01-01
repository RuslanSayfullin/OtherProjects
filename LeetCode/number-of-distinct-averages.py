# Дан целочисленный массив `nums` (индексация начинается с 0) четной длины.
# Пока массив `nums` не пуст, необходимо выполнять следующие действия:
# Найти минимальный элемент в `nums` и удалить его. 
# Найти максимальный элемент в `nums` и удалить его. 
# Вычислить среднее арифметическое двух удаленных чисел.
# Среднее арифметическое двух чисел `a` и `b` рассчитывается как `(a + b) / 2`.
# Например, среднее арифметическое чисел 2 и 3 равно `(2 + 3) / 2 = 2.5`.
# Верните количество различных средних значений, полученных в результате описанного процесса.
# Обратите внимание: если имеется несколько одинаковых минимальных или максимальных чисел, можно удалить любое из них.

class Solution:
    def distinctAverages(self, nums: list[int]) -> int:
        result: int = 0

        result_lst: list[float] = []

        while nums:

            minimum = min(nums)
            maximum = max(nums)
            nums.pop(nums.index(minimum))
            nums.pop(nums.index(maximum))

            average = (minimum + maximum) / 2
            result_lst.append(average)

        result = len(set(result_lst))

        return result

example = Solution()
    
nums = [4,1,4,0,3,5]
result1 = example.distinctAverages(nums)
# Explanation: 1. Remove 0 and 5, and the average is (0 + 5) / 2 = 2.5. Now, nums = [4,1,4,3].
# 2. Remove 1 and 4. The average is (1 + 4) / 2 = 2.5, and nums = [4,3].
# 3. Remove 3 and 4, and the average is (3 + 4) / 2 = 3.5.
# Since there are 2 distinct numbers among 2.5, 2.5, and 3.5, we return 2.
assert result1 == 2
print( "result1", result1)