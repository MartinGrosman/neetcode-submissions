class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        numSet = set(nums)
        longest = 0
        for n in numSet:
            length = 1
            if (n - 1) in numSet:
                continue
            while (n + length) in numSet:
                length += 1
            longest = max(length, longest)
        return longest