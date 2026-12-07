class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        d = {}
        rows =  len(matrix)
        cols =  len(matrix[0])
        self.ans = []
        self.k = 0
        def rec(i,j):

            # print(i,j)
            # if 
            if (i,j) in d:
                return
            if i < 0:
                return
            if j < 0:
                return
            if i == rows:
                return
            if j == cols:
                return
            d[(i,j)] = matrix[i][j] 
            tmp_i, tmp_j = i, j
            while j < cols - 1 - self.k:
                d[(i,j)] = matrix[i][j] 
                self.ans.append(matrix[i][j])
                j+=1
            while i < rows - 1 - self.k:
                d[(i,j)] = matrix[i][j] 
                self.ans.append(matrix[i][j])
                i+=1
            while j > 0 + self.k:
                d[(i,j)] = matrix[i][j] 
                self.ans.append(matrix[i][j])
                j-=1
            while i > 0 + self.k:
                d[(i,j)] = matrix[i][j] 
                self.ans.append(matrix[i][j])
                i-=1

            self.k+=1
            print(self.ans)
            i, j = tmp_i + 1, tmp_j + 1
            rec(i,j)

        rec(0,0)
        # print()
        return list(d.values())
        