class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort()
        res, i = {}, 0
        result = [0]*len(queries)
        min_heap = []

        for q in sorted(queries):
            while i < len(intervals) and intervals[i][0] <= q:
                l , r = intervals[i]
                heapq.heappush(min_heap,(r - l + 1, r))
                i += 1

            while len(min_heap) and min_heap[0][1] < q:
                heapq.heappop(min_heap)
            
            res[q] = min_heap[0][0] if min_heap else -1
        i = 0
        for q in queries:
            result[i] = res[q]
            i += 1
        return result
