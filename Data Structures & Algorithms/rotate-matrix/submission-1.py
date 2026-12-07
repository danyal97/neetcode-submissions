class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        n = len(matrix)
        for i in range(0, len(matrix) // 2):
            matrix[i], matrix[n-i-1] = matrix[n-i-1], matrix[i]  

        for i in range(0, len(matrix)):


            for j in range(i, len(matrix)):

                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        print(matrix)  

        