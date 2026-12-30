class Solution:
    def minWindow(self, s: str, t: str) -> str:
        looking = defaultdict(int)
        minStr = ""
        for c in t:
            if c in looking:
                looking[c] += 1
            else:
                looking[c] = 1
        left = 0
        right = 0
        #valid if dict values is all 0
        for right in range(len(s)):
            if s[right] in looking:
                looking[s[right]] -= 1
            #shrink window while count = 0
            if all(v <= 0 for v in looking.values()):
                if minStr == "":
                    minStr = s[left:right+1] 
                while all(v <= 0 for v in looking.values()):
                    if s[left] in looking: 
                        looking[s[left]] += 1
                    left += 1
                    # print(s[left:right+1], minStr)
                left -= 1
                # print(all(v <= 0 for v in looking.values()), looking, right, left)
                looking[s[left]] -= 1
                # print(s[left:right+1], minStr)
                if len(s[left:right+1]) < len(minStr):
                    minStr = s[left:right+1]
                # print(s[left:right+1], minStr)
        return minStr