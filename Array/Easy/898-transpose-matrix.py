# ═══════════════════════════════════════════════════════
# Problem: 898. Transpose Matrix
# Difficulty: Easy
# Topics: Array, Matrix, Simulation
# Runtime: 0 ms (Beats 100.0%)
# Memory: 19.8 MB (Beats 18.8%)
# Submitted: Dec 14, 2026
# Link: https://leetcode.com/problems/transpose-matrix/
# ═══════════════════════════════════════════════════════

class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        result=[[0]*len(matrix) for _ in range(len(matrix[0]))]

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                result[j][i]=matrix[i][j]
        return result
        

        
