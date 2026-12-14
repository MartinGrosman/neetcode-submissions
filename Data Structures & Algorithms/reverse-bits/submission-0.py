class Solution:
    def reverseBits(self, n: int) -> int:
        x = n & 0xFFFFFFFF
        res = 0
        for _ in range(32):
            res = (res << 1) | (x & 1)
            x >>= 1
        return res