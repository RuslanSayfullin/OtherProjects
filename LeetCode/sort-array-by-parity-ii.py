# Дан массив целых чисел `nums`, в котором ровно половина чисел — нечётные, а другая половина — чётные.
# Отсортируйте массив так, чтобы для каждого элемента `nums[i]` выполнялось следующее условие: 
# если `nums[i]` — нечётное число, то индекс `i` должен быть нечётным, 
# а если `nums[i]` — чётное число, то индекс `i` должен быть чётным.
# Верните любой вариант массива, удовлетворяющий этому условию.
class Solution:
    def sortArrayByParityII(self, nums: list[int]) -> list[int]:

        for i in range(len(nums)-1):
            
            if nums[i] % 2 != 0 and i % 2 == 0:
                flag = True
                index = i + 1
                while flag:
                    if nums[index] % 2 == 0:
                        tmp = nums[index]
                        nums[index] = nums[i]
                        nums[i] = tmp
                        flag = False
                    else:
                        index +=1
            
            if nums[i] % 2 == 0 and i % 2 != 0:
                
                flag = True
                index = i + 1
                while flag:
                    if nums[index] % 2 != 0:
                        tmp = nums[index]
                        nums[index] = nums[i]
                        nums[i] = tmp
                        flag = False
                    else:
                        index +=1

        return nums


example = Solution()

nums = [4,2,5,7]
result1 = example.sortArrayByParityII(nums)
# Explanation:  [4,7,2,5], [2,5,4,7], [2,7,4,5] would also have been accepted.
print( "result1", result1)
assert result1 == [4,5,2,7]