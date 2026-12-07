class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
    
        if not grid:
            return 0
    
        maxArea = 0
        ROWS, COLS = len(grid), len(grid[0])
        visited = set()

        def bfs(row, col):
            tempArea = 0

            q = collections.deque()

            if (row in range(ROWS) and
                col in range(COLS) and
                (row,col) not in visited and
                grid[row][col] == "1"):
                visited.add((row, col))
                q.append((row, col))
                tempArea += 1

            while q:
                r, c = q.popleft()

                directions = [[-1, 0], [1, 0], [0, -1], [0, 1]]

                for dr, dc in directions:
                    new_row = r + dr
                    new_col = c + dc
                    if (new_row in range(ROWS) and 
                        new_col in range(COLS) and
                        (new_row, new_col) not in visited and
                        grid[new_row][new_col] == "1"):
                        q.append((new_row, new_col))
                        visited.add((new_row, new_col))
                        tempArea += 1

            return tempArea

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1" and (r,c) not in visited:
                    maxArea = max(maxArea, bfs(r,c))

        return maxArea
