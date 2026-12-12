class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific, atlantic = set(), set()

        def bfs(r,c, visited):
            q = deque()
            q.append((r,c))
            visited.add((r,c))

            while q:
                
                r, c = q.popleft()
                directions = ([1,0], [-1,0], [0, 1], [0, -1])

                for nr, nc in directions:
                    nr += r
                    nc += c

                    if (nr < 0 or
                    nr == ROWS or
                    nc < 0 or
                    nc == COLS or
                    (nr,nc) in visited or
                    heights[nr][nc] < heights[r][c]):
                        continue

                    q.append((nr, nc))
                    visited.add((nr, nc))

                        
        for r in range(ROWS):
            for c in range(COLS):
                if r == 0 or c == 0:
                    bfs(r,c,pacific)
                if r == ROWS-1 or c == COLS-1:
                    bfs(r, c, atlantic)

        return list(atlantic & pacific)
