class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # use frequency as list index
        counts = Counter(nums)
        buckets = [[] for i in range(len(nums) + 1)]
        for num, freq in counts.items():
            buckets[freq].append(num)
        topk = []
        for j in range(len(buckets)-1, 0, -1):
            length = min(len(buckets[j]),k-len(topk))
            topk.extend(buckets[j][:length])
            if len(topk) == k:
                return topk
        