class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        m = {}
        def rec(ans):
            
            if ans > amount:
                return float('inf')
            
            if ans == amount:
                return 0
            
            if ans in m:
                return m[ans]

            count = float("inf")
            for i in range(0, len(coins)):
                count= min(1+ rec(ans+coins[i]), count) 
            m[ans] = count
            return m[ans]
        ans= rec(0)
        if ans == float("inf"):
            return -1
        return ans 
        