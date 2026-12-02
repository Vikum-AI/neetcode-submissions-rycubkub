class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLS = len(board[0])
        
        def dfs(r, c, i, seen):
            if (r < 0 or c < 0
                or r >= ROWS or c >= COLS
                or i > len(word)
                or (r, c) in seen):
                return False

            if board[r][c] != word[i]:
                return False
            
            print(r, c, i)

            i += 1

            if i == len(word):
                print('found')
                return True

            paths = [(0, 1), (1, 0), (0, -1), (-1, 0)]
            
            seen.add((r, c))

            for pr, pc in paths:
                if (r + pr, c + pc) not in seen:
                    if dfs(r + pr, c + pc, i, seen):
                        return True

            seen.remove((r, c))

            return False


        for r in range(ROWS):
            for c in range(COLS):
                if word[0] == board[r][c]:
                    if dfs(r, c, 0, set()):
                        return True

        return False


            
            
