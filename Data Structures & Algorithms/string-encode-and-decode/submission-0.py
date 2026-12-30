class Solution:

    def encode(self, strs: List[str]) -> str:
        together = "".join(f"{len(i)}#{i}"for i in strs )
        print(together)
        return together
        

    def decode(self, s: str) -> List[str]:
        original = []
        i = 0
        # "4#lint4#code11#hello#world"
        while i < len(s):
            j = i
            while s[j] != '#':
                j+=1
            length = int(s[i:j])
            start = j+1
            end = start+length

            original.append(s[start:end])   
            i = end         
        return original
