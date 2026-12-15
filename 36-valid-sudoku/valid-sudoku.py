class Solution(object):
    def isValidSudoku(self, board):
        for i in range(0,9):
            seen=set()
            j=0
            while j<9:
                if board[i][j] ==".":
                    j+=1
                elif board[i][j] not in seen:
                    seen.add(board[i][j])
                    j+=1
                else:
                    return False
        for i in range(0,9):
            seen=set()
            j=0
            while j<9:
                if board[j][i] ==".":
                    j+=1
                elif board[j][i] not in seen:
                    seen.add(board[j][i])
                    j+=1
                else:
                    return False
        for box_row in range(3):
            for box_col in range(3):
                start_row = box_row * 3
                start_col = box_col * 3
                seen=set()
                for r in range(start_row, start_row + 3):
                    for c in range(start_col, start_col + 3):
                        if board[r][c] ==".":
                            continue
                        elif board[r][c] not in seen:
                            seen.add(board[r][c])
                        else:
                            return False
        return True