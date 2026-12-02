class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        s=s[::-1]
        count=0
        i=0
        while i<len(s):
            if s[i]!=" ":
                count+=1
            elif s[i]==" " and count>0:
                break
            i+=1
        return count

        