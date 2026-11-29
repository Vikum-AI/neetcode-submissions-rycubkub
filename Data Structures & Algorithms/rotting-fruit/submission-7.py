class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS = len(grid)
        COLS = len(grid[0])

        print(ROWS, COLS)

        queue = deque()
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 2:
                    queue.append((r, c))

        res = 0

        while queue:
            res += 1

            for i in range(len(queue)):
                r, c = queue.popleft()

                combinations = [(1, 0), (0, 1), (-1, 0), (0, -1)]


                for a, b in combinations:
                    if (0 <= r+a < ROWS and 0 <= c+b < COLS
                        and grid[r+a][c+b] == 1):
                        grid[r+a][c+b] = 2
                        queue.append((r+a, c+b))

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 1:
                    return -1

        return res - 1 if res > 0 else res
            