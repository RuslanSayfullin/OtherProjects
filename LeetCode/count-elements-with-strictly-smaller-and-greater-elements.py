# Дан целочисленный массив nums; 
# верните количество элементов, для которых в массиве nums существуют как строго меньший, так и строго больший элемент.

class Solution:
    def countElements(self, nums: list[int]) -> int:
        result: int = 0

        smaller = False
        greater = False
        
        for i in nums:
            for elem in nums:
                if elem < i:
                    smaller = True

                if elem > i:
                    greater = True

            if smaller and greater:
                result += 1

            smaller = False
            greater = False

        return result

example = Solution()

nums = [11,7,2,15]
result1 = example.countElements(nums)
print( "result1", result1)
assert result1 == 2