class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        sChar = [0] * 26
        tChar = [0] * 26

        for c in s:
            sChar[ord(c) - ord('a')] += 1
        
        for c in t:
            tChar[ord(c) - ord('a')] += 1
        
        return sChar == tChar