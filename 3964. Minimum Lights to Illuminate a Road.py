
class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark positions covered by existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        cover = 0
        next_pos = 0

        # Find positions that are not illuminated
        for i in range(n):
            cover += diff[i]

            if cover == 0 and i >= next_pos:
                ans += 1
                next_pos = i + 3

        return ans
