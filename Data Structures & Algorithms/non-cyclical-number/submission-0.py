class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        while n not in visit:
            visit.add(n)
            n = sum(int(ch) ** 2 for ch in str(n))
            if n == 1:
                return True
        return False