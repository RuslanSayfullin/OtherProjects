# Дан целочисленный массив nums.
# За один ход можно увеличить значение любого отдельного элемента nums[i] на 1.
# Верните минимальное общее количество ходов, необходимое для того, чтобы все элементы в nums стали равными.

class Solution:
    def minMoves(self, nums: list[int]) -> int:
        result: int = 0

        target: int = max(nums)

        for element in nums:
            result += target - element

        return result


example = Solution()

nums = [2,1,3]
result1 = example.minMoves(nums)
# Explanation: To make all elements equal:
# Increase nums[0] = 2 by 1 to make it 3.
# Increase nums[1] = 1 by 1 to make it 2.
# Increase the updated nums[1] = 2 by 1 to make it 3.
# Now, all elements of nums are equal to 3. The minimum total moves is 3.
print( "result1", result1)
assert result1 == 3

nums = [4,4,5]
result2 = example.minMoves(nums)
# Explanation: To make all elements equal:
#   Increase nums[0] = 4 by 1 to make it 5.
#   Increase nums[1] = 4 by 1 to make it 5.
#   Now, all elements of nums are equal to 5. The minimum total moves is 2.
print( "result2", result2)
assert result2 == 2