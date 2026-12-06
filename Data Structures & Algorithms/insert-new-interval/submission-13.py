class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:

        if len( intervals) == 0:
            return [newInterval]
        i = 0
        x = newInterval[0]
        y = newInterval[1]
        ans = []

        while i < len(intervals) and x > intervals[i][1]:
            ans.append([intervals[i][0], intervals[i][1] ])
            i+=1
        if i < len(intervals):
            x = min(intervals[i][0],x)
        
        while i < len(intervals) and y >= intervals[i][0]:
            # ans.append([intervals[i][0], intervals[i][1] ])
            y = max(intervals[i][1],y)
            i+=1
            
        # print(y,x,i, ans)
        ans.append([x,y])

        if len(intervals[i:]) >= 1:
            ans = ans+ intervals[i:]

        return ans