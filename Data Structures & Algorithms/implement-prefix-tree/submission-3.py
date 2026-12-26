class Tree:
    def __init__(self, val = 0, last = False):
        self.val = val
        self.children = []
        self.last = last 

class PrefixTree:

    def __init__(self):
        self.trie = Tree(0)

    def insert(self, word: str) -> None:
        children = self.trie.children 
        ln = len(word)
        
        for i in range(0,len(word)):
            found = False
            for k in range(0, len(children)):
                if children[k].val == word[i]:
                    if i == ln - 1:
                        children[k].last = True
                    children = children[k].children
                    found = True
                    
                    break
            if not found:
                if i == ln - 1:
                    children.append(Tree(word[i], last = True ))
                else:
                    children.append(Tree(word[i]))
                children = children[-1].children
                
        

        
        
        # print(self.trie.children[0].children[0].children[0].children[0].last)
        # print(self.trie.children[0].children[0].children[0].children[1].last)
                

    def search(self, word: str) -> bool:
        def rec(n, j, l):
            if j == len(word) and l:
                return True
            for i in range(j, len(word)):
                found = False
                for k in range(len(n)):
                    if n[k].val == word[i]:
                        found = True
                        return rec(n[k].children, i+1, n[k].last)
                if not found:
                    return False
            return False
        return(rec(self.trie.children,0, False ))
        

    def startsWith(self, prefix: str) -> bool:
        def rec(n, j):
            if j == len(prefix):
                return True
            for i in range(j, len(prefix)):
                found = False
                for k in range(len(n)):
                    if n[k].val == prefix[i]:
                        found = True
                        return rec(n[k].children, i+1)
                if not found:
                    return False
            return False
        return(rec(self.trie.children,0 ))