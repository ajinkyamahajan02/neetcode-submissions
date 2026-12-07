class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid:
            return 0

        visited = set()
        ROWS, COLS = len(grid), len(grid[0])
        numIslands = 0

        def dfs(row, col):
            q = collections.deque()
            
            visited.add((row, col))
            q.append((row, col))

            while q:
                r, c = q.popleft()
                directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]

                for dr, dc in directions:
                    new_row = r + dr
                    new_col = c + dc

                    if (new_row in range(ROWS) and
                        new_col in range(COLS) and 
                        ((new_row,new_col)) not in visited and
                        grid[new_row][new_col] == "1"):
                        visited.add((new_row, new_col))
                        q.append((new_row,new_col))
            

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and ((r,c)) not in visited:
                    dfs(r, c)
                    numIslands += 1

        return numIslands