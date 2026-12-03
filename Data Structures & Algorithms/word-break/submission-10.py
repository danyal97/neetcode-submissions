class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:

        self.ans = False
        def rec(s):
            # print(s,"".join(s.split("#")))
            if "".join(s.split("#")) =="":
                self.ans = True
                # print("True")
                return
            # ans = False
            for i in range(0, len(wordDict)):
                word = wordDict[i]
                if word in s:
                    t = "#".join(s.split(word))
                    # t = t.replace(word, "")
                    rec(t)
        
        rec(s)

        return self.ans