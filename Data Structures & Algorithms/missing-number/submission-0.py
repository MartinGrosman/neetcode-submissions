class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        res = len(nums)
        for i, num in enumerate(nums):
            res ^= num ^ i
        return res