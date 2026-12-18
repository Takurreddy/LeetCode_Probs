# ═══════════════════════════════════════════════════════
# Problem: 326. Power of Three
# Difficulty: Easy
# Topics: Math, Recursion
# Runtime: 16 ms (Beats 83.5%)
# Memory: 19.2 MB (Beats 28.6%)
# Submitted: Dec 18, 2026
# Link: https://leetcode.com/problems/power-of-three/
# ═══════════════════════════════════════════════════════

class Solution:
    def isPowerOfThree(self, n: int) -> bool:
        if n==0:
            return False
        while n%3==0:
            n//=3
        return n==1
