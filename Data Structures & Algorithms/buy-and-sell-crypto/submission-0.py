class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        l = 0
        maxP = 0
        for r in range(1, len(prices)):
            if prices[r] < prices[l]:
                l = r
            else:
                maxP = max(maxP, prices[r] - prices[l])
        return maxP