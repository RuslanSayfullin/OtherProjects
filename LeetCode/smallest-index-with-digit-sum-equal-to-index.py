# Дан целочисленный массив nums.
# Верните наименьший индекс i, такой что сумма цифр числа nums[i] равна i.
# Если такого индекса не существует, верните -1.

class Solution:
    def smallestIndex(self, nums: list[int]) -> int:
        result: int = 1000

        for i in range(len(nums)):
            st = str(nums[i])
            tmp = 0
            for elem in st:
                tmp += int(elem)

            if i == tmp and i < result:
                result = i

        if result == 1000:
            return -1
        
        return result

example = Solution()

nums = [1,3,2]
result1 = example.smallestIndex(nums)
# Explanation: For nums[2] = 2, the sum of digits is 2, which is equal to index i = 2. Thus, the output is 2.
print( "result1", result1)
assert result1 == 2