class Solution:
    def maxArea(self, height: list[int]) -> int:
        l, r = 0, len(height) - 1
        res = []
        while l < r:
            if height[l] > height[r]:
                area = height[r] * (r - l)
                r -= 1
                res.append(area)
            elif height[l] < height[r]:
                area = height[l] * (r - l)
                l += 1
                res.append(area)
            else: 
                area = height[l] * (r - l)
                r -= 1
                l += 1
                res.append(area) 
        return max(res)