# ═══════════════════════════════════════════════════════
# Problem: 350. Intersection of Two Arrays II
# Difficulty: Easy
# Topics: Array, Hash Table, Two Pointers, Binary Search, Sorting
# Runtime: 13 ms (Beats 16.4%)
# Memory: 19.3 MB (Beats 20.6%)
# Submitted: Dec 16, 2026
# Link: https://leetcode.com/problems/intersection-of-two-arrays-ii/
# ═══════════════════════════════════════════════════════

class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        n1=len(nums1)
        n2=len(nums2)
        n=max(n1,n2)
        li=[]   
        for i in range(len(nums1)):
            if nums1[i] in nums2:
                li.append(nums1[i])
                nums2.remove(nums1[i])
        return li
