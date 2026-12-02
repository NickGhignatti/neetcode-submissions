class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        size_len = len(board)

        def has_duplicate(line: List[str]) -> bool:
            numbers = []

            for l in line:
                if l != ".":
                    if l in numbers:
                        return True
                    numbers.append(l)
            
            return False

        # Check on rows
        for row in board:
            if has_duplicate(row):
                return False

        # Check on columns
        for idx in range(size_len):
            column = []
            for idy in range(size_len):
                column.append(board[idy][idx])
            if has_duplicate(column):
                return False
        
        # Check on the 3x3 square
        for idx in range(0, size_len, 3):
            current_rows = board[idx:idx + 3]
            for idy in range(0, size_len, 3):
                square = []
                for row in current_rows:
                    square.extend(row[idy:idy+3])
                if has_duplicate(square):
                    return False

        return True