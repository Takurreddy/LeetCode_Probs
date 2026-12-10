# ═══════════════════════════════════════════════════════
# Problem: 202. Happy Number
# Difficulty: Easy
# Topics: Hash Table, Math, Two Pointers, Floyd's Cycle Finding Algorithm
# Runtime: 1 ms (Beats 68.0%)
# Memory: 19.1 MB (Beats 62.2%)
# Submitted: Dec 10, 2026
# Link: https://leetcode.com/problems/happy-number/
# ═══════════════════════════════════════════════════════

class Solution:
    def isHappy(self, n: int) -> bool:
        seen=set()
        while n not in seen and n!=1:
            seen.add(n)
            temp=n
            v=temp%10
            t=0
            while temp>0:
                v=temp%10
                t+=v*v
                temp//=10
            n=t
        return n==1        

