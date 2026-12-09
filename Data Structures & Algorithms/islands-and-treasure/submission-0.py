class Solution:
    def islandsAndTreasure(self, grid):
        
        ROWS, COLS = len(grid), len(grid[0])

        def dfs(r, c, visited, currDist, minDist):

                if (r < 0 or r >= ROWS or
                    c < 0 or c >= COLS or
                    (r,c) in visited or
                    grid[r][c] == -1):
                        return minDist

                if currDist >= minDist:
                    return minDist

                if grid[r][c] == 0:
                    minDist = min(currDist, minDist)
                    return minDist

                visited.add((r,c))

                minDist = dfs(r+1, c, visited, currDist+1, minDist)
                minDist = dfs(r-1, c, visited, currDist+1, minDist)
                minDist = dfs(r, c+1, visited, currDist+1, minDist)
                minDist = dfs(r, c-1, visited, currDist+1, minDist)

                visited.remove((r, c))

                return minDist

        for r in range(ROWS):
            for c in range(COLS):
                  if grid[r][c] == 2147483647:
                        minDist = dfs(r, c, set(), 0, 2147483647)
                        grid[r][c] = minDist