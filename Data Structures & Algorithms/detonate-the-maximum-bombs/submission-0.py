import math
class Solution:
    def maximumDetonation(self, bombs: list[list[int]]) -> int:
        adjlist = [[] for _ in range(len(bombs))]

        for i in range(len(bombs)):
            x1, y1, r1 = bombs[i]
            for j in range(i + 1, len(bombs)):
                x2, y2, r2 = bombs[j]
                d = math.sqrt((x1 - x2)**2 + (y1 - y2)**2)

                if d <= r1:
                    adjlist[i].append(j)
                if d <= r2:
                    adjlist[j].append(i)
        
        def dfs(i, visit):
            if i in visit:
                return 0
            visit.add(i)

            for nei in adjlist[i]:
                dfs(nei, visit)
            
            return len(visit)
        res = 1

        for i in range(len(bombs)):
            res = max(res, dfs(i , set()))
        return res