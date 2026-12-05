class Solution:
    def isPalindrome(self, s: str) -> bool:
        val = ""

        for ch in s:
            if ch.isalnum():
                val += ch.lower()

        rev = val[::-1]

        return val == rev