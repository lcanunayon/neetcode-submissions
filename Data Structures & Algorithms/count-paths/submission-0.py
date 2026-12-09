"""
UNDERSTAND: Return number of unique paths from top left corner to bottom right
I: 2 ints m and n, m rep height n rep. width
O: Int of # paths
E: No path possible -> return 0

MATCH: 2D dynamic programming

PLAN: Use DFS with recursive approach

running count

EVAL: O(N * m) time O(n) space
"""

class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        row = [1] * n

        for i in range(m - 1):
            newRow = [1] * n
            for j in range(n - 2, -1, -1):
                newRow[j] = newRow[j + 1] + row[j]
            row = newRow
        return row[0]