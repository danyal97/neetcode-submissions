class Trie:
    def __init__(self, last = False, visited = False):
        self.children = {}
        self.last = last
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        self.trie = Trie()
        def addWords(words):
            for word in words:
                ch = self.trie
                for i in word:
                    if i not in ch.children:
                        ch.children[i] = Trie()
                    ch = ch.children[i]
                ch.last = True
        
        addWords(words)
            

        directions = ((1,0),(0,1),(-1,0),(0,-1))
        rows = len(board)
        cols = len(board[0])
        
        
        def dfs(i,j,arr, ch ,visited):
            anss = []
            if ch.last:
                anss.append("".join(arr))
                ch.last = False
            for x,y in directions:
                n_x = x + i
                n_y = y + j
                if n_x >=0 and n_y>=0 and n_x < rows and n_y < cols and board[n_x][n_y] in ch.children and visited[n_x][n_y] == 0:
                    visited[n_x][n_y] = 1
                    anss+=dfs(n_x,n_y, arr + [board[n_x][n_y]] , ch.children[board[n_x][n_y]] , visited)
                    visited[n_x][n_y] = 0
            return anss
        
        ans = []
        visited = [[0 for i in range(0,cols)] for j in range(0, rows) ]
        for i in range(0, rows):
            for j in range(0, cols):
                if board[i][j] in self.trie.children:
                    visited[i][j] = 1
                    word = dfs(i,j,[board[i][j]], self.trie.children[board[i][j]], visited )
                    if len(word) >= 1:
                        ans.extend(word)
                    visited[i][j] = 0
        return(ans)
            
        