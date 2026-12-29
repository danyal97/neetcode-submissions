class Trie:
    def __init__(self, last=False, val=None):
        self.children = {}
        self.last = False
        self.val = val
class WordDictionary:

    def __init__(self):
        self.trie = Trie(val = 0)

    def addWord(self, word: str) -> None:
        ch = self.trie.children
        ln = len(word) - 1
        k = 0
        for i in word:
            if i not in ch:
                ch[i] = Trie(val = i)
            if k == ln:
                ch[i].last = True
            ch = ch[i].children
            k+=1


    def search(self, word: str) -> bool:
        ch = self.trie.children
        ln = len(word)

        def rec(j,s,ch, last, found, h):
            # print(j,word,ch, last, found,s)
            if s == len(word) and last:
                print(word,"found out")
                return True
            for i in range(s,len(word)):
                if word[i] in ch:
                    return rec(word[i],i+1,ch[word[i]].children, ch[word[i]].last, True, h)
                elif word[i] == ".":
                    keys = list(ch.keys())
                    for f in range(0, len(keys)):
                        if rec(keys[f],i+1,ch[keys[f]].children, ch[keys[f]].last, found, f+1):
                            return True
                return False
                # else
            return False
        

        return rec("",0,ch, False, False, 0)