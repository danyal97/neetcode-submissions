class MedianFinder:

    def __init__(self):
        self.arr = []
        self.ln = 0

    def addNum(self, num: int) -> None:

        def pos(l,r):
            if l >= r:
                return l
            mid = (l + r) // 2
            if num >= self.arr[mid]:
                return pos(mid+1, r)
            elif num < self.arr[mid]:
                return pos(l, mid)

        p = pos(0, self.ln)
        self.arr = self.arr[0:p] + [num] + self.arr[p:]
        self.ln+=1
        # print(self.arr)

    def findMedian(self) -> float:
        if self.ln %2 == 0:
            l1 = self.ln // 2
            l2 = l1 - 1
            return (self.arr[l1] + self.arr[l2]) / 2
        else:
            return self.arr[self.ln // 2]
        