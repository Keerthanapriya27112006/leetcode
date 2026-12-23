class Solution:
    def frequencySort(self, s):
        result = ""

        for i in sorted(set(s), key=s.count, reverse=True):
            result += i * s.count(i)

        return result
