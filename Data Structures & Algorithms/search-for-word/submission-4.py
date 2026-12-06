class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        seen = set()
        def backtrack(i,r,c):
            if board[r][c] != word[i]:
                return False
            elif i == len(word) - 1 and board[r][c] == word[i]:
                return True
            for dr, dc in ((0,1),(0,-1),(1,0),(-1,0)):
                nr, nc = r + dr, c + dc
                if 0 <= nr < len(board) and 0 <= nc < len(board[0]) and (nr,nc) not in seen:
                    seen.add((nr,nc))
                    if backtrack(i + 1, nr, nc):
                        return True
                    seen.remove((nr,nc))
            return False
        
        for r in range(len(board)):
            for c in range(len(board[0])):
                seen.add((r,c))
                if backtrack(0,r,c):
                    return True
                seen.remove((r,c))
        return False