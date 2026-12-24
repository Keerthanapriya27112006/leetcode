
class Solution:
    def bulbSwitch(self, n):
        count = 0

        while (count + 1) * (count + 1) <= n:
            count += 1

        return count
