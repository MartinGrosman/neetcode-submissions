class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        hold = sold = float("-inf")
        rest = 0
        for p in prices:
            prev_hold, prev_sold, prev_rest = hold, sold, rest
            hold = max(prev_hold, prev_rest - p)
            sold = prev_hold + p
            rest = max(prev_rest, prev_sold)
        return max(sold, rest)