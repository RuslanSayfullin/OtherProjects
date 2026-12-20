# Дан целочисленный массив `nums` и целое число `k`.
# За одну операцию можно выбрать любой индекс `i` (где `0 <= i < nums.length`) и изменить значение `nums[i]` на `nums[i] + x`, 
# где `x` — целое число из диапазона `[-k, k]`.
# Эту операцию можно применить к каждому индексу `i` не более одного раза.
# Оценка массива `nums` определяется как разность между максимальным и минимальным элементами в этом массиве.
# Верните минимально возможную оценку массива `nums` после применения указанной операции (не более одного раза для каждого индекса).

class Solution:
    def smallestRangeI(self, nums: list[int], k: int) -> int:
        result: int = 0

        if len(nums) > 1:
            srt = sorted(nums, reverse=True)

            optimum = []
            optimum.append(srt[0]-k)

            for i in range(1, len(srt)):
                rst = optimum[0] - srt[i]
                if rst >= k:
                    optimum.append(srt[i]+k)
                else:
                    optimum.append(optimum[0] - srt[i])
            print(optimum)
            result = max(optimum) - min(optimum)

        return result



example = Solution()

nums = [1]
k = 0
result1 = example.smallestRangeI(nums, k)
# Explanation: The score is max(nums) - min(nums) = 1 - 1 = 0.
print( "result1", result1)
assert result1 == 0

nums = [0,10]
k = 2
result2 = example.smallestRangeI(nums, k)
# Explanation: Change nums to be [2, 8]. The score is max(nums) - min(nums) = 8 - 2 = 6.
print( "result2", result2)
assert result2 == 6

nums = [1,3,6]
k = 3
result3 = example.smallestRangeI(nums, k)
# Explanation: Change nums to be [4, 4, 4]. The score is max(nums) - min(nums) = 4 - 4 = 0.
print( "result3", result3)
assert result3 == 0