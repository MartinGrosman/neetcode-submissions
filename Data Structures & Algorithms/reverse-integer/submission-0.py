class Solution:
    def reverse(self, x: int) -> int:
        sign = -1 if x < 0 else 1
        x = abs(x)
        rev = 0
        limit = 2**31 - 1 if sign == 1 else 2**31
        max_div, max_dig = limit // 10, limit % 10
        while x:
            if rev > max_div or (rev == max_div and x % 10 > max_dig):
                return 0
            rev = rev * 10 + x % 10
            x //= 10
        rev *= sign
        return rev