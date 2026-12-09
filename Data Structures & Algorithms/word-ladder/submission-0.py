from collections import deque, defaultdict
class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: list[str]) -> int:
        if endWord not in wordList:
            return 0
        bucket = defaultdict(list)
        for w in wordList:
            for i in range(len(beginWord)):
                bucket[w[:i] + "*" + w[i+1:]].append(w)
        q = deque([(beginWord, 1)])
        visited = {beginWord}
        while q:
            word, steps = q.popleft()
            if word == endWord:
                return steps
            for i in range(len(beginWord)):
                cur = word[:i] + "*" + word[i+1:]
                for next in bucket[cur]:
                    if next not in visited:
                        q.append((next, steps + 1)) 
                        visited.add(next)
                bucket[cur] = []
        return 0