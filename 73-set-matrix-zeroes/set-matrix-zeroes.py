class Solution(object):
    def setZeroes(self, matrix):
        rows=set()
        cols=set()
        no_of_rows=len(matrix)
        no_of_cols=len(matrix[0])
        for i in range(no_of_rows):
            for j in range(no_of_cols):
                if matrix[i][j]==0:
                    rows.add(i)
                    cols.add(j)
        for i in range(no_of_rows):
            for j in range(no_of_cols):
                if i in rows or j in cols:
                    matrix[i][j]=0
                    