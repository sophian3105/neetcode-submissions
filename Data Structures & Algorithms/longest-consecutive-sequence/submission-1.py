class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        maxCount = 0

        for num in seen:
            if num - 1 not in seen:
                check = num
                count = 0
                while check in seen:
                    count += 1
                    check += 1
                maxCount = max(maxCount, count)
        return maxCount