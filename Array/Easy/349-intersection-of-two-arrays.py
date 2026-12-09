# ═══════════════════════════════════════════════════════
# Problem: 349. Intersection of Two Arrays
# Difficulty: Easy
# Topics: Array, Hash Table, Two Pointers, Binary Search, Sorting
# Runtime: 93 ms (Beats 5.1%)
# Memory: 19.2 MB (Beats 73.6%)
# Submitted: Dec 9, 2026
# Link: https://leetcode.com/problems/intersection-of-two-arrays/
# ═══════════════════════════════════════════════════════

class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        m=max(len(nums1),len(nums2))
        n=min(len(nums1),len(nums2))       
        nums=[]*n
        for i in range(len(nums1)):
            for j in range(len(nums2)):
                if nums1[i]==nums2[j] and nums1[i] not in nums:
                    nums.append(nums1[i])
        return nums
