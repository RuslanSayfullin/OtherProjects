# Дан целочисленный массив `nums`, состоящий из уникальных элементов. 
# Верните все возможные подмножества (множество всех подмножеств).
# Результирующее множество не должно содержать дублирующихся подмножеств. 
# Ответ можно вернуть в любом порядке.
from itertools import combinations


class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        result: list[list[int]] = []

        result = [list(comb) for r in range(len(nums) +1) for comb in combinations(nums, r)]

        return result


example = Solution()
    
nums = [1,2,3]
result1 = example.subsets(nums)
print( "result1", result1)
assert result1 ==  [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]

