class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, longest = 0, 0
        hset = set()
        n = len(s)
        for r in range(n):
            while s[r] in hset:
                hset.remove(s[l])
                l += 1
            cur = (r - l) + 1
            longest = max(longest, cur)
            hset.add(s[r])
        return longest