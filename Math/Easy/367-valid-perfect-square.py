# ═══════════════════════════════════════════════════════
# Problem: 367. Valid Perfect Square
# Difficulty: Easy
# Topics: Math, Binary Search
# Runtime: 0 ms (Beats 100.0%)
# Memory: 19.2 MB (Beats 27.7%)
# Submitted: Dec 8, 2026
# Link: https://leetcode.com/problems/valid-perfect-square/
# ═══════════════════════════════════════════════════════

class Solution:
    def isPerfectSquare(self, num: int) -> bool:
        if num==1:
            return True
        l,r=1,num//2
        while l<=r:
            mid=l+(r-l)//2
            square=mid*mid
            if square==num:
                return True
            elif square<num:
                l=mid+1
            else:
                r=mid-1
        return False
