# Дан массив `bulbs`, содержащий целые числа от 1 до 100.
# Имеется 100 лампочек, пронумерованных от 1 до 100. Изначально все они выключены.
# Для каждого элемента `bulbs[i]` в массиве `bulbs`:
#   - Если лампочка с номером `bulbs[i]` в данный момент выключена, включите её. В противном случае — выключите её.
# Верните список целых чисел, соответствующих номерам включенных лампочек, отсортированный по возрастанию. Если ни одна лампочка не включена, верните пустой список.

class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        result: list[int] = []

        for bulb in bulbs:
            if bulb in result:
                result.remove(bulb)
            elif bulb not in result:
                result.append(bulb)

        result.sort()
        return result


example = Solution()

bulbs = [10,30,20,10]
result1 = example.toggleLightBulbs(bulbs)
# Explanation: 
# The bulbs[0] = 10th light bulb is currently off. We switch it on.
# The bulbs[1] = 30th light bulb is currently off. We switch it on.
# The bulbs[2] = 20th light bulb is currently off. We switch it on.
# The bulbs[3] = 10th light bulb is currently on. We switch it off.
#In the end, the 20th and the 30th light bulbs are on.
print( "result1", result1)
assert result1 ==  [20,30]