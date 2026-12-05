# Дана строка `paragraph` и массив строк `banned`, содержащий запрещенные слова. 
# Необходимо вернуть наиболее часто встречающееся слово, которого нет в списке запрещенных. 
# Гарантируется, что существует как минимум одно разрешенное слово и что ответ является единственным.
# При анализе слов в строке `paragraph` регистр не учитывается; ответ должен быть представлен в нижнем регистре.
# Обратите внимание, что слова не могут содержать знаки препинания.
import collections
import string

class Solution:
    def mostCommonWord(self, paragraph: str, banned: list[str]) -> str:
        result: str = ""
        max = 0

        translator = str.maketrans(string.punctuation, ' ' * len(string.punctuation))
        clean_text = paragraph.translate(translator) 

        lower_text = clean_text.lower()
        words = lower_text.split()
        print(words)
        d = collections.defaultdict(int)

        for word in words:
            d[word] += 1

        for word, count in d.items():

            if count > max and word not in banned:
                max = count
                result = word


        return result

example = Solution()

paragraph = "Bob hit a ball, the hit BALL flew far after it was hit."
banned = ["hit"]
result1 = example.mostCommonWord(paragraph, banned)
# Explanation: "hit" occurs 3 times, but it is a banned word.
# "ball" occurs twice (and no other word does), so it is the most frequent non-banned word in the paragraph. 
# Note that words in the paragraph are not case sensitive, that punctuation is ignored (even if adjacent to words, such as "ball,"), 
# and that "hit" isn't the answer even though it occurs more because it is banned.
print( "result1", result1)
assert result1 == "ball"

paragraph = "a b.b"
banned = []
result2 = example.mostCommonWord(paragraph, banned)
print( "result2", result2)
assert result2 == "b"