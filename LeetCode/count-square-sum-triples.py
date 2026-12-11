# Пифагорова тройка (a, b, c) — это тройка целых чисел, удовлетворяющая уравнению a² + b² = c².
# Для заданного целого числа n найдите количество таких пифагоровых троек, что 1 <= a, b, c <= n.

class Solution:
    def countTriples(self, n: int) -> int:
        result: int = 0

        r_l: list[list[int]] = []

        for i in range(1, n+1):
            for j in range(i):
                for k in range(i):
                    if j*j + k*k == i*i:
                        new = (j,k,i)
                        if new not in r_l:
                            r_l.append(new)

        result = len(r_l)
        return result

example = Solution()

n = 5
result1 = example.countTriples(n)
# Explanation: The square triples are (3,4,5) and (4,3,5).
print( "result1", result1)
assert result1 == 2

n = 10
result2 = example.countTriples(n)
# Explanation: The square triples are (3,4,5), (4,3,5), (6,8,10), and (8,6,10).
print( "result2", result2)
assert result2 == 4
