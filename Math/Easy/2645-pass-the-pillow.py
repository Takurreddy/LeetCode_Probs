# ═══════════════════════════════════════════════════════
# Problem: 2645. Pass the Pillow
# Difficulty: Easy
# Topics: Math, Simulation
# Runtime: 1 ms (Beats 13.6%)
# Memory: 19.1 MB (Beats 88.4%)
# Submitted: Dec 8, 2026
# Link: https://leetcode.com/problems/pass-the-pillow/
# ═══════════════════════════════════════════════════════

class Solution:
    def passThePillow(self, n: int, time: int) -> int:
        cn = 0
        i = 1
        flag=0
        while cn<time:
            if i==n:
                flag=0
            if i==1:
                flag=1
            if flag:
                i+=1
            else:
                i-=1
            cn+=1
        return i
