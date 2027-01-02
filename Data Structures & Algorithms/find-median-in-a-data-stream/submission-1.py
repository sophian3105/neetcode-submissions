from _heapq import heapify
import heapq
class MedianFinder:

    def __init__(self):
        self.maxpq = []
        self.minpq = []

    def addNum(self, num: int) -> None:
        if not self.maxpq:
            heapq.heappush_max(self.maxpq,num)
        else:
            if num > self.maxpq[0]:
                heapq.heappush(self.minpq,num)
            else:
                heapq.heappush_max(self.maxpq,num)
    
        if len(self.maxpq)-len(self.minpq)>1:
            move = heapq.heappop_max(self.maxpq)
            heapq.heappush(self.minpq,move)
        elif len(self.minpq)-len(self.maxpq)>1:
            move = heapq.heappop(self.minpq)
            heapq.heappush_max(self.maxpq,move)
        return None
    
    def findMedian(self) -> float:
        if len(self.maxpq) == len(self.minpq):
            return (self.maxpq[0] + self.minpq[0])/2
        elif len(self.maxpq) > len(self.minpq):
            return self.maxpq[0]
        elif len(self.maxpq) < len(self.minpq):
            return self.minpq[0]



    #Can't use a sorted list because we must sort list everytime we add an element
    #-100,000 <= num <= 100,000 means O(logn) time so pq

#         1
#     2       3

# 2