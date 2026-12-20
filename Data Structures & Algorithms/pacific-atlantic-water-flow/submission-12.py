class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        directions = [(0,1),(0,-1),(1,0),(-1,0)]
        pac_res = set()
        atl_res = set()
        pac_border = deque()
        atl_border = deque()
        for r in range(rows):
            pac_border.append((r, 0))
            pac_res.add((r, 0))
        for c in range(cols):
            pac_border.append((0, c))
            pac_res.add((0, c))
        for r in range(rows):
            atl_border.append((r, cols - 1))
            atl_res.add((r, cols - 1))
        for c in range(cols):
            atl_border.append((rows - 1, c))
            atl_res.add((rows - 1, c))

        def bfs(q, res_set):
            while q:
                length = len(q)
                for i in range(length):
                    r, c = q.popleft()
                    for dr,dc in directions:
                        nr, nc = r + dr, c + dc
                        if (nr, nc) not in res_set and (0 <= nr < rows) and (0 <= nc < cols) and heights[nr][nc] >= heights[r][c]:
                            q.append((nr, nc))
                            res_set.add((nr , nc))
        bfs(pac_border, pac_res)
        bfs(atl_border, atl_res)

        return list(pac_res & atl_res)


        



        
        