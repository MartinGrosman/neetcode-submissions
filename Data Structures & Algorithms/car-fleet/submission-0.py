class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        cf = []
        for i in range(len(position)):
            cf.append([position[i], speed[i]])
        cf.sort()
        stack = []
        for i in range(len(cf) - 1, -1, -1):
            eta = ((target - cf[i][0]) / cf[i][1])
            stack.append(eta)
            if len(stack) >= 2 and stack[-1] <= stack[-2]:
                stack.pop()
        return len(stack)