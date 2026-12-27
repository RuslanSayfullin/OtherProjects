# В городе Диджитвиль (Digitville) был список чисел под названием `nums`, содержащий целые числа от 0 до n - 1. 
# По идее, каждое число должно было встречаться в списке ровно один раз, 
# однако два «проказливых» числа пробрались в список повторно, из-за чего он стал длиннее, чем должен был быть.
# Ваша задача — как городского детектива — найти эти два «хитрых» числа. 
# Верните массив из двух элементов, содержащий эти числа (в любом порядке), чтобы в Диджитвиле снова воцарился покой.
from collections import Counter

class Solution:
    def getSneakyNumbers(self, nums: list[int]) -> list[int]:
        result: list[int] = []

        cnt = Counter(nums).most_common(2)
        result.append(cnt[0][0])
        result.append(cnt[1][0])

        return result

example = Solution()

nums = [0,1,1,0]
result1 = example.getSneakyNumbers(nums)
# Explanation: The numbers 0 and 1 each appear twice in the array.
print( "result1", result1)
assert result1 == [0,1]


nums = [0,3,2,1,3,2]
result2 = example.getSneakyNumbers(nums)
# Explanation: The numbers 2 and 3 each appear twice in the array.
print( "result2", result2)
assert result2 == [2,3]

nums = [7,1,5,4,3,4,6,0,9,5,8,2]
result3 = example.getSneakyNumbers(nums)
# Explanation: The numbers 4 and 5 each appear twice in the array.
print( "result3", result3)
assert result3 == [4,5]
        