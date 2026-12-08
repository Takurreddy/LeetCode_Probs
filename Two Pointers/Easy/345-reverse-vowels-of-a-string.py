# ═══════════════════════════════════════════════════════
# Problem: 345. Reverse Vowels of a String
# Difficulty: Easy
# Topics: Two Pointers, String
# Runtime: 7 ms (Beats 92.1%)
# Memory: 20.6 MB (Beats 23.7%)
# Submitted: Aug 24, 2026
# Link: https://leetcode.com/problems/reverse-vowels-of-a-string/
# ═══════════════════════════════════════════════════════

class Solution:
    def reverseVowels(self, s: str) -> str:
        s=list(s)
        i=0
        j=len(s)-1
        while i<j:
            while i<j and s[i]not in 'aeiouAEIOU':
                i+=1
            while i<j and s[j]not in 'aeiouAEIOU':
                j-=1
            s[i],s[j]=s[j],s[i]
            i+=1
            j-=1
        return "".join(s)

