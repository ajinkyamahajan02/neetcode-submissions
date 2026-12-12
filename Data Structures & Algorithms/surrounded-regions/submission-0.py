class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])
    
        def bfs(r, c, visited):
            reach = set()
            is_surrounded = True
            q = deque() 
            q.append((r,c))
            visited.add((r,c))
            reach.add((r,c))

            while q:
                r,c = q.popleft()

                if (r == 0 or r == ROWS-1 or
                    c == 0 or c == COLS-1):
                    is_surrounded = False

                directions = (
                    [r+1, c],
                    [r-1, c],
                    [r, c+1],
                    [r, c-1]
                )

                for nr, nc in directions:
                    if (nr < 0 or 
                        nr == ROWS or
                        nc < 0 or
                        nc == COLS or
                        (nr, nc) in visited):
                        continue

                    if board[nr][nc] == "O":
                        q.append((nr,nc)) 
                        visited.add((nr,nc))
                        reach.add((nr, nc))

            if is_surrounded:
                for r,c in reach:
                    board[r][c] = "X"

        
        visited = set()
        for r in range(ROWS):
            for c in range(COLS):
                if board[r][c] == "O" and (r,c) not in visited:
                    bfs(r, c, visited)