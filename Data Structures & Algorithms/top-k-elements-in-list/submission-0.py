class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # counts = defaultdict(num)
        i = 0
        counts = Counter(nums)
        topk = [item for item, count in counts.most_common(k)]

        return topk