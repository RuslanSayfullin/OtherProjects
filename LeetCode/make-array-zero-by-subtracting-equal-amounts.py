# Дан массив неотрицательных целых чисел `nums`. За одну операцию необходимо:
#   * Выбрать положительное целое число `x`, такое что `x` меньше или равно наименьшему ненулевому элементу в `nums`. 
#   * Вычесть `x` из каждого положительного элемента в `nums`.
# Верните минимальное количество операций, необходимых для того, чтобы все элементы в `nums` стали равны 0.

class Solution:
    def minimumOperations(self, nums: list[int]) -> int:
        result: int = 0

        tmp = nums

        if set(tmp) != {0}:
            
            while set(tmp) != {0}:
                minimum = 100000
                for i in tmp:
                    if i != 0 and i < minimum:
                        minimum = i
                
                for i in range(len(tmp)):
                    if tmp[i] - minimum >= 0:
                        tmp[i] = tmp[i] - minimum
                    else:
                        tmp[i] = 0

                result += 1

        return result


example = Solution()
    
nums = [1,5,0,3,5]
result1 = example.minimumOperations(nums)
# Explanation: In the first operation, choose x = 1. Now, nums = [0,4,0,2,4].
# In the second operation, choose x = 2. Now, nums = [0,2,0,0,2].
# In the third operation, choose x = 2. Now, nums = [0,0,0,0,0].
assert result1 == 3
print( "result1", result1)