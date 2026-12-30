class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #use a tuple of length 26
        
        table = defaultdict(list)
        anagrams = []
        for word in strs:
            counts = [0]*26
            for char in word:
                index = ord(char)-ord('a')
                counts[index] += 1
            table[tuple(counts)].append(word)
        for group in table.values():
            anagrams.append(group)
        return anagrams