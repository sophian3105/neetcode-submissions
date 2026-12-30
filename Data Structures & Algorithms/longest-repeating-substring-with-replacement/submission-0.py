class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # a window W is valid if w-m <= k where m is frequency of most frequest
        # move left pointer until it fits k
        # move right pointer after it fits
        left = 0
        right = 0
        long = 0
        count = Counter()
        print(count)
        for right in range(len(s)):
            count[s[right]] += 1
            while (right - left + 1) - max(count.values()) > k:
                count[s[left]] -= 1
                left += 1
            long = max(long, right - left + 1)
        return long

