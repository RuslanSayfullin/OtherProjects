# Дан массив `arr`, состоящий из различных целых чисел. 
# Найдите все пары элементов, для которых абсолютная разность является минимальной среди всех возможных пар элементов массива.
# Верните список таких пар, упорядоченный по возрастанию (с учетом самих пар). Каждая пара `[a, b]` должна удовлетворять следующим условиям:
# `a` и `b` — элементы массива `arr`;
# `a < b`;
# `b - a` равно минимальной абсолютной разности между любыми двумя элементами массива `arr`.

class Solution:
    def minimumAbsDifference(self, arr: list[int]) -> list[list[int]]:
        result: list[list[int]] = []

        arr.sort()
        print(arr)
        for i in range(len(arr)-1):
            tmp = []
            if arr[i] < arr[i+1]:
                tmp.append(arr[i])
                tmp.append(arr[i+1])
            else:
                tmp.append(arr[i])
                tmp.append(arr[i+2])

            result.append(tmp)

        return result

example = Solution()

arr = [4,2,1,3]
result1 = example.minimumAbsDifference(arr)
# Explanation: The minimum absolute difference is 1. List all pairs with difference equal to 1 in ascending order.
print( "result1", result1)
assert result1 == [[1,2],[2,3],[3,4]]

arr = [1,3,6,10,15]
result2 = example.minimumAbsDifference(arr)
print( "result2", result2)
assert result2 == [[1,3],[3,6],[6,10],[10,15]]