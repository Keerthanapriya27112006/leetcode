
class Solution:
    def fourSumCount(self, nums1, nums2, nums3, nums4):
        freq = {}

        for a in nums1:
            for b in nums2:
                total = a + b
                freq[total] = freq.get(total, 0) + 1

        count = 0

        for c in nums3:
            for d in nums4:
                count += freq.get(-(c + d), 0)

        return count
