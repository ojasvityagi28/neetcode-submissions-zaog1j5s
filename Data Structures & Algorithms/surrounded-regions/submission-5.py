class Solution:
    def solve(self, board: List[List[str]]) -> None:
        q = deque()
        rows, cols = len(board), len(board[0])
        directions = [(0 , 1), (1, 0), (0 , -1), (-1, 0)]

        for c in range(cols):
            if board[0][c] == "O":
                board[0][c] = "S"
                q.append((0, c))
            if board[rows - 1][c] == "O":
                board[rows - 1][c] = "S"
                q.append((rows - 1, c))
        
        for r in range(rows):
            if board[r][0] == "O":
                board[r][0] = "S"
                q.append((r, 0))
            if board[r][cols - 1] == "O":
                board[r][cols - 1] = "S"
                q.append((r, cols - 1))
        
        def add_cell(r, c):
            if 0 <= r < rows and 0 <= c < cols and board[r][c] == 'O':
                board[r][c] = "S"
                q.append((r, c))
        
        while q:
            length = len(q)
            for i in range(length):
                r , c = q.popleft()
                for dr, dc in directions:
                    nr , nc = r + dr, c + dc
                    add_cell(nr, nc)
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"
                elif board[r][c] == "S":
                    board[r][c] = "O"
        

        
        