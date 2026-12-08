class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        d = {"rows":[], "cols": []}
        rows = len(matrix)
        cols = len(matrix[0])
        for i in range(rows):
            if 0 in matrix[i]:
                d["rows"].append(i)

        for j in range(cols):
            if 0 in [matrix[r][j] for r in range(rows)]:
                d["cols"].append(j)

        for i in d["rows"]:
            matrix[i] = [0] * cols

        for c in d["cols"]:
            for r in range(rows):
                matrix[r][c] = 0

        # print( matrix[0:cols][c])
        # print (matrix)
        
        