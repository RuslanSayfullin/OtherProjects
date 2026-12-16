# Дан целочисленный массив nums.
# Вы заменяете каждый элемент в nums суммой его цифр.
# Верните минимальный элемент в nums после выполнения всех замен.

class Solution:
    def minElement(self, nums: list[int]) -> int:
        result: int = 10_000

        for element in nums:
            tmp_element = str(element)
            tmp = 0
            for i in tmp_element:
                tmp += int(i)
            if tmp < result:
                result = tmp

        return result


example = Solution()

nums = [10,12,13,14]
result1 = example.minElement(nums)
# Explanation: nums becomes [1, 3, 4, 5] after all replacements, with minimum element 1.
print( "result1", result1)
assert result1 == 1

nums = [999,19,199]
result2 = example.minElement(nums)
print( "result2", result2)
assert result2 == 10