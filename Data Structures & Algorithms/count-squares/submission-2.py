from collections import defaultdict
class CountSquares:
    def __init__(self):
        self.cnt = defaultdict(int)

    def add(self, point: list[int]) -> None:
        self.cnt[tuple(point)] += 1

    def count(self, point: list[int]) -> int:
        px, py = point
        total = 0
        for (x, y), c in self.cnt.items():
            if x == px or abs(x - px) != abs(y - py):
                continue
            total += c * self.cnt.get((x, py), 0) * self.cnt.get((px, y), 0)
        return total