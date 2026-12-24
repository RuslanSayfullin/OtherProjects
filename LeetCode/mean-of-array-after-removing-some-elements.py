# Дан целочисленный массив `arr`. 
# Необходимо найти среднее арифметическое оставшихся элементов после удаления 5% наименьших и 5% наибольших элементов массива.
# Ответы, отличающиеся от верного не более чем на $10^{-5}$, будут считаться правильными.
from statistics import fmean

class Solution:
    def trimMean(self, arr: list[int]) -> float:
        k = len(arr) * 5 // 100        # сколько элементов срезать с каждой стороны
        trimmed = sorted(arr)[k:len(arr) - k]
        return fmean(trimmed)



example = Solution()

arr = [1,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,2,3]
result1 = example.trimMean(arr)
# Explanation: After erasing the minimum and the maximum values of this array, all elements are equal to 2, so the mean is 2.
print( "result1", result1)
assert result1 == 2.00000


arr = [6,2,7,5,1,2,0,3,10,2,5,0,5,5,0,8,7,6,8,0]
result2 = example.trimMean(arr)
print( "result2", result2)
assert result2 == 4.00000