class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) < 2:
            return len(s)
        seen = set()
        longest = 0
        left = 0
        right = 1
        seen.add(s[left])
        while right < len(s):
            if s[right] in seen:
                longest= max(longest,right-left)
                while s[right] in seen:
                    seen.remove(s[left])
                    left += 1
                seen.add(s[right])
            else:
                seen.add(s[right])
            right+=1
            # print(seen, left, right)
        longest= max(longest,right-left)
        return longest
