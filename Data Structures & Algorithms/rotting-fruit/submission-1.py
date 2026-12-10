class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        
        visited = set()
        total = 0
        ROWS, COLS = len(grid), len(grid[0])
        q = deque()

        def rottenneighbors(r, c):
            if (r < 0 or
                r == ROWS or
                c < 0 or
                c == COLS or
                (r,c) in visited or 
                grid[r][c] != 1):
                return 

            visited.add((r,c))
            q.append((r,c))
                

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] != 0:
                    total += 1
                if grid[r][c] == 2:
                    q.append((r,c))
                    visited.add((r,c))

        time = -1
        while q:

            for i in range(len(q)):
                r,c = q.popleft()
                
                rottenneighbors(r+1, c)
                rottenneighbors(r-1, c)
                rottenneighbors(r, c+1)
                rottenneighbors(r, c-1)

            time += 1

        return max(0, time) if total == len(visited) else -1