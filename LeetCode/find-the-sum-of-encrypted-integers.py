# Дан целочисленный массив `nums`, содержащий положительные целые числа.
# Определим функцию `encrypt` следующим образом: `encrypt(x)` заменяет каждую цифру в числе `x` на наибольшую из имеющихся в нём цифр. 
# Например, `encrypt(523) = 555`, а `encrypt(213) = 333`.
# Верните сумму преобразованных (зашифрованных) элементов.

class Solution:
    def sumOfEncryptedInt(self, nums: list[int]) -> int:
        result: int = 0

        for elem in nums:
            str_elem = str(elem)
            list_str_elem = list(str_elem)
            
            maximum = 0
            for i in list_str_elem:
                if maximum < int(i):
                    maximum = int(i)

            stroka = ""
            stroka = stroka + (str(maximum) * len(str_elem))
            result += int(stroka)


        return result


example = Solution()

nums = [1,2,3]
result1 = example.sumOfEncryptedInt(nums)
# Explanation: Explanation: The encrypted elements are [1,2,3]. The sum of encrypted elements is 1 + 2 + 3 == 6
print( "result1", result1)
assert result1 == 6
        