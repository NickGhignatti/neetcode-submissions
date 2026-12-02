class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        cols = defaultdict(set)
        rows = defaultdict(set)
        squares = defaultdict(set)

        for idx in range(9):
            for idy in range(9):
                if board[idx][idy] == ".":
                    continue
                if (board[idx][idy] in rows[idx] or 
                    board[idx][idy] in cols[idy] or 
                    board[idx][idy] in squares[(idx // 3, idy // 3)]):
                    return False

                cols[idy].add(board[idx][idy])
                rows[idx].add(board[idx][idy])
                squares[(idx // 3, idy // 3)].add(board[idx][idy])

        return True