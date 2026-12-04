# Даны две строки, s и goal. Верните true, если строку s можно превратить в строку goal путем некоторого количества сдвигов, и false в противном случае.
# Сдвиг строки s заключается в перемещении самого левого символа строки в самую правую позицию. 
# Например, если s = "abcde", то после одного сдвига она станет равна "bcdea".

class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        result: bool = False

        k = -1
        for k in range(len(s)):
            right = s[-k % len(s) :] + s[: -k % len(s)]
            print(right)
            if right == goal:
                result = True
                break

        return result

example = Solution()

s = "abcde"
goal = "cdeab"
result1 = example.rotateString(s, goal)
# Explanation: Rotating s to the left by 2 positions moves "ab" to the end, resulting in "cdeab", which is equal to goal.
print( "result1", result1)
assert result1