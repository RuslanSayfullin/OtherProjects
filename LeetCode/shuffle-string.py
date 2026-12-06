# Дана строка s и целочисленный массив indices той же длины. 
# Строка s переставляется таким образом, что символ, находившийся на позиции i, перемещается на позицию indices[i] в ​​новой строке.
# Верните переставленную строку.

class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        result: str = ""

        for j in range(len(s)):
            print(j)
            for elem in indices:
                if elem == j:
                    result = result + s[indices.index(elem)]

        return result

example = Solution()

s = "codeleet"
indices = [4,5,6,7,0,2,1,3]
result1 = example.restoreString(s, indices)
# Explanation: As shown, "codeleet" becomes "leetcode" after shuffling.
print( "result1", result1)
assert result1 == "leetcode"