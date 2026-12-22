from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:
        res = []
        graph = defaultdict(list)
        for f, t in sorted(tickets, reverse=True):
            graph[f].append(t)
        def dfs(fr):
            while graph[fr]:
                dfs(graph[fr].pop())
            res.append(fr)
        dfs("JFK")
        return res[::-1]