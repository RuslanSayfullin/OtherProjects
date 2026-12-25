# Дан целочисленный массив `nums` и целое число `k`.
# Найдите абсолютную разность между:
#   * суммой `k` наибольших элементов массива; и
#   * суммой `k` наименьших элементов массива.
# Верните целое число, представляющее эту разность.

class Solution:
    def absDifference(self, nums: list[int], k: int) -> int:
        result: int = 0

        nums.sort()
        print(nums)

        max_sum = 0
        min_sum = 0

        for i in range(k):
            max_sum += nums[-(i+1)]

        for i in range(k):
            min_sum += nums[i]

        result = abs(max_sum - min_sum)

        return result

example = Solution()

nums = [5,2,2,4]
k = 2
result1 = example.absDifference(nums, k)
# Explanation: The k = 2 largest elements are 4 and 5. Their sum is 4 + 5 = 9.
# The k = 2 smallest elements are 2 and 2. Their sum is 2 + 2 = 4.
# The absolute difference is abs(9 - 4) = 5.
print( "result1", result1)
assert result1 == 5


nums = [100]
k = 1
result2 = example.absDifference(nums, k)
# Explanation: The largest element is 100.
# The smallest element is 100.
# The absolute difference is abs(100 - 100) = 0.
print( "result2", result2)
assert result2 == 0
